
import math
import pytest

from electrical_model import (
    current_derivative,
    forward_euler,
    analytical_current,
    simulate
)


def test_initial_current_derivative():

    result = current_derivative(
        12.0, 0.0, 0.0, 2.0, 0.005
    )

    assert result == pytest.approx(2400.0)


def test_first_euler_iteration():

    result = forward_euler(
        0.0, 2400.0, 0.0005
    )

    assert result == pytest.approx(1.2)


def test_analytical_initial_condition():

    result = analytical_current(
        12.0, 2.0, 0.005, 0.0, 3.0, 0.0
    )

    assert result == pytest.approx(3.0)


def test_analytical_time_constant():

    result = analytical_current(
        12.0, 2.0, 0.005, 0.0, 0.0, 0.0025
    )

    expected = 6.0 * (1 - math.exp(-1))

    assert result == pytest.approx(expected)


def test_constant_back_emf():

    result = analytical_current(
        12.0, 2.0, 0.005, 4.0, 0.0, 0.05
    )

    assert result == pytest.approx(4.0)


def test_simulation_data_integrity():

    result = simulate(
        12.0, 2.0, 0.005, 0.0, 0.0, 0.0005, 0.025
    )

    assert result["steps"] == 50

    assert len(result["time_history"]) == 51
    assert len(result["numerical_history"]) == 51
    assert len(result["analytical_history"]) == 51
    assert len(result["error_history"]) == 51

    assert result["numerical_history"][0] == 0.0
    assert result["time_history"][-1] == pytest.approx(0.025)


def test_maximum_error_regression():

    result = simulate(
        12.0, 2.0, 0.005, 0.0, 0.0, 0.0005, 0.025
    )

    assert result["max_error"] == pytest.approx(
        0.241197, abs=1e-6
    )

    assert result["max_error_time"] == pytest.approx(
        0.0025
    )


def test_time_step_convergence():

    coarse_result = simulate(
        12.0, 2.0, 0.005, 0.0, 0.0, 0.0005, 0.025
    )

    fine_result = simulate(
        12.0, 2.0, 0.005, 0.0, 0.0, 0.0001, 0.025
    )

    assert fine_result["max_error"] < coarse_result["max_error"]


def test_numerical_instability():

    result = simulate(
        12.0, 2.0, 0.005, 0.0, 0.0, 0.010, 0.05
    )

    deviations = [
        abs(current - 6.0)
        for current in result["numerical_history"]
    ]

    assert all(
        later > earlier
        for earlier, later in zip(deviations, deviations[1:])
    )
