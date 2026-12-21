# DAB Simulation Report

Document ID: EVAD-VAL-004

Status: Preliminary switching surrogate

## Configuration

- Direction: V2G
- Primary voltage: 750 V
- Battery voltage: 400 V
- Switching frequency: 50000 Hz
- Phase shift: -0.178545

## Analytical Result

- Ideal transferred power: -11000.00 W

## ngspice Results

- primary_power_w: -17118.251
- secondary_power_w: -17315.338
- inductor_current_rms_a: 31.172
- series_resistive_loss_w: 194.341

## Model Limitations

- Ideal controlled bridge-voltage sources
- Transformer represented by referred voltage ratio
- No explicit semiconductor switches
- No magnetizing branch or core model
- No switching or core loss model
- Simplified lumped series resistance
- No zero-voltage-switching verification
- No closed-loop battery regulation
- No hardware validation

## References

TI DAB topology overview:
https://www.ti.com/lit/pdf/SLUP437

Imperix DAB control:
https://imperix.com/doc/implementation/dab-converter-control
