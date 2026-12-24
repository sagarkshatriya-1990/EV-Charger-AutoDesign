"""Generate Bode plots for the DAB current controller."""

from pathlib import Path

import matplotlib

import control as ct

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from dab_current_control import (
    design_controller,
    load_config,
)

ROOT = Path(__file__).resolve().parents[2]

OUTPUT = (
    ROOT / "control" / "python_control"
    / "results" / "dab_bode.png"
)


def main():
    """Generate continuous-model open-loop Bode plot."""

    config = load_config()

    design = design_controller(config)

    frequencies = np.logspace(0, 5, 1000)

    response = ct.frequency_response(
        design["open_loop"],
        frequencies,
    )

    magnitude = np.asarray(response.magnitude).flatten()
    phase = np.asarray(response.phase).flatten()

    figure, axes = plt.subplots(2, 1, sharex=True)

    axes[0].semilogx(
        frequencies / (2 * np.pi),
        20 * np.log10(magnitude),
    )

    axes[0].set_ylabel("Magnitude (dB)")

    axes[1].semilogx(
        frequencies / (2 * np.pi),
        np.degrees(phase),
    )

    axes[1].set_ylabel("Phase (degrees)")
    axes[1].set_xlabel("Frequency (Hz)")

    figure.tight_layout()

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    figure.savefig(OUTPUT)

    plt.close(figure)

    print(f"Bode plot saved: {OUTPUT}")


if __name__ == "__main__":
    main()