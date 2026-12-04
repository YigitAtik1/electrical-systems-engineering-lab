import math
import matplotlib.pyplot as plt

# System parameters
supply_voltage: float = 12.0  # Supply voltage in volts
resistance: float = 2  # Armature resistance in ohms
inductance: float = 0.005  # Armature inductance in henrys   
back_emf: float = 0.0 # Back EMF in volts
current: float = 0.0  # Armature current in amperes
dt: float = 0.0005 # Time step for simulation in seconds
simulation_duration: float = 0.025  # Total simulation duration in seconds

# Electrical model
def current_derivative(supply_voltage: float, current: float, back_emf: float, resistance: float, inductance: float) -> float:
    return (supply_voltage - resistance * current - back_emf) / inductance

#Numerical Integration 
def forward_euler(current: float, current_derivative: float, dt: float) -> float:
    next_current = current + current_derivative * dt
    return next_current

# Analytical solution
def analytical_current(
    supply_voltage: float,
    resistance: float,
    inductance: float,
    time: float
) -> float:
    steady_state_current = supply_voltage / resistance
    tau = inductance / resistance
    return steady_state_current * (1 - math.exp(-time / tau))



# Simulation
steps = int(simulation_duration / dt)

max_error = 0.0
max_error_time = 0.0

time_history = [0.0]
numerical_history = [current]
analytical_history = [0.0]
error_history = [0.0]

for step in range(steps):
    derivative = current_derivative(
        supply_voltage,
        current,
        back_emf,
        resistance,
        inductance
    )

    next_current = forward_euler(current, derivative, dt)
    current = next_current

    time = (step + 1) * dt

    exact_current = analytical_current(
        supply_voltage,
        resistance,
        inductance,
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

    print(
        f"Time: {time * 1000:.2f} ms | "
        f"Euler: {current:.6f} A | "
        f"Analytical: {exact_current:.6f} A | "
        f"Error: {absolute_error:.6f} A"
    )

# Simulation summary
print("\nSimulation Summary")
print(f"Time step: {dt * 1000:.3f} ms")
print(f"Iterations: {steps}")
print(f"Maximum error: {max_error:.6f} A")
print(f"Maximum error time: {max_error_time * 1000:.3f} ms")

print(len(time_history))
print(len(numerical_history))
print(len(analytical_history))
print(len(error_history))

# Current response visualization
plt.plot(time_history, numerical_history, label="Forward Euler")
plt.plot(time_history, analytical_history, label="Analytical")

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
plt.plot(time_history, error_history, label="Absolute Numerical Error", color="red")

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