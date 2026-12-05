
from electrical_model import simulate


# Physical parameters
supply_voltage = 12.0
resistance = 2.0
inductance = 0.005
back_emf = 0.0
initial_current = 0.0

# Experiment parameters
simulation_duration = 0.05
time_steps = [
    0.0005,
    0.0025,
    0.004,
    0.005,
    0.010
]

tau = inductance / resistance

for dt in time_steps:

    q = 1 - dt / tau

    result = simulate(
        supply_voltage,
        resistance,
        inductance,
        back_emf,
        initial_current,
        dt,
        simulation_duration
    )

    print(f"\nTime step: {dt * 1000:.3f} ms")
    print(f"Amplification factor: {q:.3f}")
    print(f"Iterations: {result['steps']}")
    print(f"Final current: {result['numerical_history'][-1]:.6f} A")
    print(f"Maximum error: {result['max_error']:.6f} A")
    print(f"Current history: {result['numerical_history']}")
