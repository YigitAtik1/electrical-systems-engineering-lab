from electrical_model import current_derivative, forward_euler

def motor_torque(
    torque_constant: float,
    current: float
) -> float:
    motor_torque = torque_constant * current
    return (motor_torque)


def back_emf(
    emf_constant: float,
    angular_velocity: float
) -> float:
    back_emf=emf_constant * angular_velocity
    return (back_emf)


def angular_velocity_derivative(
    motor_torque: float,
    angular_velocity: float,
    friction_coefficient: float,
    load_torque: float,
    inertia: float
) -> float:
    angular_velocity_derivative=(motor_torque - friction_coefficient * angular_velocity - load_torque) / inertia
    return (angular_velocity_derivative)

def simulate(
    supply_voltage: float,
    resistance: float,
    inductance: float,
    torque_constant: float,
    emf_constant: float,
    inertia: float,
    friction_coefficient: float,
    load_torque: float,
    initial_current: float,
    initial_angular_velocity: float,
    dt: float,
    simulation_duration: float
) -> dict:

    steps = int(simulation_duration / dt)

    # Initial conditions
    current_history = [initial_current]
    angular_velocity_history = [initial_angular_velocity]
    torque_history = [
        motor_torque(torque_constant, initial_current)
    ]
    back_emf_history = [
        back_emf(emf_constant, initial_angular_velocity)
    ]
    time_history = [0.0]

    # Simulation loop
    for step in range(steps):

        current = current_history[-1]
        angular_velocity = angular_velocity_history[-1]

        # Electromechanical coupling
        motor_torque_value = motor_torque(
            torque_constant,
            current
        )

        back_emf_value = back_emf(
            emf_constant,
            angular_velocity
        )

        # Electrical derivative
        current_derivative_value = current_derivative(
            supply_voltage,
            current,
            back_emf_value,
            resistance,
            inductance
        )

        # Mechanical derivative
        angular_velocity_derivative_value = (
            angular_velocity_derivative(
                motor_torque_value,
                angular_velocity,
                friction_coefficient,
                load_torque,
                inertia
            )
        )

        # Forward Euler integration
        new_current = forward_euler(
            current,
            current_derivative_value,
            dt
        )

        new_angular_velocity = forward_euler(
            angular_velocity,
            angular_velocity_derivative_value,
            dt
        )

        # Data collection
        current_history.append(new_current)

        angular_velocity_history.append(
            new_angular_velocity
        )

        torque_history.append(
            motor_torque(torque_constant, new_current)
        )

        back_emf_history.append(
            back_emf(emf_constant, new_angular_velocity)
        )

        time_history.append((step + 1) * dt)

    # Simulation results
    return {
        "steps": steps,
        "time_history": time_history,
        "current_history": current_history,
        "angular_velocity_history": angular_velocity_history,
        "torque_history": torque_history,
        "back_emf_history": back_emf_history
    }