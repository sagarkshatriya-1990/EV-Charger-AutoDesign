# Python Control Engineering

This directory contains the control-design
automation for the EV Charger AutoDesign project.

## Milestone 6

DAB battery-current control.

## Implemented

- Small-signal plant approximation
- PI controller design
- Continuous-time stability analysis
- Bode plot generation
- Digital current-controller simulation
- Results export
- Automated tests

## Python Scripts

dab_current_control.py

generate_bode.py

## Configuration

../../config/control_parameters.json

## Execution

From the repository root:

```bash
python control/python_control/dab_current_control.py
python control/python_control/generate_bode.py
```