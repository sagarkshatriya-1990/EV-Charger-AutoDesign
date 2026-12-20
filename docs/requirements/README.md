# EV Charger Requirements Engineering

This directory contains the system requirements
and design constraints for the 11 kW
bidirectional EV charger platform.

## Documents

### System Requirements

system_requirements.md

Defines the preliminary system functionality.

### Electrical Specifications

electrical_specifications.md

Defines proposed electrical operating parameters.

### Operating Modes

operating_modes.md

Defines charging, discharging, startup,
shutdown, and fault-related behaviors.

### Requirements Database

requirements.csv

Machine-readable requirements maintained in CSV.

### Traceability Matrix

traceability_matrix.md

Maps requirements to planned verification activities.

### Standards Review

standards_review.md

Records potential standards and open compliance questions.

## Automated Validation

Run from the repository root:

```bash
python automation/validate_requirements.py