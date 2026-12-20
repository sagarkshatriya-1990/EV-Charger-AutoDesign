# EV Charger System Architecture

Document ID: EVAD-ARCH-001
Version: 0.1
Status: Preliminary

## 1. Purpose

Define the preliminary system architecture
for the 11 kW bidirectional EV charger.

## 2. System Overview

The architecture consists of:

1. Three-phase AC grid interface
2. Grid protection and EMI filtering
3. Bidirectional AC-DC converter
4. High-voltage DC link
5. Isolated bidirectional DC-DC converter
6. Battery interface
7. Digital control system
8. Sensing and protection
9. Thermal and mechanical subsystems

## 3. Preliminary Electrical Specifications

Rated Power: 11 kW

Grid: Three-phase 400 V AC

Grid Frequency: 50 Hz

Nominal DC Link: 750 V DC

Battery Voltage Range: 300-500 V DC

Operating Modes:
- Grid-to-Vehicle
- Vehicle-to-Grid

All electrical values are preliminary
engineering assumptions.

## 4. AC-DC Conversion

A bidirectional active front end
is required for grid-connected
charging and discharging studies.

Candidate architectures:

- Two-level active rectifier
- Three-level T-type active rectifier
- Three-level NPC active rectifier

The simulation baseline will initially
use a two-level active rectifier.

A three-level alternative will
remain under evaluation.

## 5. Isolated DC-DC Conversion

A Dual Active Bridge converter
is selected as the preliminary
simulation architecture.

The DAB consists of:

- Primary full bridge
- High-frequency transformer
- Power transfer inductance
- Secondary full bridge

## 6. Control Architecture

The planned controls include:

- Grid synchronization
- Grid current regulation
- DC-link voltage regulation
- DAB power control
- Battery current control
- Battery voltage regulation
- Supervisory control
- Fault management

Detailed control-loop ownership
will be defined before implementation.

## 7. Energy Flow

G2V:

AC grid supplies power to the
battery through the AFE and DAB.

V2G:

Battery supplies power to the
grid through the DAB and AFE.

## 8. Engineering Interfaces

Primary interfaces:

- AC grid to AFE
- AFE to DC link
- DC link to DAB
- DAB to battery
- Sensors to controller
- Controller to gate drivers
- Protection to supervisory control

## 9. Safety and Limitations

This architecture is intended
for simulation and engineering analysis.

No hardware safety certification
or grid-interconnection approval
has been demonstrated.

## 10. Next Activities

- PFC converter modeling
- DAB analytical modeling
- Control architecture validation
- DC-link sizing
- Filter design
- Loss estimation
- Protection requirements refinement