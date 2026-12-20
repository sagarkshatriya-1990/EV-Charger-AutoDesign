# Architecture Calculations

Document ID: EVAD-CALC-001

Status: Preliminary analytical estimates

## Calculated Operating Points

- rated_power_w: 11000.00
- grid_current_rms_a: 16.88
- battery_current_max_a: 36.67
- battery_current_min_a: 22.00
- grid_line_peak_v: 565.69
- dc_link_headroom_v: 184.31

## Assumptions and Limitations

- Balanced three-phase grid
- Sinusoidal fundamental grid current
- Constant assumed charging efficiency
- Constant assumed grid power factor
- Rated battery-side power
- No auxiliary-load allowance
- No dynamic or switching simulation
- No hardware measurements

The DC-link headroom is a preliminary
voltage comparison, not a guarantee
of achievable converter operation.
