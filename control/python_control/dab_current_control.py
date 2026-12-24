"""Automated DAB battery-current control design."""

import csv
import json
import math
from pathlib import Path

import matplotlib

import control as ct

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]

CONFIG_FILE = ROOT / "config" / "control_parameters.json"

REPORT_FILE = (
    ROOT / "docs" / "control_design"
    / "dab_current_control_report.md"
)

RESULTS_DIR = ROOT / "control" / "python_control" / "results"


def load_config(path=CONFIG_FILE):
    """Load and validate control configuration."""

    with Path(path).open(encoding="utf-8") as file:
        config = json.load(file)

    dab = config["dab"]
    plant = config["plant"]
    controller = config["controller"]
    simulation = config["simulation"]

    positive = [
        dab["primary_voltage_v"],
        dab["battery_voltage_v"],
        dab["rated_power_w"],
        dab["turns_ratio"],
        dab["switching_frequency_hz"],
        dab["transfer_inductance_h"],
        plant["time_constant_s"],
        controller["target_bandwidth_hz"],
        controller["sampling_period_s"],
        simulation["duration_s"],
    ]

    if not all(
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
        and value > 0
        for value in positive
    ):
        raise ValueError("Invalid positive control parameter")

    if not (
        0 <= controller["minimum_phase_shift"]
        < controller["maximum_phase_shift"]
        <= 0.5
    ):
        raise ValueError("Invalid phase-shift limits")

    if not (
        0 < simulation["step_time_s"]
        < simulation["duration_s"]
    ):
        raise ValueError("Invalid simulation timing")

    if not (
        0 <= simulation["initial_current_a"]
        <= simulation["final_current_a"]
    ):
        raise ValueError("Invalid current references")

    maximum_power = (
        dab["primary_voltage_v"]
        * dab["turns_ratio"]
        * dab["battery_voltage_v"]
        / (
            8
            * dab["switching_frequency_hz"]
            * dab["transfer_inductance_h"]
        )
    )

    if (
        simulation["final_current_a"]
        * dab["battery_voltage_v"]
        > np.minimum(maximum_power, dab["rated_power_w"])
    ):
        raise ValueError("Current reference exceeds model limit")

    return config


def dab_power(config, phase_shift):
    """Calculate ideal SPS DAB power."""

    dab = config["dab"]

    coefficient = (
        dab["primary_voltage_v"]
        * dab["turns_ratio"]
        * dab["battery_voltage_v"]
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


def phase_for_current(config, current):
    """Calculate positive phase shift for battery current."""

    dab = config["dab"]

    maximum_power = dab_power(config, 0.5)
    requested_power = current * dab["battery_voltage_v"]

    if requested_power < 0 or requested_power > maximum_power:
        raise ValueError("Current command outside SPS capability")

    ratio = requested_power / maximum_power

    return (1 - math.sqrt(1 - ratio)) / 2


def plant_gain(config):
    """Calculate local current-to-phase-shift gain."""

    dab = config["dab"]

    rated_current = (
        dab["rated_power_w"]
        / dab["battery_voltage_v"]
    )

    operating_shift = phase_for_current(
        config,
        rated_current,
    )

    coefficient = (
        dab["primary_voltage_v"]
        * dab["turns_ratio"]
        / (
            2
            * dab["switching_frequency_hz"]
            * dab["transfer_inductance_h"]
        )
    )

    return coefficient * (1 - 2 * operating_shift)


def design_controller(config):
    """Create the linear plant and continuous PI controller."""

    gain = plant_gain(config)

    tau = config["plant"]["time_constant_s"]

    bandwidth = config["controller"]["target_bandwidth_hz"]

    omega = 2 * math.pi * bandwidth

    kp = tau * omega / gain

    ki = omega / gain

    plant = ct.tf([gain], [tau, 1])

    controller = ct.tf([kp, ki], [1, 0])

    open_loop = controller * plant

    closed_loop = ct.feedback(open_loop, 1)

    return {
        "plant": plant,
        "controller": controller,
        "open_loop": open_loop,
        "closed_loop": closed_loop,
        "kp": kp,
        "ki": ki,
        "plant_gain": gain,
    }


def analyze_stability(design):
    """Calculate continuous-time stability margins."""

    gain_margin, phase_margin, _, crossover = ct.margin(
        design["open_loop"]
    )

    poles = ct.poles(design["closed_loop"])

    stable = all(pole.real < 0 for pole in poles)

    return {
        "phase_margin_deg": phase_margin,
        "gain_margin": gain_margin,
        "crossover_hz": crossover / (2 * math.pi),
        "stable": stable,
    }


def simulate_digital_control(config, design):
    """Simulate a sampled PI controller and nonlinear power plant."""

    sim = config["simulation"]
    controller = config["controller"]

    dt = controller["sampling_period_s"]
    tau = config["plant"]["time_constant_s"]

    times = np.arange(0, sim["duration_s"] + dt / 2, dt)

    measured = sim["initial_current_a"]
    reference = sim["initial_current_a"]

    integral = 0.0

    initial_shift = phase_for_current(config, measured)

    phase = initial_shift

    alpha = math.exp(-dt / tau)

    records = []

    for time in times:

        if time >= sim["step_time_s"]:
            reference = sim["final_current_a"]

        error = reference - measured

        proposed_integral = integral + error * dt

        unsaturated = (
            initial_shift
            + design["kp"] * error
            + design["ki"] * proposed_integral
        )

        low = controller["minimum_phase_shift"]
        high = controller["maximum_phase_shift"]

        phase = min(high, max(low, unsaturated))

        # Conditional integration prevents additional windup
        # when the output is saturated in the error direction.
        if (
            low < unsaturated < high
            or (unsaturated >= high and error < 0)
            or (unsaturated <= low and error > 0)
        ):
            integral = proposed_integral

        target_current = (
            dab_power(config, phase)
            / config["dab"]["battery_voltage_v"]
        )

        measured = (
            alpha * measured
            + (1 - alpha) * target_current
        )

        records.append(
            (time, reference, measured, phase)
        )

    return records


def save_results(records):
    """Save digital simulation data and trend plot."""

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    csv_file = RESULTS_DIR / "dab_current_response.csv"

    with csv_file.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as file:
        writer = csv.writer(file)

        writer.writerow([
            "time_s",
            "reference_current_a",
            "measured_current_a",
            "phase_shift",
        ])

        writer.writerows(records)

    values = np.asarray(records)

    figure, axes = plt.subplots(2, 1, sharex=True)

    axes[0].plot(
        values[:, 0],
        values[:, 1],
        label="Reference current",
    )

    axes[0].plot(
        values[:, 0],
        values[:, 2],
        label="Simulated current",
    )

    axes[0].set_ylabel("Current (A)")
    axes[0].legend()

    axes[1].plot(
        values[:, 0],
        values[:, 3],
    )

    axes[1].set_ylabel("Phase shift")
    axes[1].set_xlabel("Time (s)")

    figure.tight_layout()

    figure.savefig(
        RESULTS_DIR / "dab_current_response.png"
    )

    plt.close(figure)


def generate_report(config, design, stability, records):
    """Generate the engineering control-design report."""

    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)

    final_current = records[-1][2]
    target_current = config["simulation"]["final_current_a"]

    final_error = target_current - final_current

    lines = [
        "# DAB Current Control Design Report",
        "",
        "Document ID: EVAD-CTRL-001",
        "",
        "Status: Preliminary analytical and behavioral model",
        "",
        "## Controller",
        "",
        f"- Kp: {design['kp']:.8f}",
        f"- Ki: {design['ki']:.8f}",
        f"- Plant gain: {design['plant_gain']:.4f} A/shift",
        "",
        "## Stability",
        "",
        (
            "- Continuous-model phase margin: "
            f"{stability['phase_margin_deg']:.2f} deg"
        ),
        (
            "- Continuous-model crossover: "
            f"{stability['crossover_hz']:.2f} Hz"
        ),
        f"- Continuous-model stable: {stability['stable']}",
        "",
        "## Digital Simulation",
        "",
        f"- Final reference: {target_current:.3f} A",
        f"- Final simulated current: {final_current:.3f} A",
        f"- Final current error: {final_error:.4f} A",
        "",
        "## Model Limitations",
        "",
        "- First-order current dynamics are assumed.",
        "- No physically derived switching-stage dynamics.",
        "- No sensor noise or measurement delay.",
        "- No PWM quantization or computational delay.",
        "- Stability margins apply to the continuous linear model.",
        "- Digital implementation requires separate validation.",
        "- No hardware validation is claimed.",
    ]

    REPORT_FILE.write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8",
    )


def main():
    """Execute the control-design workflow."""

    config = load_config()

    design = design_controller(config)

    stability = analyze_stability(design)

    records = simulate_digital_control(config, design)

    save_results(records)

    generate_report(
        config,
        design,
        stability,
        records,
    )

    print("CONTROL DESIGN COMPLETED")
    print(f"Kp = {design['kp']:.8f}")
    print(f"Ki = {design['ki']:.8f}")
    print(f"Plant gain = {design['plant_gain']:.4f} A/shift")
    print(f"Phase margin = {stability['phase_margin_deg']:.2f} deg")
    print(f"Stable = {stability['stable']}")
    print(f"Report = {REPORT_FILE}")


if __name__ == "__main__":
    main()