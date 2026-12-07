
# Electrical Systems Engineering Lab

An applied engineering laboratory focused on electrical systems,
electronics, control systems, embedded systems, and engineering
validation.

The laboratory aims to translate engineering theory into practical,
testable, reproducible, and documented engineering implementations.

## Project 01 — DC Motor Control & Diagnostics

**Current milestone:** v0.2.0 — Electromechanical Modeling

**Development status:** Electrical and electromechanical modeling completed.
Extended model validation is the next milestone.

### Project Objective

Develop a DC motor simulation, control, and diagnostics system
through incremental engineering milestones, starting with electrical
modeling and progressing toward electromechanical modeling,
power electronics, embedded systems, closed-loop control,
telemetry, and fault detection.

### v0.1.0 Electrical Implementation

The current implementation simulates the electrical transient
response of a brushed DC motor.

It includes:

- Parametric electrical modeling
- Forward Euler numerical integration
- Generalized analytical current response
- Numerical and analytical solution comparison
- Simulation data collection
- Absolute error calculation
- Maximum error detection
- Time step convergence analysis
- Numerical stability analysis
- Automated response visualization
- Modular simulation architecture
- Automated validation and regression tests

## Engineering Model

### Electrical Equivalent Model

The electrical model is based on Kirchhoff's Voltage Law (KVL):

$$
V_s = Ri + L\frac{di}{dt} + E_b
$$

Rearranging the equation:

$$
\frac{di}{dt} = \frac{V_s-Ri-E_b}{L}
$$

Where:

| Symbol | Description | Unit |
|---|---|---|
| $V_s$ | Supply voltage | V |
| $R$ | Armature resistance | Ω |
| $L$ | Armature inductance | H |
| $i$ | Armature current | A |
| $E_b$ | Back electromotive force | V |
| $t$ | Time | s |

Under locked-rotor conditions, angular velocity and back EMF
are zero.

The current implementation also supports constant non-zero
back EMF as an independent model parameter.

Dynamic coupling between angular velocity and back EMF
will be introduced during electromechanical modeling.

### Numerical Solution

The current response is computed using the Forward Euler method:

$$
i_{n+1}=i_n+\frac{di}{dt}\Delta t
$$

Substituting the electrical differential equation:

$$
i_{n+1}=i_n+
\frac{V_s-Ri_n-E_b}{L}\Delta t
$$

At each simulation step, the current derivative is calculated
using the electrical model, and the armature current is updated
using numerical integration.

### Analytical Solution

The generalized analytical solution supports non-zero initial
current and constant back EMF:

$$
i(t)=I_{ss}+(i_0-I_{ss})e^{-t/\tau}
$$

The theoretical steady-state current is:

$$
I_{ss}=\frac{V_s-E_b}{R}
$$

The electrical time constant is:

$$
\tau=\frac{L}{R}
$$

For zero initial current and locked-rotor conditions,
the equation reduces to:

$$
i(t)=\frac{V_s}{R}(1-e^{-t/\tau})
$$

The analytical solution serves as a mathematical reference
for evaluating the numerical simulation.

## System Parameters

The default simulation uses the following assumed motor parameters:

| Parameter | Value |
|---|---:|
| Supply voltage | 12 V |
| Armature resistance | 2 Ω |
| Armature inductance | 5 mH |
| Back EMF | 0 V |
| Initial current | 0 A |
| Default time step | 0.5 ms |
| Simulation duration | 25 ms |
| Electrical time constant | 2.5 ms |
| Theoretical steady-state current | 6 A |

All internal calculations use SI units.

## Simulation Architecture

The implementation separates physical equations,
numerical integration, simulation execution, and visualization.

| Function | Responsibility |
|---|---|
| `current_derivative()` | Electrical differential equation |
| `forward_euler()` | Numerical integration |
| `analytical_current()` | Analytical reference solution |
| `simulate()` | Parametric simulation and data collection |
| `main()` | Simulation execution, reporting, and visualization |

The simulation function accepts physical and numerical
parameters independently.

### Simulation Inputs

- Supply voltage
- Armature resistance
- Armature inductance
- Constant back EMF
- Initial current
- Time step
- Simulation duration

### Simulation Outputs

The simulation returns a dictionary containing:

| Output | Description |
|---|---|
| `steps` | Number of integration steps |
| `time_history` | Simulation time history |
| `numerical_history` | Numerical current response |
| `analytical_history` | Analytical current response |
| `error_history` | Absolute numerical error history |
| `max_error` | Maximum sampled absolute error |
| `max_error_time` | Time of maximum sampled error |

The simulation function can be imported and executed
independently without automatically generating reports or figures.

This architecture enables reusable simulations, parameter studies,
stability experiments, and automated validation.

## Repository Structure

```text
electrical-systems-engineering-lab/
├── README.md
├── .gitignore
├── requirements.txt
├── dc-motor-control/
│   ├── electrical_model.py
│   ├── stability_analysis.py
│   └── figures/
│       ├── current_response.png
│       └── numerical_error.png
└── tests/
    └── test_electrical_model.py
```

## Environment and Requirements

### Development Environment

- Linux / WSL2
- Python 3.14.4
- Matplotlib 3.11.2
- Pytest 9.2.0

Python dependencies are recorded in `requirements.txt`.

### Installation

Clone the repository:

```bash
git clone https://github.com/YigitAtik1/electrical-systems-engineering-lab.git

cd electrical-systems-engineering-lab
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv

source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Verify dependency consistency:

```bash
python -m pip check
```

## Running the Simulation

Run the following command from the repository root:

```bash
python dc-motor-control/electrical_model.py
```

### Example Output

```text
Simulation Summary
Time step: 0.500 ms
Iterations: 50
Maximum error: 0.241197 A
Maximum error time: 2.500 ms
```

The simulation automatically generates the current response
and numerical error figures in:

```text
dc-motor-control/figures/
```

## Engineering Validation

### Initial Validation Results

The initial electrical model was evaluated using theoretical
calculations and numerical iteration checks.

| Validation Parameter | Result |
|---|---:|
| Initial current | 0 A |
| Initial current derivative | 2400 A/s |
| First Euler iteration | 1.2 A |
| Second Euler iteration | 2.16 A |
| Third Euler iteration | 2.928 A |
| Final numerical current | 5.999914 A |
| Final analytical current | 5.999728 A |
| Theoretical steady-state current | 6 A |
| Final absolute error | 0.000187 A |

### Electrical Transient Response

![Electrical Transient Response](dc-motor-control/figures/current_response.png)

The numerical and analytical responses converge toward
the same theoretical steady-state current.

For the default simulation parameters, the Forward Euler
solution overestimates the current during the transient response.

### Absolute Numerical Error

The absolute error is calculated at each simulation step:

$$
E_{abs}(t)=|i_{numerical}(t)-i_{analytical}(t)|
$$

![Absolute Numerical Error](dc-motor-control/figures/numerical_error.png)

For the default time step of 0.5 ms:

| Metric | Result |
|---|---:|
| Maximum absolute error | 0.241197 A |
| Maximum error time | 2.5 ms |
| Relative error at maximum absolute error | Approximately 6.36% |
| Final absolute error | 0.000187 A |

The maximum sampled error occurs at one electrical time constant.

Although the final numerical error is small, transient accuracy
must also be considered when selecting a numerical integration
method and simulation time step.

## Time Step Convergence Analysis

Two simulation time steps were evaluated to investigate
the relationship between numerical accuracy and computational cost.

| Time Step | Iterations | Maximum Absolute Error | Maximum Error Time |
|---:|---:|---:|---:|
| 0.500 ms | 50 | 0.241197 A | 2.500 ms |
| 0.100 ms | 250 | 0.044896 A | 2.500 ms |

### Key Findings

- Reducing the time step by a factor of five reduced the
  maximum absolute error by approximately 81.39%.
- The number of integration steps increased from 50 to 250.
- Maximum absolute error decreased by a factor of
  approximately 5.37.
- Both tested configurations reached their maximum sampled
  error at one electrical time constant.
- The observed results are consistent with the first-order
  convergence behavior of the Forward Euler method.

These results demonstrate the trade-off between numerical
accuracy and computational workload.

A more comprehensive convergence study may be performed
during extended model validation.

## Numerical Stability Analysis

### Theoretical Stability Condition

The Forward Euler equation can be rearranged as:

$$
i_{n+1}=
\left(1-\frac{R\Delta t}{L}\right)i_n+
\frac{(V_s-E_b)\Delta t}{L}
$$

The amplification factor is:

$$
q=1-\frac{\Delta t}{\tau}
$$

Defining the deviation from the steady-state current:

$$
e_n=i_n-I_{ss}
$$

The deviation evolves according to:

$$
e_{n+1}=qe_n
$$

Asymptotic numerical stability requires:

$$
|q|<1
$$

Therefore:

$$
0<\Delta t<2\tau
$$

For the current motor parameters:

$$
\tau=2.5\text{ ms}
$$

The theoretical stability boundary is:

$$
\Delta t_{critical}=5\text{ ms}
$$

### Numerical Stability Regions

| Time Step Condition | Amplification Factor | Behavior |
|---|---|---|
| $0 < \Delta t < \tau$ | $0 < q < 1$ | Monotonic convergence |
| $\Delta t = \tau$ | $q = 0$ | Immediate numerical equilibrium |
| $\tau < \Delta t < 2\tau$ | $-1 < q < 0$ | Oscillatory convergence |
| $\Delta t = 2\tau$ | $q = -1$ | Undamped oscillation |
| $\Delta t > 2\tau$ | $q < -1$ | Numerical divergence |

### Numerical Stability Experiment

Five time step configurations were evaluated using
a nominal simulation duration of 50 ms.

All physical motor parameters were kept constant.

| Time Step | Amplification Factor | Iterations | Final Current | Maximum Error | Behavior |
|---:|---:|---:|---:|---:|---|
| 0.5 ms | 0.8 | 100 | 6.000000 A | 0.241197 A | Monotonic convergence |
| 2.5 ms | 0.0 | 20 | 6.000000 A | 2.207277 A | Immediate numerical equilibrium |
| 4.0 ms | -0.6 | 12 | 5.986939 A | 4.811379 A | Oscillatory convergence |
| 5.0 ms | -1.0 | 10 | 0.000000 A | 6.812012 A | Undamped oscillation |
| 10.0 ms | -3.0 | 5 | 1464.000000 A | 1458.000000 A | Numerical divergence |

The observed numerical behavior agrees with the theoretical
stability conditions for the investigated electrical model.

The simulation uses integer integration step counts.
When the requested duration is not divisible by the time step,
the simulation ends at the last complete integration step.

For example, the 4 ms configuration ends at 48 ms
rather than the requested 50 ms.

### Stability vs. Accuracy

Numerical stability does not guarantee numerical accuracy.

At a time step of 2.5 ms, the Forward Euler method reaches
the numerical equilibrium current in one integration step.

However, the analytical solution at the same time is:

$$
i(\tau)=6(1-e^{-1})\approx3.792723\text{ A}
$$

| Metric | Result |
|---|---:|
| Numerical current | 6.000000 A |
| Analytical current | 3.792723 A |
| Absolute error | 2.207277 A |
| Relative error | Approximately 58.2% |

Although the numerical method is stable under this configuration,
its transient accuracy is poor.

The unstable 10 ms configuration also demonstrates that
an inappropriate integration time step can produce nonphysical
simulation results without any change in physical motor parameters.

### Running Stability Experiments

```bash
python dc-motor-control/stability_analysis.py
```

The experiment script reuses the simulation engine without
modifying the default simulation parameters or overwriting
the default response figures.

## Automated Validation Tests

The project includes nine automated validation tests covering
physical equations, numerical integration, analytical solutions,
data integrity, regression, convergence, and numerical instability.

### Test Coverage

| Test | Validation Objective | Status |
|---|---|---|
| Initial current derivative | Verify the electrical differential equation | PASS |
| First Euler iteration | Verify numerical integration | PASS |
| Analytical initial condition | Verify non-zero initial current | PASS |
| Analytical time constant | Verify analytical transient response | PASS |
| Constant back EMF | Verify theoretical steady-state behavior | PASS |
| Simulation data integrity | Verify iteration count and history lengths | PASS |
| Maximum error regression | Preserve established numerical results | PASS |
| Time step convergence | Verify error reduction with smaller time steps | PASS |
| Numerical instability | Verify increasing deviation under unstable conditions | PASS |

### Running Tests

```bash
PYTHONPATH=dc-motor-control python -m pytest -v
```

### Latest Validation Result

```text
9 passed in 0.33s
```

| Metric | Result |
|---|---:|
| Total tests | 9 |
| Passed | 9 |
| Failed | 0 |
| Observed execution time | 0.33 s |

Validation is performed against mathematical references
and expected numerical behavior.

Experimental hardware validation has not yet been performed.

## Engineering Design Decisions

- Use SI units consistently throughout the implementation.
- Separate physical model equations from numerical integration.
- Pass simulation parameters explicitly to calculation functions.
- Maintain independent initial conditions for each simulation.
- Return structured simulation results for reuse.
- Separate simulation calculations from reporting and visualization.
- Prevent automatic simulation execution when importing the model.
- Use analytical references to evaluate numerical accuracy.
- Evaluate both transient accuracy and numerical stability.
- Use reproducible parameter studies instead of manual source changes.
- Generate engineering figures directly from simulation data.
- Preserve established behavior through automated regression tests.
- Track Python dependencies for reproducibility.
- Develop the system incrementally through testable milestones.
- Avoid unnecessary architectural complexity during early development.

## Assumptions and Limitations

The current implementation is based on the following assumptions:

- Ideal and constant DC voltage source.
- Constant armature resistance and inductance.
- Constant back EMF within each simulation.
- Assumed motor parameters rather than manufacturer data.
- First-order Forward Euler numerical integration.
- No dynamic coupling between electrical and mechanical equations.
- No magnetic saturation modeling.
- No thermal modeling.
- No PWM switching or motor driver modeling.
- No sensor noise or measurement uncertainty modeling.

Current validation limitations include:

- Convergence analysis is limited to two time step configurations.
- Stability experiments use one physical motor parameter set.
- Automated tests cover selected mathematical and numerical behavior.
- Comprehensive input validation is not yet implemented.
- Simulation duration may be truncated to the last complete step.
- Figure paths assume execution from the repository root.
- No experimental hardware validation has been performed.

## Development Roadmap

### v0.1 — Electrical Modeling

**Status: Completed**

- [x] Electrical equivalent circuit
- [x] Electrical differential equation
- [x] Forward Euler implementation
- [x] Initial numerical simulation
- [x] Analytical solution implementation
- [x] Initial analytical validation
- [x] Absolute numerical error calculation
- [x] Maximum error detection
- [x] Time step convergence experiment
- [x] Response visualization
- [x] Numerical stability analysis
- [x] Automated validation tests
- [x] Generalized analytical model
- [x] Modular simulation architecture
- [x] Dependency management

### v0.2 — Electromechanical Modeling

**Status: Completed**

- [x] Motor torque equation
- [x] Angular velocity and acceleration
- [x] Rotor moment of inertia
- [x] Viscous friction modeling
- [x] External load torque
- [x] Dynamic back EMF
- [x] Coupled electrical and mechanical differential equations
- [x] Electromechanical numerical simulation
- [x] Current, torque, and speed visualization

### Future Milestones

| Milestone | Scope | Status |
|---|---|---|
| v0.1 | Electrical modeling | Completed |
| v0.2 | Electromechanical modeling | Completed |
| v0.3 | Extended model validation | Planned |
| v0.4 | PWM and motor driver | Planned |
| v0.5 | Sensors and measurement | Planned |
| v0.6 | Closed-loop PID control | Planned |
| v0.7 | Embedded system architecture | Planned |
| v0.8 | Telemetry | Planned |
| v0.9 | Fault detection and diagnostics | Planned |
| v1.0 | Integrated and validated engineering system | Planned |

## Engineering Methodology

The projects within this laboratory follow an iterative
engineering development approach:

**Model → Implement → Validate → Document → Iterate**

Each development milestone aims to produce a working,
measurable, reproducible, and documented engineering output.

The development process emphasizes:

- Physical system understanding
- Mathematical modeling
- Engineering assumptions
- Numerical accuracy and stability
- Software implementation
- System architecture
- Verification and validation
- Reproducibility
- Engineering documentation

The long-term objective is to develop integrated engineering
systems that connect electrical and mechanical models,
embedded implementation, control algorithms, telemetry,
and intelligent diagnostics.

---

## v0.2.0 — Electromechanical Modeling

### Physical Model

The electrical and mechanical domains are dynamically coupled.

$$
T_m = K_t i
$$

$$
E_b = K_e \omega
$$

$$
\frac{di}{dt} = \frac{V_s-Ri-K_e\omega}{L}
$$

$$
\frac{d\omega}{dt} = \frac{K_ti-b\omega-T_l}{J}
$$

Both state derivatives are evaluated before updating either
state variable using Forward Euler integration.

### Model Parameters

| Parameter | Value | Unit |
|---|---:|---|
| Supply voltage | 12 | V |
| Resistance | 2 | Ohm |
| Inductance | 0.005 | H |
| Torque constant | 0.05 | Nm/A |
| Back EMF constant | 0.05 | V/(rad/s) |
| Rotor inertia | 0.0001 | kg m² |
| Viscous friction | 0.0001 | Nm/(rad/s) |
| Load torque | 0 | Nm |
| Initial current | 0 | A |
| Initial angular velocity | 0 | rad/s |
| Time step | 0.0005 | s |
| Simulation duration | 1 | s |

### Initial Numerical Verification

| Time (ms) | Current (A) | Speed (rad/s) | Torque (Nm) | Back EMF (V) |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 |
| 0.5 | 1.2 | 0 | 0.06 | 0 |
| 1.0 | 2.16 | 0.3 | 0.108 | 0.015 |

### Steady-State Verification

$$
\omega_{ss} =
\frac{K_tV_s-RT_l}{Rb+K_tK_e}
$$

$$
i_{ss} = \frac{V_s-K_e\omega_{ss}}{R}
$$

| Metric | Analytical | Numerical |
|---|---:|---:|
| Current (A) | 0.444444 | 0.444449 |
| Angular velocity (rad/s) | 222.222222 | 222.222031 |
| Torque (Nm) | 0.022222 | 0.022222 |
| Back EMF (V) | 11.111111 | 11.111102 |

Maximum startup current: 5.580339 A.

Simulation steps: 2000.

### Engineering Visualization

#### Armature Current

![Current](dc-motor-control/figures/electromechanical_current.png)

#### Rotor Angular Velocity

![Speed](dc-motor-control/figures/electromechanical_speed.png)

#### Electromagnetic Torque

![Torque](dc-motor-control/figures/electromechanical_torque.png)

#### Dynamic Back EMF

![Back EMF](dc-motor-control/figures/electromechanical_back_emf.png)

### Running the Simulation

    python dc-motor-control/electromechanical_analysis.py

### Automated Verification

    PYTHONPATH=dc-motor-control python -m pytest -v

| Test category | Passed |
|---|---:|
| Electrical regression | 9/9 |
| Electromechanical verification | 12/12 |
| Total | 21/21 |

Recorded execution time: 0.34 seconds.

Verification includes physical equations, initial conditions,
Euler integration, data integrity, steady-state behavior,
external load response, and time step convergence.

### Model Limitations

- Assumed motor parameters rather than measured hardware data.
- Constant magnetic flux and linear electromagnetic coupling.
- Viscous friction only.
- Constant voltage and external load torque.
- Limited numerical convergence verification.
- No comprehensive parameter validation.
- No complete analytical transient comparison.
- No coupled-system numerical stability analysis.
- No experimental hardware validation.

### Next Milestone — v0.3.0 Extended Model Validation

- State-space representation.
- Analytical transient reference solution.
- Eigenvalue-based stability analysis.
- Load disturbance experiments.
- Energy and power balance verification.
- Extended parameter validation.
- Hardware validation planning.

