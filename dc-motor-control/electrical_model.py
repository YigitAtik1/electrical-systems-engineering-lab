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

# Simulation
steps = int(simulation_duration / dt)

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

    print(f"Time: {time * 1000:.2f} ms | Current: {current:.6f} A")