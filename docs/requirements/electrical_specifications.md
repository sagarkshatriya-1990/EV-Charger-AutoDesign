# Electrical Specifications

Document ID: EVAD-REQ-002
Version: 0.1
Status: Preliminary

## 1. Rated Power

Nominal power transfer: 11 kW

The design shall investigate bidirectional
power flow at nominal rated power.

## 2. Grid Interface

Proposed configuration: Three-phase AC

Nominal line-to-line voltage: 400 V RMS

Nominal frequency: 50 Hz

Voltage and frequency tolerances: TBD

## 3. DC Link

Proposed nominal voltage: 750 V DC

Voltage tolerance: TBD

DC-link ripple requirement: TBD

Maximum transient voltage: TBD

## 4. Battery Interface

Proposed battery voltage range:

300 V to 500 V DC

Battery current limits: TBD

Battery charging profile: TBD

## 5. Power Conversion

Grid Side:
Bidirectional AC-DC conversion

Battery Side:
Isolated bidirectional DC-DC conversion

Candidate topology:
Dual Active Bridge

Final topology selection remains open.

## 6. Efficiency

Preliminary rated-power efficiency target:

>= 95%

This is a proposed engineering target,
not a validated performance result.

## 7. Control

Control architecture shall investigate:

- Grid current control
- DC-link voltage control
- Battery current control
- Battery voltage control
- Bidirectional power flow
- Supervisory state management

## 8. Protection

The design shall evaluate:

- AC overcurrent
- DC overcurrent
- DC-link overvoltage
- Battery overvoltage
- Short circuits
- Overtemperature
- Isolation faults
- Grid abnormalities

Protection thresholds: TBD

## 9. Open Decisions

- Final grid operating range
- Final DC-link operating range
- AC-DC topology selection
- DAB operating strategy
- Switching frequencies
- Semiconductor selection
- Transformer design requirements
- Cooling technology
- Detailed safety