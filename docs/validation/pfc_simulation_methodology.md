# PFC Simulation Methodology

Document ID: EVAD-VAL-003

Version: 0.1

Status: Preliminary

## Objective

Establish a reproducible ngspice and Python
simulation workflow for preliminary analysis
of the grid-side converter operating point.

## Model Type

Prescribed-current three-phase interface.

The model does not include physical
semiconductor switching.

## Electrical Assumptions

Grid:
Three-phase, 400 V RMS line-to-line.

Frequency:
50 Hz.

DC Link:
750 V nominal.

Rated DC Power:
11 kW.

Assumed efficiency:
95 percent.

Grid displacement power factor:
Unity.

## Simulation Tools

- ngspice
- Python 3.11+
- pytest

## Simulation Procedure

1. Read parameters from JSON.
2. Validate input parameters.
3. Calculate the expected operating point.
4. Generate a SPICE netlist.
5. Execute transient simulation.
6. Export waveform data.
7. Analyze the final two grid cycles.
8. Generate the engineering report.

## Verification Method

Compare calculated theoretical values
with values extracted from ngspice.

## Limitations

- Prescribed grid currents
- No physical AC-DC conversion model
- No switching devices
- No PWM modulation
- No active current regulation
- No DC-link control loop
- No switching loss analysis
- No demonstrated harmonic compliance

## Future Development

Develop a three-phase switching-level AFE
using semiconductor models, grid inductors,
PWM modulation, and feedback control.

## Engineering Status

Preliminary simulation framework.

Not suitable for hardware implementation.