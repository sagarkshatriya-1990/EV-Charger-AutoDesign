"""Automated simplified DAB converter design and simulation."""

import json
import math
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

CONFIG = ROOT / "config" / "dab_parameters.json"

NETLIST = ROOT / "circuit" / "ngspice" / "dab_sps.cir"

WAVEFORMS = (
    ROOT / "circuit" / "ngspice" / "results"
    / "dab_waveforms.dat"
)

REPORT = (
    ROOT / "docs" / "validation"
    / "dab_simulation_report.md"
)

SWEEP = (
    ROOT / "docs" / "calculations"
    / "dab_voltage_sweep.csv"
)


def load_config(path=CONFIG):
    """Read and validate DAB parameters."""

    with Path(path).open(encoding="utf-8") as file:
        config = json.load(file)

    dab = config["dab"]
    sim = config["simulation"]

    fields = [
        "rated_power_w",
        "dc_link_voltage_v",
        "battery_voltage_nominal_v",
        "battery_voltage_min_v",
        "battery_voltage_max_v",
        "transformer_turns_ratio",
        "switching_frequency_hz",
        "transfer_inductance_h",
        "series_resistance_ohm",
    ]

    for field in fields:
        value = dab[field]

        if (
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not math.isfinite(value)
            or value <= 0
        ):
            raise ValueError(f"Invalid parameter: {field}")

    if not (
        dab["battery_voltage_min_v"]
        <= dab["battery_voltage_nominal_v"]
        <= dab["battery_voltage_max_v"]
    ):
        raise ValueError("Invalid battery voltage range")

    if sim["power_direction"] not in ("G2V", "V2G"):
        raise ValueError("Invalid power direction")

    for field in ("duration_s", "time_step_s"):
        value = sim[field]
        if (
            isinstance(value, bool)
            or not isinstance(value, (int, float))
            or not math.isfinite(value)
            or value <= 0
        ):
            raise ValueError(f"Invalid simulation value: {field}")

    if (
        sim["duration_s"]
        < 20 / dab["switching_frequency_hz"]
    ):
        raise ValueError("Simulation requires at least 20 cycles")

    if (
        sim["time_step_s"]
        > 1 / (100 * dab["switching_frequency_hz"])
    ):
        raise ValueError("Time step is too large")

    return config


def maximum_power(dab, battery_voltage):
    """Calculate ideal maximum SPS power magnitude."""

    return (
        dab["dc_link_voltage_v"]
        * dab["transformer_turns_ratio"]
        * battery_voltage
        / (
            8
            * dab["switching_frequency_hz"]
            * dab["transfer_inductance_h"]
        )
    )


def power_transfer(dab, battery_voltage, phase_shift):
    """Calculate ideal signed SPS power transfer."""

    if not -0.5 <= phase_shift <= 0.5:
        raise ValueError("Phase shift outside monotonic range")

    coefficient = (
        dab["dc_link_voltage_v"]
        * dab["transformer_turns_ratio"]
        * battery_voltage
        / (
            2
            * dab["switching_frequency_hz"]
            * dab["transfer_inductance_h"]
        )
    )

    return (
        coefficient
        * phase_shift
        * (1 - abs(phase_shift))
    )


def solve_phase_shift(dab, battery_voltage, target_power):
    """Determine phase shift for requested signed power."""

    maximum = maximum_power(dab, battery_voltage)

    if abs(target_power) > maximum:
        raise ValueError("Requested power exceeds ideal SPS limit")

    if target_power == 0:
        return 0.0

    ratio = abs(target_power) / maximum

    magnitude = (
        1 - math.sqrt(max(0.0, 1 - ratio))
    ) / 2

    return math.copysign(magnitude, target_power)


def write_voltage_sweep(dab):
    """Create a preliminary voltage-sweep CSV."""

    SWEEP.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "battery_voltage_v,max_power_w,"
        "g2v_phase_shift,v2g_phase_shift"
    ]

    for voltage in range(
        int(dab["battery_voltage_min_v"]),
        int(dab["battery_voltage_max_v"]) + 1,
        25,
    ):
        maximum = maximum_power(dab, voltage)
        target = dab["rated_power_w"]

        try:
            forward = solve_phase_shift(dab, voltage, target)
            reverse = solve_phase_shift(dab, voltage, -target)

            lines.append(
                f"{voltage},{maximum:.3f},"
                f"{forward:.6f},{reverse:.6f}"
            )

        except ValueError:
            lines.append(
                f"{voltage},{maximum:.3f},UNREACHABLE,UNREACHABLE"
            )

    SWEEP.write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )


def generate_netlist(config, phase_shift):
    """Generate primary-referred switching-voltage DAB model."""

    dab = config["dab"]
    sim = config["simulation"]

    frequency = dab["switching_frequency_hz"]
    period = 1 / frequency

    primary_voltage = dab["dc_link_voltage_v"]

    secondary_voltage = (
        dab["transformer_turns_ratio"]
        * dab["battery_voltage_nominal_v"]
    )

    # Positive phase shift: primary leads secondary.
    # Negative phase shift: secondary leads primary.
    delay = abs(phase_shift) * period

    primary_delay = delay if phase_shift < 0 else 0
    secondary_delay = delay if phase_shift > 0 else 0

    rise_time = 50e-9

    pulse_width = period / 2 - rise_time

    inductance = dab["transfer_inductance_h"]
    resistance = dab["series_resistance_ohm"]

    output = WAVEFORMS.relative_to(ROOT).as_posix()

    NETLIST.parent.mkdir(parents=True, exist_ok=True)
    WAVEFORMS.parent.mkdir(parents=True, exist_ok=True)

    netlist = f"""DAB SPS primary-referred switching surrogate
* Ideal bipolar square-wave bridges
* No explicit transformer or semiconductor models

Vpri pri 0 PULSE(
+ {-primary_voltage} {primary_voltage}
+ {primary_delay} {rise_time} {rise_time}
+ {pulse_width} {period})

Vsec sec 0 PULSE(
+ {-secondary_voltage} {secondary_voltage}
+ {secondary_delay} {rise_time} {rise_time}
+ {pulse_width} {period})

Ltransfer pri intermediate {inductance}
Rseries intermediate sec {resistance}

.control
set wr_singlescale
tran {sim["time_step_s"]} {sim["duration_s"]} 0 {sim["time_step_s"]}
wrdata {output} v(pri) v(sec) i(ltransfer)
quit
.endc

.end
"""

    NETLIST.write_text(netlist, encoding="utf-8")

    return NETLIST


def run_ngspice():
    """Execute the generated netlist."""

    executable = shutil.which("ngspice")

    if executable is None:
        raise RuntimeError("ngspice is not available in PATH")

    if WAVEFORMS.exists():
        WAVEFORMS.unlink()

    result = subprocess.run(
        [executable, "-b", str(NETLIST)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )

    if result.returncode != 0 or not WAVEFORMS.exists():
        raise RuntimeError(
            "ngspice failed:\n"
            + result.stdout
            + result.stderr
        )


def analyze_waveforms(config):
    """Calculate switched-model results from ngspice data."""

    rows = []

    for line in WAVEFORMS.read_text(
        encoding="utf-8"
    ).splitlines():

        try:
            values = [float(item) for item in line.split()]
        except ValueError:
            continue

        if len(values) == 4:
            rows.append(values)

    frequency = config["dab"]["switching_frequency_hz"]
    duration = config["simulation"]["duration_s"]

    start = duration - 10 / frequency

    selected = [row for row in rows if row[0] >= start]

    if len(selected) < 100:
        raise ValueError("Insufficient waveform samples")

    def time_average(function):
        area = 0.0

        for previous, current in zip(
            selected, selected[1:], strict=False
        ):
            dt = current[0] - previous[0]

            area += (
                function(previous) + function(current)
            ) * dt / 2

        total_time = selected[-1][0] - selected[0][0]

        if total_time <= 0:
            raise ValueError("Invalid simulation time interval")

        return area / total_time

    primary_power = time_average(
        lambda row: row[1] * row[3]
    )

    secondary_power = time_average(
        lambda row: row[2] * row[3]
    )

    current_rms = math.sqrt(
        max(0.0, time_average(lambda row: row[3] ** 2))
    )

    copper_loss = (
        current_rms**2
        * config["dab"]["series_resistance_ohm"]
    )

    return {
        "primary_power_w": primary_power,
        "secondary_power_w": secondary_power,
        "inductor_current_rms_a": current_rms,
        "series_resistive_loss_w": copper_loss,
    }


def generate_report(config, shift, results):
    """Save analysis and simulation results."""

    dab = config["dab"]
    battery_voltage = dab["battery_voltage_nominal_v"]

    theoretical_power = power_transfer(
        dab,
        battery_voltage,
        shift,
    )

    REPORT.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "# DAB Simulation Report",
        "",
        "Document ID: EVAD-VAL-004",
        "",
        "Status: Preliminary switching surrogate",
        "",
        "## Configuration",
        "",
        f"- Direction: {config['simulation']['power_direction']}",
        f"- Primary voltage: {dab['dc_link_voltage_v']} V",
        f"- Battery voltage: {battery_voltage} V",
        f"- Switching frequency: {dab['switching_frequency_hz']} Hz",
        f"- Phase shift: {shift:.6f}",
        "",
        "## Analytical Result",
        "",
        f"- Ideal transferred power: {theoretical_power:.2f} W",
        "",
        "## ngspice Results",
        "",
    ]

    for key, value in results.items():
        lines.append(f"- {key}: {value:.3f}")

    lines.extend([
        "",
        "## Model Limitations",
        "",
        "- Ideal controlled bridge-voltage sources",
        "- Transformer represented by referred voltage ratio",
        "- No explicit semiconductor switches",
        "- No magnetizing branch or core model",
        "- No switching or core loss model",
        "- Simplified lumped series resistance",
        "- No zero-voltage-switching verification",
        "- No closed-loop battery regulation",
        "- No hardware validation",
        "",
        "## References",
        "",
        "TI DAB topology overview:",
        "https://www.ti.com/lit/pdf/SLUP437",
        "",
        "Imperix DAB control:",
        "https://imperix.com/doc/implementation/dab-converter-control",
    ])

    REPORT.write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )


def main():
    """Execute the complete DAB workflow."""

    try:
        config = load_config()
        dab = config["dab"]

        target = dab["rated_power_w"]

        if config["simulation"]["power_direction"] == "V2G":
            target = -target

        phase_shift = solve_phase_shift(
            dab,
            dab["battery_voltage_nominal_v"],
            target,
        )

        write_voltage_sweep(dab)

        generate_netlist(config, phase_shift)

        run_ngspice()

        results = analyze_waveforms(config)

        generate_report(config, phase_shift, results)

    except (
        OSError,
        RuntimeError,
        ValueError,
        KeyError,
        TypeError,
        subprocess.TimeoutExpired,
    ) as error:
        print(f"DAB simulation FAILED: {error}")
        return 1

    print("DAB simulation PASSED")
    print(f"Phase shift: {phase_shift:.6f}")

    for key, value in results.items():
        print(f"{key}: {value:.3f}")

    print(f"Report: {REPORT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())