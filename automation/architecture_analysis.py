"""Preliminary EV charger architecture calculations."""

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

CONFIG_FILE = ROOT / "config" / "architecture.json"

REPORT_FILE = (
    ROOT
    / "docs"
    / "calculations"
    / "architecture_calculations.md"
)


def load_configuration(path: Path) -> dict:
    """Load JSON architecture parameters."""
    with path.open(encoding="utf-8") as file:
        return json.load(file)


def validate_configuration(config: dict) -> None:
    """Check basic electrical configuration constraints."""
    system = config["system"]
    grid = config["grid"]
    battery = config["battery"]
    dc_link = config["dc_link"]
    conversion = config["conversion"]

    positive_values = [
        system["rated_power_w"],
        grid["voltage_line_line_rms_v"],
        grid["frequency_hz"],
        battery["minimum_voltage_v"],
        battery["maximum_voltage_v"],
        dc_link["nominal_voltage_v"],
    ]

    if not all(
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
        and value > 0
        for value in positive_values
    ):
        raise ValueError("Electrical parameters must be positive and finite")

    if grid["phases"] != 3:
        raise ValueError("This model requires a three-phase grid")

    if not (
        battery["minimum_voltage_v"]
        <= battery["maximum_voltage_v"]
    ):
        raise ValueError("Invalid battery voltage range")

    efficiency = conversion["assumed_overall_efficiency"]
    power_factor = grid["assumed_power_factor"]

    if not 0 < efficiency <= 1:
        raise ValueError("Efficiency must be between 0 and 1")

    if not 0 < power_factor <= 1:
        raise ValueError("Power factor must be between 0 and 1")

    if (
        conversion["afe_topology"] != "two_level"
        or conversion["dc_dc_topology"] != "DAB"
    ):
        raise ValueError("Unsupported preliminary architecture")


def calculate_operating_points(config: dict) -> dict:
    """Calculate preliminary steady-state operating parameters."""
    validate_configuration(config)

    power = config["system"]["rated_power_w"]
    grid = config["grid"]
    battery = config["battery"]
    dc_link = config["dc_link"]

    efficiency = config["conversion"]["assumed_overall_efficiency"]
    power_factor = grid["assumed_power_factor"]

    grid_voltage = grid["voltage_line_line_rms_v"]

    grid_current = power / (
        math.sqrt(3)
        * grid_voltage
        * efficiency
        * power_factor
    )

    battery_current_max = (
        power / battery["minimum_voltage_v"]
    )

    battery_current_min = (
        power / battery["maximum_voltage_v"]
    )

    grid_voltage_peak = math.sqrt(2) * grid_voltage

    dc_link_headroom = (
        dc_link["nominal_voltage_v"] - grid_voltage_peak
    )

    return {
        "rated_power_w": power,
        "grid_current_rms_a": grid_current,
        "battery_current_max_a": battery_current_max,
        "battery_current_min_a": battery_current_min,
        "grid_line_peak_v": grid_voltage_peak,
        "dc_link_headroom_v": dc_link_headroom,
    }


def generate_report(results: dict, path: Path) -> None:
    """Save preliminary calculations as a Markdown report."""
    path.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "# Architecture Calculations",
        "",
        "Document ID: EVAD-CALC-001",
        "",
        "Status: Preliminary analytical estimates",
        "",
        "## Calculated Operating Points",
        "",
    ]

    for key, value in results.items():
        lines.append(f"- {key}: {value:.2f}")

    lines.extend([
        "",
        "## Assumptions and Limitations",
        "",
        "- Balanced three-phase grid",
        "- Sinusoidal fundamental grid current",
        "- Constant assumed charging efficiency",
        "- Constant assumed grid power factor",
        "- Rated battery-side power",
        "- No auxiliary-load allowance",
        "- No dynamic or switching simulation",
        "- No hardware measurements",
        "",
        "The DC-link headroom is a preliminary",
        "voltage comparison, not a guarantee",
        "of achievable converter operation.",
        "",
    ])

    path.write_text(
        "\n".join(lines),
        encoding="utf-8",
    )


def main() -> int:
    """Execute the architecture analysis."""
    try:
        config = load_configuration(CONFIG_FILE)
        results = calculate_operating_points(config)

        generate_report(results, REPORT_FILE)

    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Architecture analysis FAILED: {error}")
        return 1

    print("Architecture analysis PASSED")

    for name, value in results.items():
        print(f"{name}: {value:.2f}")

    print(f"Report generated: {REPORT_FILE}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())