# Project Overview

## Purpose
T2 is a Robotics Engineering course project at Cairo University that integrates an articulated robotic arm with a motorised linear rail. The rail adds a prismatic degree of freedom, extending the working area of a compact arm. The intended application is automated pick-and-place between defined locations.

## Main subsystems
- Mechanical: 3D-printed arm, base, carriage, rail, belt drive, and tensioning mechanism.
- Actuation: base, shoulder, and elbow servos; a separate gripper servo; DC gear motor for rail travel.
- Feedback: incremental encoder on the rail axis.
- Embedded control: ESP32 handling servo commands, rail motor control, encoder acquisition, and Wi-Fi interface.
- Modelling: analytical forward/inverse kinematics with four-bar linkage geometry.
- Digital twin: CAD mechanism model and offline Cartesian trajectory planner.

## Degrees of freedom
The positioning system has four variables: rail translation, base rotation, shoulder rotation, and elbow-servo rotation. The elbow drives a four-bar linkage, so its commanded servo angle must not be confused with the equivalent forearm angle. The gripper opens and closes independently.

Four positioning variables are used to specify a three-dimensional point. This introduces kinematic redundancy: a rail-position selection rule or optimisation objective is needed when solving a Cartesian target.

## Intended workflow
1. Establish a valid rail reference and confirm encoder state.
2. Read the current joint setpoints.
3. Define a Cartesian target.
4. Select a feasible rail position and solve inverse kinematics.
5. Check joint limits, linkage closure, rail limits, and trajectory continuity.
6. Preview and approve the motion.
7. Execute under supervision and record the result.

This is the target workflow, not a claim that the complete sequence has already been physically validated.

## Software and analysis deliverables

The Phase 3 report records a four-bar-aware closed-form FK/IK model, a 3×4 translational Jacobian, singularity analysis, a 28,000-sample software workspace survey, a simplified static gravity-torque estimate, and quintic MoveJ/MoveL trajectory analysis. These are analytical or simulation results, not physical tracking tests. The reference-pose Jacobian finite-difference comparison was 3.4 × 10⁻⁷; the FK→IK round-trip maximum joint error was 8.5 × 10⁻¹⁴ in the report's software test.

## Evidence standard
Use explicit labels: implemented, bench-tested, simulation-verified, hardware-validated, or planned. A CAD preview or numerical kinematics test is not evidence of physical positioning accuracy.

## Historical source
The Phase 2 progress report dated 30 October 2026 describes an earlier stage of the course project; the Phase 3 report dated 1 December 2026 documents the subsequent analytical and software work. Its values are historical and must be reconciled with the current firmware, CAD calibration, and physical measurements before being treated as the live baseline.
