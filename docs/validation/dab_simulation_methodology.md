# DAB Simulation Methodology

Document ID: EVAD-VAL-005
Version: 0.1
Status: Preliminary

## Objective

Develop a reproducible analytical and
switching-waveform simulation workflow
for an 11 kW bidirectional DAB converter.

## Converter Architecture

- Primary active bridge
- High-frequency transformer
- Transfer inductance
- Secondary active bridge

## Model Implementation

The simplified ngspice model replaces
the two active bridges with ideal
bipolar square-wave voltage sources.

The transformer is represented
using a primary-referred voltage ratio.

A series resistor represents
lumped conductive loss.

## Control Method

Single Phase Shift (SPS).

Positive phase shift represents G2V.

Negative phase shift represents V2G.

## Validation Activities

- Theoretical power calculation
- Phase-shift calculation
- Forward power transfer
- Reverse power transfer
- Battery voltage sweep
- Inductor RMS current measurement
- Series resistive loss calculation

## Limitations

- No explicit transformer
- No semiconductor device model
- No dead-time implementation
- No ZVS verification
- No switching loss model
- No magnetic saturation analysis
- No closed-loop control
- No hardware measurements

## Future Development

- Explicit transformer model
- SiC MOSFET switching simulation
- Semiconductor loss calculations
- Transformer leakage and magnetizing inductance
- ZVS boundary analysis
- Battery current control
- Digital control-loop simulation

## Engineering Status

Preliminary simulation model.

Not approved for hardware implementation.