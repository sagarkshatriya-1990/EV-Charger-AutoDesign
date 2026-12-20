"""Tests for EV charger architecture calculations."""

from copy import deepcopy

import pytest

from automation.architecture_analysis import (
    CONFIG_FILE,
    calculate_operating_points,
    load_configuration,
)


@pytest.fixture
def configuration():
    """Load the baseline architecture."""
    return load_configuration(CONFIG_FILE)


def test_rated_power(configuration):
    """Verify the rated-power baseline."""
    results = calculate_operating_points(configuration)

    assert results["rated_power_w"] == 11000


def test_grid_current(configuration):
    """Verify estimated three-phase grid current."""
    results = calculate_operating_points(configuration)

    assert results["grid_current_rms_a"] == pytest.approx(
        16.8816,
        rel=1e-4,
    )


def test_battery_current(configuration):
    """Verify battery current at its minimum voltage."""
    results = calculate_operating_points(configuration)

    assert results["battery_current_max_a"] == pytest.approx(
        36.6667,
        rel=1e-4,
    )


def test_voltage_headroom(configuration):
    """Check nominal DC-link voltage headroom."""
    results = calculate_operating_points(configuration)

    assert results["dc_link_headroom_v"] > 0


def test_invalid_battery_range(configuration):
    """Reject an invalid voltage range."""
    invalid = deepcopy(configuration)

    invalid["battery"]["minimum_voltage_v"] = 600

    with pytest.raises(ValueError):
        calculate_operating_points(invalid)


def test_invalid_efficiency(configuration):
    """Reject impossible efficiency assumptions."""
    invalid = deepcopy(configuration)

    invalid["conversion"]["assumed_overall_efficiency"] = 1.2

    with pytest.raises(ValueError):
        calculate_operating_points(invalid)