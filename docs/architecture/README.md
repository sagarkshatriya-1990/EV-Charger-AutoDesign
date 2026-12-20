# System Architecture

This directory contains the preliminary
system architecture for the 11 kW
Bidirectional EV Charger AutoDesign project.

## Architecture Documents

### System Architecture

system_architecture.md

Defines the main subsystems and energy flow.

### PFC Topology Comparison

pfc_topology_comparison.md

Compares candidate grid-side converter topologies.

### DAB Architecture

dab_architecture.md

Defines the isolated bidirectional DC-DC
converter concept.

### Interface Control

interface_control_document.md

Defines subsystem interfaces.

### Architecture Decision

ADR-001_converter_architecture.md

Records the preliminary converter choice.

## Configuration

The machine-readable architecture is stored at:

../../config/architecture.json

## Engineering Calculations

The architecture-analysis script is located at:

../../automation/architecture_analysis.py

The generated calculation report is located at:

../calculations/architecture_calculations.md

## Status

Preliminary simulation architecture.

All hardware-specific design decisions
require further engineering verification.