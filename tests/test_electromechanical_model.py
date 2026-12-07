import pytest

from electromechanical_model import (
    motor_torque,
    back_emf,
    angular_velocity_derivative,
    simulate
)


DEFAULT_PARAMETERS = {
    "supply_voltage": 12.0,
    "resistance": 2.0,
    "inductance": 0.005,
    "torque_constant": 0.05,
    "emf_constant": 0.05,
    "inertia": 0.0001,
    "friction_coefficient": 0.0001,
    "load_torque": 0.0,
    "initial_current": 0.0,
    "initial_angular_velocity": 0.0,
    "dt": 0.0005,
    "simulation_duration": 1.0
}


def run_simulation(**overrides):
    parameters = DEFAULT_PARAMETERS.copy()
    parameters.update(overrides)
    return simulate(**parameters)


def test_motor_torque():
    assert motor_torque(0.05, 2.0) == pytest.approx(0.1)


def test_back_emf():
    assert back_emf(0.05, 100.0) == pytest.approx(5.0)


def test_angular_acceleration():
    result = angular_velocity_derivative(
        0.1, 0.0, 0.0001, 0.0, 0.0001
    )
    assert result == pytest.approx(1000.0)


def test_viscous_friction():
    result = angular_velocity_derivative(
        0.0, 100.0, 0.0001, 0.0, 0.0001
    )
    assert result == pytest.approx(-100.0)


def test_external_load_torque():
    result = angular_velocity_derivative(
        0.1, 0.0, 0.0001, 0.04, 0.0001
    )
    assert result == pytest.approx(600.0)


def test_initial_conditions():
    result = run_simulation(
        initial_current=2.0,
        initial_angular_velocity=100.0
    )

    assert result["time_history"][0] == 0.0
    assert result["current_history"][0] == 2.0
    assert result["angular_velocity_history"][0] == 100.0
    assert result["torque_history"][0] == pytest.approx(0.1)
    assert result["back_emf_history"][0] == pytest.approx(5.0)


def test_first_euler_iteration():
    result = run_simulation(simulation_duration=0.0005)

    assert result["current_history"][1] == pytest.approx(1.2)
    assert result["angular_velocity_history"][1] == pytest.approx(0.0)
    assert result["torque_history"][1] == pytest.approx(0.06)
    assert result["back_emf_history"][1] == pytest.approx(0.0)


def test_second_euler_iteration():
    result = run_simulation(simulation_duration=0.001)

    assert result["current_history"][2] == pytest.approx(2.16)
    assert result["angular_velocity_history"][2] == pytest.approx(0.3)
    assert result["torque_history"][2] == pytest.approx(0.108)
    assert result["back_emf_history"][2] == pytest.approx(0.015)


def test_history_integrity():
    result = run_simulation()

    assert result["steps"] == 2000

    for key in (
        "time_history",
        "current_history",
        "angular_velocity_history",
        "torque_history",
        "back_emf_history"
    ):
        assert len(result[key]) == 2001

    assert result["time_history"][-1] == pytest.approx(1.0)


def test_steady_state():
    result = run_simulation()

    assert result["current_history"][-1] == pytest.approx(
        4 / 9, rel=1e-4
    )

    assert result["angular_velocity_history"][-1] == pytest.approx(
        2000 / 9, rel=1e-4
    )


def test_loaded_motor_behavior():
    no_load = run_simulation()
    loaded = run_simulation(load_torque=0.05)

    assert (
        loaded["current_history"][-1]
        > no_load["current_history"][-1]
    )

    assert (
        loaded["angular_velocity_history"][-1]
        < no_load["angular_velocity_history"][-1]
    )

    assert (
        loaded["torque_history"][-1]
        > no_load["torque_history"][-1]
    )

    assert loaded["current_history"][-1] == pytest.approx(
        37 / 27, rel=1e-4
    )

    assert loaded["angular_velocity_history"][-1] == pytest.approx(
        5000 / 27, rel=1e-4
    )


def test_time_step_convergence():
    coarse = run_simulation(
        dt=0.001,
        simulation_duration=0.01
    )

    fine = run_simulation(
        dt=0.0005,
        simulation_duration=0.01
    )

    reference = run_simulation(
        dt=0.00001,
        simulation_duration=0.01
    )

    for key in (
        "current_history",
        "angular_velocity_history"
    ):
        reference_value = reference[key][-1]

        coarse_error = abs(
            coarse[key][-1] - reference_value
        )

        fine_error = abs(
            fine[key][-1] - reference_value
        )

        assert fine_error < coarse_error
