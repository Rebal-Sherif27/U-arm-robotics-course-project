# T2 — Rail-Mounted Robotic Arm

A Robotics Engineering course project at Cairo University combining a three-joint articulated robotic arm with a motorised linear rail. The rail adds a prismatic positioning axis, extending the working envelope of the manipulator beyond a fixed-base configuration.

The project combined mechanical design and fabrication, a four-bar elbow mechanism, ESP32-based control, rail encoder and home-switch integration, analytical forward/inverse kinematics, Jacobian and singularity analysis, offline trajectory planning, and a CAD-based digital twin.

> **Project status: Completed and submitted.** This repository preserves the engineering baseline, development history, documented capabilities, observed limitations, and lessons learned. Simulation results and software implementations are distinguished from physical hardware validation.

## Kinematic concept

![Conceptual T2 rail-mounted robotic arm schematic](media/robot_kinematic_schematic.svg)

*Conceptual kinematic illustration, not to scale and not an as-built CAD drawing. It explains the rail axis, arm joints, four-bar elbow coupling, and gripper boundary.*

## Physical prototype

These photographs document the assembled T2 prototype and its visible mechanical hardware. They establish the physical build, not positioning accuracy, repeatability, or successful autonomous pick-and-place performance.

| Full rail assembly | Arm and four-bar linkage detail |
|---|---|
| ![Full rail assembly](media/physical-prototype/01_full_rail_assembly.jpg) | ![Arm and four-bar linkage](media/physical-prototype/02_arm_and_four_bar_detail.jpg) |

**Rail-axis perspective**

![Rail-axis perspective](media/physical-prototype/03_rail_axis_perspective.jpg)

## System at a glance

- **Manipulator:** Three rotational positioning axes — base, shoulder, and elbow — with an independently actuated gripper.
- **Elbow mechanism:** Four-bar linkage; the elbow servo command angle is not identical to the forearm's geometric angle.
- **Linear axis:** Motorised carriage driven along a rail, with incremental encoder feedback.
- **Embedded control:** ESP32-based actuator control, rail motor control, encoder acquisition, and Wi-Fi communication.
- **Kinematics:** Analytical forward and inverse kinematics incorporating the four-bar linkage geometry.
- **Digital twin and planning:** CAD mechanism model and offline Cartesian trajectory-planning tools.
- **Intended application:** Pick-and-place positioning between defined locations.

## Final project outcome

The course project was completed and submitted. The work integrated mechanical design, electrical bring-up, embedded control, kinematic modelling, and Python-based control/simulation software.

The final documented limitation is inconsistent full rail extension during the scan/return sequence. The inverse-kinematics workflow was assessed as generally functional, but a valid IK solution did not always translate into the rail completing the requested physical travel. This limitation is retained in the project history rather than presented as resolved.

The repository uses evidence-based language:
- **Implemented** describes a feature present in the software or hardware design.
- **Bench-tested** describes a subsystem exercised in a controlled test.
- **Simulation-verified** describes a result checked in a model or software environment.
- **Hardware-validated** is reserved for a result supported by a physical test.
- **Planned / not completed** identifies work that was not part of the validated final implementation.

These labels are not interchangeable. In particular, commanded servo setpoints are not measured joint feedback, and mathematical reachability does not establish collision-free or mechanically safe motion.

## Repository guide

| Document | Purpose |
|---|---|
| [Project overview](docs/PROJECT_OVERVIEW.md) | Motivation, objectives, system breakdown, degrees of freedom, and intended workflow |
| [Technical baseline](docs/TECHNICAL_BASELINE.md) | Historical hardware configuration, geometry, coordinate conventions, software excerpts, and known discrepancies |
| [Development history](docs/DEVELOPMENT_HISTORY.md) | Design iterations, assembly issues, debugging, calibration, and final observed limitations |
| [Final project status and verification record](docs/DEVELOPMENT_ROADMAP.md) | Final evidence status and the tests needed to substantiate stronger claims |
| [Lessons learned](docs/LESSONS_LEARNED.md) | Engineering retrospective covering integration, safety, calibration, communication, and testing |
| [Acknowledgements](docs/ACKNOWLEDGEMENTS.md) | Academic guidance and project support |
| [System architecture](docs/SYSTEM_ARCHITECTURE.md) | Software/hardware boundaries and documented interfaces |
| [Validation matrix](docs/VALIDATION_MATRIX.md) | Capability-by-capability distinction between software results and physical evidence |
| [Software compatibility](docs/SOFTWARE_COMPATIBILITY.md) | Firmware variants, simulator assumptions, and known configuration mismatches |

## Repository scope and reproducibility

The current repository is a **documentation and physical-evidence archive**, not yet a complete, reproducible source release. It contains the project overview, historical technical baseline, development record, verification summary, and lessons learned. The submitted firmware, local Python bridge, browser simulation assets, CAD assembly, wiring files, calibration datasets, and raw test logs are not currently included in the repository.

Consequently, this repository documents the engineering work and its known limitations, but it does not currently provide enough files to rebuild, flash, or independently reproduce the complete system. Do not treat the historical excerpts and preliminary values in the technical baseline as a substitute for the exact submitted source and as-built configuration.

If those deliverables are later published, add only the canonical submitted versions and identify their version, dependencies, hardware revision, and run/flash instructions. The current photographs document the physical assembly; a demonstration video and measured validation results should be added only when the media and records are available and accurately labelled.

## Repository citation

A machine-readable citation record is provided in [`CITATION.cff`](CITATION.cff).

## Engineering principles

1. Keep the physical robot, firmware, analytical model, and CAD model distinguishable; a simulation result is not a hardware test.
2. Treat servo values as commanded setpoints unless independent joint feedback is installed.
3. Treat rail position as encoder-derived feedback only when the controller reports a valid reference or homed state.
4. Do not claim repeatability, accuracy, collision safety, or complete pick-and-place operation without recorded tests.
5. Record calibration changes, test conditions, and known limitations alongside the implementation.
6. Preserve the submitted hardware state; later experimental changes should be identified separately and must not silently replace the final baseline.

## Documentation and evidence

The technical baseline includes historical values from the Phase 2 progress report dated 30 October 2026 and supplied software excerpts. Those values are explicitly identified as historical where they have not been reconciled against the final physical build.

The development history and lessons-learned document record mechanical fit, power distribution, four-bar kinematics, coordinate calibration, coupled joint constraints, trajectory analysis, and rail-position completion. The technical baseline preserves earlier report values; the software compatibility note compares later source variants.

## Project owner

**Rebal Sherif**  
Mechatronics Engineering, Cairo University
