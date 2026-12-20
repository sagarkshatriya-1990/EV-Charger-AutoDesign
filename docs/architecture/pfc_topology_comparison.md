# PFC Topology Comparison

Document ID: EVAD-ARCH-002
Version: 0.1
Status: Preliminary

## Objective

Evaluate candidate bidirectional
three-phase AC-DC converter topologies.

## Candidate 1: Two-Level AFE

Advantages:

- Relatively simple converter structure
- Established control approaches
- Suitable for initial simulation automation

Challenges:

- High-voltage semiconductor selection
- Switching losses
- EMI and filter design

## Candidate 2: Three-Level T-Type AFE

Advantages:

- Multilevel switching capability
- Potential reduction in filter requirements
- Potential efficiency improvements

Challenges:

- More complex gate control
- Additional semiconductor devices
- Neutral-point management
- Protection complexity

## Candidate 3: Three-Level NPC AFE

Advantages:

- Reduced voltage stress per device
- Multilevel output voltage
- Potential harmonic improvements

Challenges:

- Additional components
- DC-link capacitor balancing
- Control complexity

## Preliminary Decision

Selected initial simulation baseline:

Three-phase two-level active front end.

Reason:

Establish a lower-complexity reference model
before developing three-level alternatives.

This is not the final hardware
topology selection.

## Future Evaluation

Selection will be reviewed using:

- Converter efficiency
- Semiconductor losses
- Device voltage stress
- Current harmonic distortion
- Filter requirements
- Thermal performance
- Component count
- Control complexity

## References

Texas Instruments TIDA-01606:
https://www.ti.com/tool/TIDA-01606