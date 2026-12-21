"""Automated checks for DAB SPS calculations."""


import pytest

from automation.run_dab import (
    load_config,
    maximum_power,
    power_transfer,
    solve_phase_shift,
)


@pytest.fixture
def dab():
    """Load preliminary DAB parameters."""
    return load_config()["dab"]


def test_maximum_power(dab):
    """Check ideal maximum power."""
    assert maximum_power(dab, 400) == pytest.approx(
        18750,
        rel=1e-6,
    )


def test_forward_power(dab):
    """Verify forward phase-shift solution."""
    phase = solve_phase_shift(dab, 400, 11000)

    assert 0 < phase < 0.5

    assert power_transfer(
        dab, 400, phase
    ) == pytest.approx(11000, rel=1e-6)


def test_reverse_power(dab):
    """Verify reverse power direction."""
    phase = solve_phase_shift(dab, 400, -11000)

    assert phase < 0

    assert power_transfer(
        dab, 400, phase
    ) == pytest.approx(-11000, rel=1e-6)


def test_zero_power(dab):
    """Zero power requires zero phase shift."""
    assert solve_phase_shift(dab, 400, 0) == 0


def test_unreachable_power(dab):
    """Reject an infeasible ideal power command."""
    with pytest.raises(ValueError):
        solve_phase_shift(dab, 300, 20000)


def test_invalid_phase_shift(dab):
    """Reject phase shifts outside the supported range."""
    with pytest.raises(ValueError):
        power_transfer(dab, 400, 0.75)