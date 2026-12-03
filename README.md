
# Electrical Systems Engineering Lab

An applied engineering laboratory focused on electrical systems,
electronics, control systems, embedded systems, and engineering
validation.

The laboratory aims to translate engineering theory into practical,
testable, and documented engineering implementations.

## Project 01 — DC Motor Control & Diagnostics

### Project Objective

Develop a DC motor simulation, control, and diagnostics system
through incremental engineering milestones, starting with electrical
modeling and progressing toward electromechanical modeling,
closed-loop control, telemetry, and fault detection.

### Current Implementation

The current implementation simulates the electrical transient
response of a brushed DC motor under locked-rotor conditions.

It includes:

- Parametric electrical modeling
- Forward Euler numerical integration
- Analytical current response calculation
- Numerical and analytical solution comparison
- Absolute error calculation
- Maximum error detection
- Time step convergence analysis

### Engineering Model

The electrical model is based on Kirchhoff's Voltage Law (KVL):

$$
V_s = Ri + L\frac{di}{dt} + E_b
$$

Rearranging the equation:

$$
\frac{di}{dt} = \frac{V_s - Ri - E_b}{L}
$$

Under locked-rotor conditions, the angular velocity and back EMF
are zero.

### Numerical Solution

The current response is computed using the Forward Euler method:

$$
i_{n+1} = i_n + \frac{di}{dt}\Delta t
$$

At each simulation step, the current derivative is calculated
using the electrical model, and the armature current is updated
using numerical integration.

### Analytical Solution

For a constant DC supply, zero initial current, constant resistance
and inductance, and locked-rotor conditions, the analytical
current response is:

$$
i(t) = \frac{V_s}{R}(1-e^{-t/\tau})
$$

The electrical time constant is:

$$
\tau = \frac{L}{R}
$$

The theoretical steady-state current is:

$$
I_{ss} = \frac{V_s}{R}
$$

The analytical solution serves as a mathematical reference
for validating the numerical simulation.

### System Parameters

| Parameter | Value |
|---|---|
| Supply voltage | 12 V |
| Armature resistance | 2 Ω |
| Armature inductance | 5 mH |
| Back EMF | 0 V |
| Initial current | 0 A |
| Default time step | 0.5 ms |
| Simulation duration | 25 ms |
| Electrical time constant | 2.5 ms |
| Theoretical steady-state current | 6 A |

### Repository Structure

```text
electrical-systems-engineering-lab/
├── README.md
├── .gitignore
└── dc-motor-control/
    └── electrical_model.py
```

### Requirements

- Python 3
- Python standard library (`math`)

No external Python dependencies are required for the
current implementation.

### Run

```bash
python3 dc-motor-control/electrical_model.py
```

To display only the simulation summary:

```bash
python3 dc-motor-control/electrical_model.py | tail -n 5
```

### Example Output

```text
Time: 0.50 ms | Euler: 1.200000 A | Analytical: 1.087615 A | Error: 0.112385 A
Time: 1.00 ms | Euler: 2.160000 A | Analytical: 1.978080 A | Error: 0.181920 A
Time: 1.50 ms | Euler: 2.928000 A | Analytical: 2.707130 A | Error: 0.220870 A

Simulation Summary
Time step: 0.500 ms
Iterations: 50
Maximum error: 0.241197 A
Maximum error time: 2.500 ms
```

### Initial Validation Results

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

### Numerical Error Analysis

The absolute numerical error is calculated at each simulation
step by comparing the Forward Euler solution against the
analytical solution.

$$
E_{abs}(t) = |i_{numerical}(t)-i_{analytical}(t)|
$$

The simulation also records the maximum absolute error and
the corresponding simulation time.

For the default time step of 0.5 ms, the maximum sampled
absolute error is 0.241197 A, occurring at 2.5 ms.

Although both solutions converge toward the same steady-state
current, the numerical solution overestimates the current
during the transient response for the tested conditions.

### Time Step Convergence Experiment

Two simulation time steps were evaluated to investigate
the relationship between numerical accuracy and
computational cost.

| Time Step | Iterations | Maximum Absolute Error | Maximum Error Time |
|---:|---:|---:|---:|
| 0.500 ms | 50 | 0.241197 A | 2.500 ms |
| 0.100 ms | 250 | 0.044896 A | 2.500 ms |

#### Key Findings

- Reducing the time step by a factor of five reduced the
  maximum absolute error by approximately 81.39%.
- The number of simulation iterations increased from
  50 to 250.
- The maximum absolute error decreased by a factor of
  approximately 5.37.
- Both tested configurations reached their maximum sampled
  error at one electrical time constant.
- The observed results are consistent with the first-order
  convergence behavior of the Forward Euler method.

These results demonstrate the trade-off between numerical
accuracy and computational cost.

A more comprehensive convergence and stability analysis
will be performed in subsequent development iterations.

### Engineering Design Decisions

- Use SI units consistently throughout the implementation.
- Use parametric functions instead of hardcoded equations.
- Keep electrical modeling and numerical integration separate.
- Pass required parameters explicitly to calculation functions.
- Use an analytical reference to evaluate numerical accuracy.
- Develop the system incrementally through small,
  testable engineering milestones.
- Avoid unnecessary external dependencies during the
  initial modeling phase.

### Assumptions and Limitations

- Ideal and constant DC voltage source.
- Constant armature resistance and inductance.
- Locked-rotor operating conditions.
- Zero back EMF.
- Zero initial armature current.
- Assumed motor parameters rather than manufacturer data.
- First-order numerical integration.
- No mechanical or thermal modeling.
- No magnetic saturation modeling.
- Analytical validation is limited to the current
  locked-rotor model.
- Convergence analysis is currently limited to two
  time step configurations.
- No automated regression tests yet.
- No experimental hardware validation.

### Development Roadmap

#### v0.1 — Electrical Modeling

- [x] Electrical equivalent circuit
- [x] Electrical differential equation
- [x] Forward Euler implementation
- [x] Initial numerical simulation
- [x] Analytical solution implementation
- [x] Initial analytical validation
- [x] Absolute numerical error calculation
- [x] Maximum error detection
- [x] Initial time step convergence experiment
- [ ] Response visualization
- [ ] Numerical stability analysis
- [ ] Automated validation tests

#### Future Milestones

- [ ] v0.2 — Electromechanical modeling
- [ ] v0.3 — Extended model validation
- [ ] v0.4 — PWM and motor driver
- [ ] v0.5 — Sensors and measurement
- [ ] v0.6 — Closed-loop PID control
- [ ] v0.7 — Embedded system architecture
- [ ] v0.8 — Telemetry
- [ ] v0.9 — Fault detection and diagnostics
- [ ] v1.0 — Integrated and validated engineering system

## Engineering Methodology

The projects within this laboratory follow an iterative
engineering development approach:

**Build → Understand → Validate → Document → Iterate**

Each development milestone aims to produce a working,
measurable, and reproducible engineering output while
documenting the underlying mathematical models, assumptions,
design decisions, validation results, and limitations.
