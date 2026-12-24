# 11 kW Bidirectional EV Charger Automated Design Platform

[![CI](https://github.com/sagarkshatriya-1990/EV-Charger-AutoDesign/actions/workflows/ci.yml/badge.svg)](https://github.com/sagarkshatriya-1990/EV-Charger-AutoDesign/actions/workflows/ci.yml)

## Overview

This repository is a multidisciplinary engineering portfolio project for the
automated preliminary design and evaluation of an 11 kW bidirectional electric
vehicle charger.

The project brings together power electronics, control engineering, circuit
simulation, parametric CAD, thermal analysis, structural analysis,
system-level modeling, design optimization, and AI-assisted engineering.

## Project Objectives

The platform is intended to demonstrate:

- Requirements-driven engineering
- Power-stage design and analytical verification
- Automated circuit simulation
- Control-loop modeling and validation
- Parametric mechanical CAD
- Automated meshing and solver execution
- Thermal and structural assessment
- System-level behavioral modeling
- Multidisciplinary design optimization
- AI-assisted engineering workflows
- Reproducible software-development practices

## Preliminary System Context

The planned system is an 11 kW bidirectional EV charger containing:

1. An AC-side protection and filtering subsystem
2. A bidirectional active front end or PFC stage
3. A high-voltage DC link
4. An isolated bidirectional DC-DC converter
5. Digital control and supervisory logic
6. Sensing, protection, and communication interfaces
7. A mechanically packaged and thermally managed power assembly

Final topologies and operating parameters will be selected through documented
requirements and architecture decisions.

## Repository Areas

| Area | Purpose |
|---|---|
| `docs/` | Requirements, architecture, calculations, reviews, and reports |
| `circuit/` | PFC and isolated converter simulation models |
| `control/` | Control modeling, analysis, and implementation studies |
| `cad/` | Parametric enclosure and component CAD |
| `mechanical/` | Structural analysis models and automation |
| `thermal/` | Thermal and airflow simulation cases |
| `modelica/` | System-level energy and behavioral models |
| `automation/` | Reproducible engineering workflow scripts |
| `ai_agent/` | AI-assisted design prototype and evaluations |
| `tests/` | Automated software and repository checks |

## Current Status

**Milestone 1, Lesson 1 completed**

The repository now includes:

- A multidisciplinary engineering folder structure
- A reproducible Python bootstrap utility
- Automated repository-structure tests
- Python linting and project configuration
- A GitHub Actions validation workflow
- An initial project roadmap and engineering disclaimer

**Next:** Establish the project charter, stakeholders, system boundary, intended
use cases, and assumptions.

## Quick Start

Create a Python virtual environment and install development dependencies:

```bash
python -m venv .venv
python -m pip install -e ".[dev]"
```

## Engineering Disclaimer

This repository is for educational and preliminary engineering demonstration
only. It does not provide construction-ready designs, certified safety
controls, or production release documentation. Any real implementation requires
qualified engineering review, applicable standards compliance, and controlled
validation at the component, subsystem, and system levels.

## Licensing and Third-Party Restrictions

The repository source is licensed under the Apache License 2.0; see
[LICENSE](LICENSE). Third-party tools and libraries remain subject to their own
licenses and terms. Imported models, datasets, CAD libraries, and simulation
components must only be used when their licenses permit the intended purpose
and must retain required notices and attribution.

## Engineering Development Process

This project follows a requirements-driven,
evidence-based engineering development approach.

Engineering work includes:

- Documented objectives
- Controlled assumptions
- Traceable requirements
- Architecture decision records
- Automated quality checks
- Design reviews
- Reproducible simulations
- Validation documentation

See:

- docs/project_charter.md
- docs/development_standards.md
- CONTRIBUTING.md
- docs/architecture/decision_template.md

## Development Progress

Milestone 1:

- [x] Lesson 1: Repository setup
- [x] Lesson 2: Engineering governance

## Requirements Engineering

Milestone 2 establishes the preliminary
requirements baseline for the platform.

Deliverables include:

- System requirements specification
- Electrical specifications
- Operating modes
- Machine-readable requirements database
- Requirements traceability matrix
- Standards applicability review
- Python requirements validator
- Automated requirements tests

Details:

docs/requirements/README.md

Requirements are preliminary and subject
to engineering review.

## Milestone 3: System Architecture

The preliminary system architecture includes:

- Three-phase bidirectional active front end
- High-voltage DC link
- Isolated Dual Active Bridge converter
- Battery interface
- Digital control architecture
- Engineering interface definitions

### Architecture Deliverables

- System architecture specification
- PFC topology comparison
- DAB architecture specification
- Interface control document
- Architecture decision record
- Machine-readable JSON configuration
- Python architecture calculations
- Automated validation tests

### Architecture Status

Preliminary simulation baseline.

Hardware topology selection and
performance validation remain open.

docs/architecture/README.md

## Milestone 4: PFC Simulation Automation

The project includes an initial automated
ngspice simulation workflow.

### Implemented

- JSON-driven simulation parameters
- Python-generated SPICE netlist
- Three-phase grid operating-point model
- Automated transient simulation
- Waveform data extraction
- Engineering report generation
- Python unit tests

### Model Status

Preliminary prescribed-current model.

The simulation does not yet include
switching-level PFC operation or
closed-loop current control.

See circuit/ngspice/README.md.

## Milestone 5: DAB Simulation Automation

The project now includes a preliminary
Dual Active Bridge design and simulation
automation framework.

Implemented capabilities:

- SPS power-transfer calculations
- Phase-shift solver
- Forward and reverse power flow
- Battery-voltage operating-range analysis
- Python-generated ngspice model
- Automated simulation execution
- Inductor current analysis
- Preliminary resistive loss calculation
- Engineering report generation

### Engineering Status

The model uses ideal bipolar bridge
voltage sources and primary-referred
transformer voltage scaling.

Detailed switching losses,
transformer magnetics, ZVS,
closed-loop control, and hardware
validation remain future activities.

## Milestone 6: Control-Loop Automation

The project now includes a preliminary
Python-based DAB current-control framework.

### Capabilities

- Small-signal plant modeling
- PI controller design
- Continuous-time stability analysis
- Bode plot generation
- Digital current-loop simulation
- Current-reference tracking
- Automated engineering reporting
- Python unit testing

### Current Status

DAB average battery-current control:
Preliminary behavioral model implemented.

Grid-side current control:
Pending.

DC-link voltage control:
Pending.

Battery voltage regulation:
Pending.

Switching-level closed-loop validation:
Pending.

See control/python_control/README.md.

## Development Progress

- [x] Milestone 1: Repository Setup
- [x] Milestone 2: Requirements Engineering
- [x] Milestone 3: System Architecture
- [x] Milestone 4: PFC Simulation Automation
- [x] Milestone 5: DAB Simulation Automation
- [x] Milestone 6: Control-Loop Automation