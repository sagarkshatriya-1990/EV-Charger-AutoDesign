"""Tests for DAB current-control design."""

from copy import deepcopy

import pytest
from python_control.dab_current_control import (
    analyze_stability,
    dab_power,
    design_controller,
    load_config,
    phase_for_current,
    simulate_digital_control,
)


@pytest.fixture
def config():
    return load_config()


def test_positive_power(config):
    """Positive phase shift must transfer positive power."""

    assert dab_power(config, 0.1) > 0


def test_zero_power(config):
    """Zero phase shift produces zero ideal power."""

    assert dab_power(config, 0) == 0


def test_controller_gains(config):
    """Calculated controller gains must be positive."""

    design = design_controller(config)

    assert design["kp"] > 0
    assert design["ki"] > 0


def test_closed_loop_stability(config):
    """Continuous linear closed-loop poles must be stable."""

    design = design_controller(config)

    result = analyze_stability(design)

    assert result["stable"]


def test_phase_shift_solution(config):
    """Nominal current command should be feasible."""

    phase = phase_for_current(config, 25)

    assert 0 < phase < 0.5


def test_current_tracking(config):
    """Behavioral model should approach the final reference."""

    design = design_controller(config)

    response = simulate_digital_control(config, design)

    final_current = response[-1][2]

    assert final_current == pytest.approx(25, abs=0.5)


def test_invalid_reference(config):
    """Reject a reference beyond the rated-power limit."""

    invalid = deepcopy(config)

    invalid["simulation"]["final_current_a"] = 100

    # The feasibility check is performed by phase_for_current
    # against the ideal SPS maximum power.
    with pytest.raises(ValueError):
        phase_for_current(invalid, 100)