# EV Charger Control Architecture

Document ID: EVAD-CTRL-002
Version: 0.1
Status: Preliminary

## 1. Objective

Define the control architecture for the
11 kW bidirectional EV charger.

## 2. Grid-Side Control

Planned functions:

- Grid synchronization
- Grid current control
- DC-link voltage regulation
- Active and reactive power control

Implementation status:
Not implemented in this milestone.

## 3. DAB Control

The initial implementation includes:

- Average battery-current reference
- PI current control
- Phase-shift command generation
- Simplified dynamic plant response
- Continuous-time loop analysis

## 4. Battery Voltage Control

Planned functions:

- Battery voltage reference
- Charging current limitation
- Constant-current operation
- Constant-voltage operation

Implementation status:
Not implemented in this milestone.

## 5. DC-Link Control

Planned functions:

- DC-link voltage measurement
- Voltage reference
- Grid-side power balancing
- Overvoltage response

Implementation status:
Not implemented in this milestone.

## 6. Digital Implementation

Initial control sampling period:

50 microseconds

The controller uses sampled current feedback.

The first-order plant dynamics are assumed.

## 7. Control Validation

Current milestone:

- Continuous-time stability analysis
- PI gain calculation
- Digital behavioral simulation
- Current-reference step response

Future validation:

- Switching-level closed-loop integration
- Measurement noise
- Sampling and computation delays
- Parameter variation
- Fault response
- Controller saturation
- Hardware-in-the-loop validation

## 8. Engineering Limitations

Controller gains are preliminary.

No experimentally identified plant
or production controller is available.

No hardware validation is claimed.