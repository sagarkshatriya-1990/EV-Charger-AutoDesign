# Engineering Development Standards

Document Identifier: EVAD-DOC-002
Version: 0.1
Status: Draft

## 1. Engineering Artifact Categories

REQ - Requirement
ARCH - Architecture
CALC - Calculation
SIM - Simulation
CTRL - Control Design
CAD - Mechanical CAD
THM - Thermal Analysis
MECH - Structural Analysis
VAL - Validation
DR - Design Review
ADR - Architecture Decision Record

## 2. Document Naming Convention

Recommended format:

EVAD-[TYPE]-[NUMBER]_[description].md

Examples:

EVAD-REQ-001_system_requirements.md

EVAD-CALC-001_dc_link_calculation.md

EVAD-CTRL-001_current_loop_design.md

EVAD-VAL-001_pfc_validation.md

## 3. Requirement Identification

Requirements receive unique identifiers.

Examples:

SYS-REQ-001
PFC-REQ-001
DAB-REQ-001
CTRL-REQ-001

Identifiers must remain stable even if
requirement descriptions change.

## 4. Calculation Standards

Every engineering calculation should include:

- Objective
- Input parameters
- Units
- Assumptions
- Governing equations
- Calculation method
- Results
- Verification method
- Limitations

## 5. Simulation Standards

Every simulation should document:

- Tool and version
- Source model
- Input parameters
- Boundary conditions
- Solver configuration
- Execution procedure
- Expected outputs
- Acceptance criteria
- Known limitations

## 6. Python Development Standards

- Python 3.11 or newer
- Type hints where practical
- Descriptive function names
- Automated tests
- Ruff linting
- No hardcoded personal paths
- No committed secrets
- Reproducible dependencies

## 7. Design Review Standards

Each major design review should document:

- Review objective
- Design baseline
- Requirements considered
- Engineering evidence
- Open technical risks
- Decisions
- Action items
- Closure status

## 8. Evidence Classification

Results will be identified as:

- Analytical
- Simulated
- Experimentally measured
- Externally verified

An analytical or simulated result must not be
represented as experimental validation.

## 9. Version Control

Use descriptive Git commits.

Examples:

docs: establish engineering project charter

feat: implement dab power transfer model

test: add pfc calculation verification

fix: correct dc link calculation