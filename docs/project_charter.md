# Engineering Project Charter

Project: 11 kW Bidirectional EV Charger Automated Design Platform

Project Identifier: EVAD

Document Identifier: EVAD-DOC-001

Document Version: 0.1

Status: Draft

## 1. Project Vision

Develop an open-source, multidisciplinary engineering
platform demonstrating automated preliminary design
and analysis of an 11 kW bidirectional EV charger.

The platform integrates power electronics, control
engineering, software automation, mechanical CAD,
thermal analysis, structural analysis, system modeling,
and AI-assisted engineering.

## 2. Project Objectives

OBJ-001:
Develop traceable system-level engineering requirements.

OBJ-002:
Develop and analyze a bidirectional AC-DC power stage.

OBJ-003:
Develop and analyze an isolated bidirectional
DC-DC converter.

OBJ-004:
Implement digital control design and validation.

OBJ-005:
Automate electrical circuit simulations.

OBJ-006:
Develop parametric mechanical CAD models.

OBJ-007:
Automate thermal and structural analysis workflows.

OBJ-008:
Develop system-level behavioral models.

OBJ-009:
Develop multidisciplinary design optimization.

OBJ-010:
Prototype an AI-assisted engineering interface.

OBJ-011:
Demonstrate reproducible engineering workflows.

## 3. Preliminary System Scope

The reference system has a nominal power rating
of 11 kW.

The project investigates bidirectional energy transfer.

Grid configuration, voltage ranges, efficiency targets,
power quality, isolation, cooling, and protection
requirements remain to be defined.

## 4. Engineering Disciplines

- Power Electronics
- Control Engineering
- Embedded Systems
- Mechanical Design
- Thermal Engineering
- Structural Engineering
- Systems Engineering
- Software Engineering
- AI-Assisted Engineering

## 5. Proposed Engineering Tools

Electrical Simulation:
ngspice and Python

Control Engineering:
Python Control Systems Library

Parametric CAD:
CadQuery and build123d

Meshing:
Gmsh

Mechanical Analysis:
CalculiX

Thermal and CFD Analysis:
OpenFOAM

System Modeling:
OpenModelica

Automation:
Python

AI Prototype:
Python-based tool orchestration

Version Control:
Git and GitHub

## 6. Initial Deliverables

- Requirements specifications
- System architecture documentation
- Power-stage calculations
- Electrical simulation models
- Control-system models
- Parametric CAD source files
- Mechanical simulation reports
- Thermal simulation reports
- System-level simulation models
- Optimization framework
- AI-assisted engineering prototype
- Design-review documentation
- Validation reports

## 7. Engineering Constraints

All simulations must document assumptions.

Software tools and dependencies must be identifiable.

Design decisions must maintain traceability.

Results must distinguish analytical predictions
from simulation results and measured evidence.

Third-party intellectual property must be respected.

## 8. Out of Scope

- Construction of a production-ready charger
- Physical high-voltage prototype development
- Certification testing
- Commercial product release
- Claims of certified grid compliance

## 9. Success Criteria

The project is successful when:

1. All planned engineering areas have documented artifacts.
2. Source models and automation scripts are available.
3. Supported simulations are reproducible.
4. Verification criteria are traceable.
5. Engineering limitations are documented.
6. Major design decisions are recorded.
7. Selected results are published with evidence.
8. The repository supports a technical interview walkthrough.

## 10. Safety Statement

This repository contains engineering models for
educational and portfolio purposes.

It does not represent a certified or construction-ready
high-voltage EV charging system.

## 11. Project Status

Milestone 1: Repository governance in progress.