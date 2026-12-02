
# Electrical Systems Engineering Lab

An applied engineering laboratory focused on electrical systems,
electronics, control systems, embedded systems, and engineering
validation.

## Project 01 — DC Motor Control & Diagnostics

### Current Implementation

A numerical simulation of the electrical transient response
of a brushed DC motor under locked-rotor conditions.

### Engineering Model

The electrical model is based on Kirchhoff's Voltage Law:

V = R*i + L*di/dt + Eb

The current response is computed using the Forward Euler method.

### System Parameters

| Parameter | Value |
|---|---|
| Supply voltage | 12 V |
| Armature resistance | 2 ohm |
| Armature inductance | 5 mH |
| Back EMF | 0 V |
| Initial current | 0 A |
| Time step | 0.5 ms |
| Simulation duration | 25 ms |

### Run

```bash
python3 dc-motor-control/electrical_model.py
```

### Initial Validation Results

| Test | Result |
|---|---|
| Initial current derivative | 2400 A/s |
| First Euler iteration | 1.2 A |
| Second Euler iteration | 2.16 A |
| Third Euler iteration | 2.928 A |
| Final simulated current | 5.999914 A |
| Theoretical steady-state current | 6 A |

### Assumptions and Limitations

- Ideal DC voltage source
- Constant resistance and inductance
- Locked rotor
- Zero back EMF
- Assumed motor parameters
- First-order numerical integration
- No mechanical or thermal modeling
- No experimental hardware validation

### Development Roadmap

- [x] Electrical equivalent circuit
- [x] Electrical differential equation
- [x] Forward Euler implementation
- [x] Initial numerical simulation
- [ ] Analytical validation
- [ ] Response visualization
- [ ] Electromechanical modeling
- [ ] PWM and motor driver
- [ ] Closed-loop control
- [ ] Telemetry and fault detection
