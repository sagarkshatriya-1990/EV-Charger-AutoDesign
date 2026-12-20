# Dual Active Bridge Architecture

Document ID: EVAD-ARCH-003
Version: 0.1
Status: Preliminary

## 1. Objective

Investigate an isolated bidirectional
DC-DC converter suitable for the
11 kW EV charger platform.

## 2. Selected Candidate

Dual Active Bridge (DAB)

## 3. Converter Components

The converter consists of:

- Primary active full bridge
- High-frequency transformer
- Power transfer inductance
- Secondary active full bridge
- DC-link interface
- Battery interface

## 4. Operating Parameters

Nominal primary DC voltage:
750 V

Secondary DC voltage range:
300-500 V

Rated transfer power:
11 kW

Switching frequency:
TBD

Transformer turns ratio:
TBD

Power transfer inductance:
TBD

## 5. Control Strategy

Initial control approach:

Single Phase Shift (SPS)

Future investigations:

- Extended Phase Shift
- Dual Phase Shift
- Triple Phase Shift

## 6. Bidirectional Operation

Positive power command:

Transfer power from DC link
toward the battery.

Negative power command:

Transfer power from battery
toward the DC link.

## 7. Validation Activities

- Power transfer characteristics
- Transformer turns-ratio selection
- Inductor current analysis
- RMS current stress
- Semiconductor losses
- Soft-switching operating range
- Battery voltage variation
- Bidirectional operating performance

## 8. Open Engineering Decisions

- Switching frequency
- Transformer turns ratio
- Total transfer inductance
- Semiconductor devices
- Gate driver requirements
- Transformer insulation requirements
- Thermal design

## 9. References

Texas Instruments TIDA-010054:
https://www.ti.com/tool/TIDA-010054

Imperix DAB control:
https://imperix.com/doc/implementation/dual-active-bridge-control