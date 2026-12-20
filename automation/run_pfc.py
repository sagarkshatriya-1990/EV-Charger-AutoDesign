"""Automate the preliminary three-phase PFC interface simulation."""

import json
import math
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

CONFIG = ROOT / "config" / "pfc_parameters.json"

NETLIST = (
    ROOT / "circuit" / "ngspice" / "pfc_averaged.cir"
)

RESULT_DIR = (
    ROOT / "circuit" / "ngspice" / "results"
)

DATA_FILE = RESULT_DIR / "pfc_waveforms.dat"

REPORT = (
    ROOT / "docs" / "validation" / "pfc_simulation_report.md"
)


def load_parameters(path=CONFIG):
    """Load and validate the PFC configuration."""

    with path.open(encoding="utf-8") as file:
        data = json.load(file)

    grid = data["grid"]
    converter = data["converter"]
    simulation = data["simulation"]
    dc_link = data["dc_link"]

    if grid["phases"] != 3:
        raise ValueError("Only three-phase operation is supported")

    values = [
        grid["voltage_line_line_rms_v"],
        grid["frequency_hz"],
        converter["rated_output_power_w"],
        converter["nominal_dc_link_voltage_v"],
        dc_link["capacitance_f"],
        simulation["stop_time_s"],
        simulation["max_step_s"],
    ]

    if not all(
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
        and value > 0
        for value in values
    ):
        raise ValueError("Electrical and time parameters must be positive")

    efficiency = converter["assumed_efficiency"]
    power_factor = converter["assumed_power_factor"]

    if not (0 < efficiency <= 1):
        raise ValueError("Invalid efficiency assumption")

    if not (0 < power_factor <= 1):
        raise ValueError("Invalid power factor assumption")

    return data


def calculate_parameters(data):
    """Calculate preliminary fixed operating-point parameters."""

    grid = data["grid"]
    converter = data["converter"]

    voltage_ll = grid["voltage_line_line_rms_v"]
    power_dc = converter["rated_output_power_w"]
    efficiency = converter["assumed_efficiency"]
    power_factor = converter["assumed_power_factor"]

    power_ac = power_dc / efficiency

    current_rms = power_ac / (
        math.sqrt(3) * voltage_ll * power_factor
    )

    voltage_phase_peak = (
        math.sqrt(2 / 3) * voltage_ll
    )

    current_peak = math.sqrt(2) * current_rms

    dc_voltage = converter["nominal_dc_link_voltage_v"]

    dc_load_resistance = dc_voltage**2 / power_dc

    return {
        "ac_power_w": power_ac,
        "dc_power_w": power_dc,
        "grid_current_rms_a": current_rms,
        "grid_current_peak_a": current_peak,
        "phase_voltage_peak_v": voltage_phase_peak,
        "dc_load_resistance_ohm": dc_load_resistance,
    }


def generate_netlist(data, values):
    """Generate the prescribed-current ngspice model."""

    NETLIST.parent.mkdir(parents=True, exist_ok=True)
    RESULT_DIR.mkdir(parents=True, exist_ok=True)

    frequency = data["grid"]["frequency_hz"]
    voltage = values["phase_voltage_peak_v"]
    current = values["grid_current_peak_a"]

    dc_voltage = data["converter"][
        "nominal_dc_link_voltage_v"
    ]

    capacitance = data["dc_link"]["capacitance_f"]
    resistance = values["dc_load_resistance_ohm"]

    # The DC-side source represents a separate prescribed
    # operating point. It is not a simulated physical AFE.
    dc_current = values["dc_power_w"] / dc_voltage

    sim = data["simulation"]

    # Use a relative output path because ngspice runs
    # from the repository root.
    output_path = DATA_FILE.relative_to(ROOT).as_posix()

    netlist = f"""Three-phase prescribed-current PFC interface
* Preliminary non-switching operating-point surrogate

* Balanced three-phase voltage sources
Va a 0 SIN(0 {voltage:.9f} {frequency} 0 0 0)
Vb b 0 SIN(0 {voltage:.9f} {frequency} 0 0 -120)
Vc c 0 SIN(0 {voltage:.9f} {frequency} 0 0 120)

* Prescribed sinusoidal grid currents
Ia a 0 SIN(0 {current:.9f} {frequency} 0 0 0)
Ib b 0 SIN(0 {current:.9f} {frequency} 0 0 -120)
Ic c 0 SIN(0 {current:.9f} {frequency} 0 0 120)

* Independent DC operating-point surrogate
Idc 0 dc DC {dc_current:.9f}
Rload dc 0 {resistance:.9f}
Clink dc 0 {capacitance:.9f} IC={dc_voltage:.9f}

.control
set wr_vecnames
set wr_singlescale
tran {sim["max_step_s"]} {sim["stop_time_s"]} 0 {sim["max_step_s"]} uic
wrdata {output_path} v(a) v(b) v(c) i(va) i(vb) i(vc) v(dc)
quit
.endc

.end
"""

    NETLIST.write_text(netlist, encoding="utf-8")
    return NETLIST


def execute_ngspice():
    """Run ngspice and raise an error on failure."""

    executable = shutil.which("ngspice")

    if executable is None:
        raise RuntimeError(
            "ngspice not found. Install it and add it to PATH."
        )

    if DATA_FILE.exists():
        DATA_FILE.unlink()

    result = subprocess.run(
        [executable, "-b", str(NETLIST)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )

    if result.returncode != 0 or not DATA_FILE.is_file():
        raise RuntimeError(
            "ngspice execution failed:\n"
            + result.stdout
            + "\n"
            + result.stderr
        )

    return result


def analyze_results(data):
    """Read waveforms and calculate selected simulation metrics."""

    samples = []

    for line in DATA_FILE.read_text(
        encoding="utf-8"
    ).splitlines():

        fields = line.split()

        if not fields or fields[0].lower() == "time":
            continue

        try:
            numbers = [float(value) for value in fields]
        except ValueError:
            continue

        if len(numbers) != 8:
            raise ValueError(
                "Unexpected ngspice output column count"
            )

        samples.append(numbers)

    frequency = data["grid"]["frequency_hz"]
    stop_time = data["simulation"]["stop_time_s"]

    # Analyze the last two grid cycles.
    start_time = stop_time - 2 / frequency

    selected = [
        row for row in samples
        if start_time <= row[0] <= stop_time
    ]

    if len(selected) < 20:
        raise ValueError("Too few simulation samples")

    def mean(values):
        return sum(values) / len(values)

    def rms(values):
        return math.sqrt(mean([item**2 for item in values]))

    current_a = [-row[4] for row in selected]
    current_b = [-row[5] for row in selected]
    current_c = [-row[6] for row in selected]

    power_ac = mean([
        -(
            row[1] * row[4]
            + row[2] * row[5]
            + row[3] * row[6]
        )
        for row in selected
    ])

    dc_voltage = [
        row[7] for row in selected
    ]

    return {
        "phase_a_current_rms_a": rms(current_a),
        "phase_b_current_rms_a": rms(current_b),
        "phase_c_current_rms_a": rms(current_c),
        "ac_power_w": power_ac,
        "dc_link_voltage_mean_v": mean(dc_voltage),
    }


def generate_report(data, calculated, measured):
    """Generate the simulation validation-style report."""

    REPORT.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "# PFC Interface Simulation Report",
        "",
        "Document ID: EVAD-VAL-002",
        "",
        "Status: Preliminary simulation",
        "",
        "## Model Classification",
        "",
        "Prescribed-current, non-switching surrogate.",
        "",
        "The AC and DC operating points are independently",
        "imposed and are not physically coupled by a",
        "power-electronic converter model.",
        "",
        "## Analytical Operating Point",
        "",
        f"- AC power: {calculated['ac_power_w']:.2f} W",
        f"- DC power: {calculated['dc_power_w']:.2f} W",
        (
            "- Grid current: "
            f"{calculated['grid_current_rms_a']:.2f} A RMS"
        ),
        "",
        "## ngspice Results",
        "",
    ]

    for name, value in measured.items():
        lines.append(f"- {name}: {value:.3f}")

    lines.extend([
        "",
        "## Limitations",
        "",
        "- Grid currents are prescribed, not controlled.",
        "- DC-link voltage is not actively regulated.",
        "- AC-to-DC energy conversion is not physically modeled.",
        "- Switching devices and gate signals are absent.",
        "- No converter losses are simulated.",
        "- Power factor is imposed by the current waveforms.",
        "- No harmonic compliance is demonstrated.",
        "- No experimental validation is claimed.",
        "",
        "## Conclusion",
        "",
        "This simulation validates basic waveform generation,",
        "ngspice execution, and automated result extraction.",
        "",
        "It does not validate the complete PFC converter.",
    ])

    REPORT.write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )


def validate_parameter_dictionary(data):
    """Validate a configuration dictionary."""
    converter = data["converter"]

    efficiency = converter["assumed_efficiency"]

    if not 0 < efficiency <= 1:
        raise ValueError("Invalid efficiency")

    return data


def main():
    """Run the complete baseline simulation workflow."""

    try:
        data = load_parameters()

        calculated = calculate_parameters(data)

        generate_netlist(data, calculated)

        execute_ngspice()

        measured = analyze_results(data)

        generate_report(data, calculated, measured)

    except (
        OSError,
        RuntimeError,
        ValueError,
        KeyError,
        TypeError,
        subprocess.TimeoutExpired,
    ) as error:
        print(f"PFC simulation FAILED: {error}")
        return 1

    print("PFC simulation PASSED")
    print(f"Netlist: {NETLIST}")
    print(f"Results: {DATA_FILE}")
    print(f"Report: {REPORT}")

    for name, value in measured.items():
        print(f"{name}: {value:.3f}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

