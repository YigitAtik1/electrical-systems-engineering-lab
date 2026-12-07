from pathlib import Path

import matplotlib.pyplot as plt

from electromechanical_model import simulate


def main():

    result = simulate(
        supply_voltage=12.0,
        resistance=2.0,
        inductance=0.005,
        torque_constant=0.05,
        emf_constant=0.05,
        inertia=0.0001,
        friction_coefficient=0.0001,
        load_torque=0.0,
        initial_current=0.0,
        initial_angular_velocity=0.0,
        dt=0.0005,
        simulation_duration=1.0
    )

    time = result["time_history"]

    figures_directory = (
        Path(__file__).resolve().parent / "figures"
    )

    figures_directory.mkdir(
        parents=True,
        exist_ok=True
    )

    plots = [
        (
            "current_history",
            "Armature Current",
            "Current (A)",
            "electromechanical_current.png"
        ),
        (
            "angular_velocity_history",
            "Rotor Angular Velocity",
            "Angular Velocity (rad/s)",
            "electromechanical_speed.png"
        ),
        (
            "torque_history",
            "Electromagnetic Torque",
            "Torque (Nm)",
            "electromechanical_torque.png"
        ),
        (
            "back_emf_history",
            "Dynamic Back EMF",
            "Back EMF (V)",
            "electromechanical_back_emf.png"
        )
    ]

    for history_key, title, ylabel, filename in plots:

        plt.figure(figsize=(10, 5))

        plt.plot(time, result[history_key])

        plt.xlabel("Time (s)")
        plt.ylabel(ylabel)
        plt.title(title)

        plt.grid(True)
        plt.tight_layout()

        output_path = figures_directory / filename

        plt.savefig(output_path, dpi=300)
        plt.close()

        print(f"Generated: {output_path}")


if __name__ == "__main__":
    main()
