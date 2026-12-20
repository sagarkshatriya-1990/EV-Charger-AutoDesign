# ADR-001: Preliminary Converter Architecture

Status: Proposed

## Context

The project requires a converter
architecture supporting 11 kW
bidirectional power transfer.

The architecture must support
automated electrical and
control simulations.

## Decision

Select the following preliminary
simulation architecture:

Grid Stage:

Three-phase two-level active front end.

DC-DC Stage:

Isolated Dual Active Bridge converter.

## Justification

The selected baseline allows
incremental development of:

- Grid current control
- DC-link voltage control
- Bidirectional power transfer
- Transformer-based isolation
- Battery current control
- Simulation automation

## Alternatives

Grid Stage:

- Three-level T-type AFE
- Three-level NPC AFE

DC-DC Stage:

- Other isolated bidirectional
  converter topologies

## Consequences

Advantages:

- Modular simulation architecture
- Clear subsystem interfaces
- Incremental validation approach

Limitations:

- Hardware performance not established
- Losses not yet calculated
- Switching frequency not selected
- Transformer design incomplete
- Filter design incomplete

## Review Trigger

Reevaluate the architecture after
PFC and DAB performance studies.

## Decision Status

Proposed simulation baseline.

Not a final hardware design approval.