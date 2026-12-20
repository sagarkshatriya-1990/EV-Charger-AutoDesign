# Interface Control Document

Document ID: EVAD-ARCH-004
Version: 0.1
Status: Preliminary

## 1. Purpose

Define the main interfaces between
the EV charger subsystems.

## 2. Grid Interface

Interface ID: IF-001

Subsystems:
AC Grid and Active Front End

Parameters:

- Three-phase AC voltage
- Phase currents
- Grid frequency
- Grid synchronization information

## 3. DC-Link Interface

Interface ID: IF-002

Subsystems:
Active Front End and DAB

Parameters:

- DC-link voltage
- DC-link current
- Power flow direction
- Voltage ripple
- Fault status

## 4. Battery Interface

Interface ID: IF-003

Subsystems:
DAB and Battery

Parameters:

- Battery voltage
- Battery current
- Battery temperature
- Charging command
- Power limits
- Fault status

## 5. Control Interface

Interface ID: IF-004

Subsystems:
Digital Controller and Power Stages

Signals:

- PWM commands
- Voltage measurements
- Current measurements
- Temperature measurements
- Protection inputs
- Converter enable signals

## 6. Communication Interface

Interface ID: IF-005

Signals and protocols:
TBD

Potential communication studies:

- CAN
- Ethernet
- EV communication protocols

## 7. Interface Verification

Future validation shall consider:

- Signal ranges
- Signal timing
- Command validity
- Fault propagation
- Measurement accuracy
- Control latency
- Safe-state behavior