
import math
import matplotlib.pyplot as plt


# System parameters
supply_voltage: float = 12.0  # Volts
resistance: float = 2.0  # Ohms
inductance: float = 0.005  # Henries
back_emf: float = 0.0  # Volts
initial_current: float = 0.0  # Amperes
dt: float = 0.0005  # Seconds
simulation_duration: float = 0.025  # Seconds


# Electrical model
def current_derivative(
    supply_voltage: float,
    current: float,
    back_emf: float,
    resistance: float,
    inductance: float
) -> float:

    return (
        supply_voltage - resistance * current - back_emf
    ) / inductance


# Numerical integration
def forward_euler(
    current: float,
    current_derivative: float,
    dt: float
) -> float:

    return current + current_derivative * dt


# Analytical solution
def analytical_current(
    supply_voltage: float,
    resistance: float,
    inductance: float,
    back_emf: float,
    initial_current: float,
    time: float
) -> float:

    steady_state_current = (
        supply_voltage - back_emf
    ) / resistance

    tau = inductance / resistance

    return steady_state_current + (
        initial_current - steady_state_current
    ) * math.exp(-time / tau)


# Simulation
def simulate(
    supply_voltage: float,
    resistance: float,
    inductance: float,
    back_emf: float,
    initial_current: float,
    dt: float,
    simulation_duration: float
) -> dict:

    current = initial_current
    steps = int(simulation_duration / dt)

    max_error = 0.0
    max_error_time = 0.0

    time_history = [0.0]
    numerical_history = [initial_current]
    analytical_history = [initial_current]
    error_history = [0.0]

    for step in range(steps):

        derivative = current_derivative(
            supply_voltage,
            current,
            back_emf,
            resistance,
            inductance
        )

        current = forward_euler(
            current,
            derivative,
            dt
        )

        time = (step + 1) * dt

        exact_current = analytical_current(
            supply_voltage,
            resistance,
            inductance,
            back_emf,
            initial_current,
            time
        )

        absolute_error = abs(current - exact_current)

        time_history.append(time)
        numerical_history.append(current)
        analytical_history.append(exact_current)
        error_history.append(absolute_error)

        if absolute_error > max_error:
            max_error = absolute_error
            max_error_time = time

    return {
        "steps": steps,
        "time_history": time_history,
        "numerical_history": numerical_history,
        "analytical_history": analytical_history,
        "error_history": error_history,
        "max_error": max_error,
        "max_error_time": max_error_time
    }


# Main program
def main():

    # Execute simulation
    result = simulate(
        supply_voltage,
        resistance,
        inductance,
        back_emf,
        initial_current,
        dt,
        simulation_duration
    )

    # Simulation summary
    print("\nSimulation Summary")
    print(f"Time step: {dt * 1000:.3f} ms")
    print(f"Iterations: {result['steps']}")
    print(f"Maximum error: {result['max_error']:.6f} A")
    print(
        f"Maximum error time: "
        f"{result['max_error_time'] * 1000:.3f} ms"
    )

    # Current response visualization
    plt.figure()

    plt.plot(
        result["time_history"],
        result["numerical_history"],
        label="Forward Euler"
    )

    plt.plot(
        result["time_history"],
        result["analytical_history"],
        label="Analytical"
    )

    plt.xlabel("Time (s)")
    plt.ylabel("Current (A)")
    plt.title("DC Motor Electrical Transient Response")

    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        "dc-motor-control/figures/current_response.png",
        dpi=300
    )

    plt.close()

    # Numerical error visualization
    plt.figure()

    plt.plot(
        result["time_history"],
        result["error_history"],
        label="Absolute Numerical Error",
        color="red"
    )

    plt.xlabel("Time (s)")
    plt.ylabel("Absolute Error (A)")
    plt.title("Absolute Numerical Error")

    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        "dc-motor-control/figures/numerical_error.png",
        dpi=300
    )

    plt.close()


# Program entry point
if __name__ == "__main__":
    main()
