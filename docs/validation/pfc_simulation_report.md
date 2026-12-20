# PFC Interface Simulation Report

Document ID: EVAD-VAL-002

Status: Preliminary simulation

## Model Classification

Prescribed-current, non-switching surrogate.

The AC and DC operating points are independently
imposed and are not physically coupled by a
power-electronic converter model.

## Analytical Operating Point

- AC power: 11578.95 W
- DC power: 11000.00 W
- Grid current: 16.71 A RMS

## ngspice Results

- phase_a_current_rms_a: 16.692
- phase_b_current_rms_a: 16.723
- phase_c_current_rms_a: 16.724
- ac_power_w: 11578.947
- dc_link_voltage_mean_v: 750.000

## Limitations

- Grid currents are prescribed, not controlled.
- DC-link voltage is not actively regulated.
- AC-to-DC energy conversion is not physically modeled.
- Switching devices and gate signals are absent.
- No converter losses are simulated.
- Power factor is imposed by the current waveforms.
- No harmonic compliance is demonstrated.
- No experimental validation is claimed.

## Conclusion

This simulation validates basic waveform generation,
ngspice execution, and automated result extraction.

It does not validate the complete PFC converter.
