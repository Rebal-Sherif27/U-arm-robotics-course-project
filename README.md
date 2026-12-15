# T2 — Robotic Arm on a Linear Rail

A mechatronics graduation project integrating a 3-DOF articulated robotic arm with a motorised linear rail, ESP32-based control, four-bar-aware forward/inverse kinematics, and a CAD-based digital twin.

The system is being developed as an affordable pick-and-place platform. The rail adds a translational degree of freedom to extend the arm's working envelope beyond a fixed-base configuration.

> Project status: Active development. Features are documented according to their evidence level; planned or simulated functions are not presented as physically validated.

## System at a glance

- Manipulator: 3 rotational axes — base, shoulder, and elbow.
- Elbow mechanism: Four-bar linkage; the elbow servo angle is not the same as the forearm's geometric angle.
- Linear axis: Motorised carriage driven along a rail, with incremental encoder feedback.
- Controller: ESP32 development board.
- Interface: ESP32 Wi-Fi control dashboard and laptop-side tools.
- Modelling: Analytical FK/IK, CAD mechanism model, and offline Cartesian trajectory planning.
- Intended demonstration: Pick an object from a defined location, transport it, and place it at a target.

## Repository guide

| Area | Purpose |
|---|---|
| docs/PROJECT_OVERVIEW.md | Project motivation, objectives, and system breakdown |
| docs/TECHNICAL_BASELINE.md | Hardware, coordinate conventions, kinematics, and known discrepancies |
| docs/DEVELOPMENT_ROADMAP.md | Evidence-based progress status and validation plan |

Source code, CAD assets, test data, wiring diagrams, and demonstration media will be added in their respective folders as canonical versions are consolidated.

## Engineering principles

1. Keep the physical robot, firmware, analytical model, and CAD model distinguishable; a simulation result is not a hardware test.
2. Treat servo values as commanded setpoints unless independent joint feedback is installed.
3. Treat rail position as encoder-derived feedback only when the controller reports a valid reference/homed state.
4. Do not claim repeatability, accuracy, collision safety, or complete pick-and-place operation without recorded tests.
5. Record calibration changes, test conditions, and known limitations alongside the implementation.

## Getting started

Exact run instructions will be added when the canonical laptop application and firmware source are committed. Do not assume every historical prototype uses the same ports, limits, or coordinate conventions.

## Documentation and evidence

See the docs directory for the current technical baseline and development plan. The Phase 2 progress report is a historical snapshot dated 30 October 2026; values in it must be reconciled with the latest firmware, CAD calibration, and physical measurements before being treated as current.

## Project owner

Rebal Sherif — Mechatronics Engineering, Cairo University.
