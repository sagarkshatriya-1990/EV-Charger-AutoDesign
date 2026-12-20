"""Tests for the preliminary PFC automation framework."""

from copy import deepcopy
from typing import Any

import pytest

from automation.run_pfc import (
    calculate_parameters,
    load_parameters,
    validate_parameter_dictionary,
)


@pytest.fixture
def parameters():
    """Load the baseline PFC parameters."""
    return load_parameters()


def test_rated_power(parameters: Any):
    """Check DC-side nominal power."""
    results = calculate_parameters(parameters)

    assert results["dc_power_w"] == 11000


def test_grid_current(parameters: Any):
    """Check the analytical grid current."""
    results = calculate_parameters(parameters)

    assert results["grid_current_rms_a"] == pytest.approx(
        16.717,
        rel=1e-3,
    )


def test_dc_load(parameters: Any):
    """Check the nominal DC equivalent load."""
    results = calculate_parameters(parameters)

    assert results["dc_load_resistance_ohm"] == pytest.approx(
        51.136,
        rel=1e-3,
    )


def test_invalid_efficiency(parameters: Any):
    """Reject an invalid efficiency assumption."""
    invalid = deepcopy(parameters)

    invalid["converter"]["assumed_efficiency"] = 1.5

    with pytest.raises(ValueError):
        validate_parameter_dictionary(invalid)