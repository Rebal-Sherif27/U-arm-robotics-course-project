# T2 — Rail-Mounted Robotic Arm

A four-degree-of-freedom robotic arm mounted on a motorised linear rail, developed as a Robotics Engineering course project at Cairo University. The arm has three revolute positioning joints (base, shoulder, and a four-bar-driven elbow) and one prismatic rail axis. The gripper is an independent end effector.

The rail extends the manipulator's working envelope and adds a positioning variable to the arm's kinematic model. The intended application is pick-and-place between defined locations.

> **Project status: completed and submitted.** This repository is the engineering documentation and physical-evidence archive. It is not yet a complete, reproducible source release.

## Physical prototype

The photographs show the assembled rail, carriage, arm, and four-bar elbow mechanism. They document the physical build; they are not measurements of positioning accuracy or repeatability.

| Full rail assembly | Arm and four-bar linkage |
|---|---|
| ![Full rail assembly](media/physical-prototype/01_full_rail_assembly.jpg) | ![Arm and four-bar linkage](media/physical-prototype/02_arm_and_four_bar_detail.jpg) |

**Rail-axis perspective**

![Rail-axis perspective](media/physical-prototype/03_rail_axis_perspective.jpg)

## Engineering work

- **Mechanical design and assembly:** articulated arm, rail carriage, belt-driven linear motion, and a four-bar elbow linkage.
- **Embedded control:** ESP32-based servo and rail-motor control, encoder acquisition, homing input, and Wi-Fi HTTP communication.
- **Kinematics:** four-bar-aware forward and inverse kinematics with the rail represented as an additional prismatic coordinate.
- **Motion analysis:** a 3×4 translational Jacobian, singularity analysis, a 28,000-sample software workspace survey, a simplified static gravity-torque estimate, and quintic MoveJ/MoveL trajectory analysis.
- **Digital twin:** CAD assembly data rendered in a browser preview, with a proposed-pose approval step in the later software snapshot.

The Phase 3 report records a Jacobian finite-difference comparison of 3.4 × 10⁻⁷ and a maximum FK-to-IK round-trip joint error of 8.5 × 10⁻¹⁴ in its software tests. These are numerical model checks, not measurements of the physical robot.

## Control architecture

The software evolved during the project. The Phase 3 report describes a Python Tkinter application and an ESP32-hosted web page. A later sim-first snapshot uses a local Python HTTP bridge, a browser dashboard, and a CAD preview:

```mermaid
flowchart LR
    OP["Operator"] --> BROWSER["Browser dashboard + CAD preview"]
    BRIDGE["Local Python bridge"] <--> BROWSER
    CAD["CAD mesh data"] --> BROWSER
    BRIDGE <--> ESP["ESP32 HTTP server"]
    ESP --> PCA["Servo controller"]
    ESP --> DRIVER["Rail motor driver"]
    ENCODER["Rail encoder"] --> ESP
    HOME["Home switch"] --> ESP
    PCA --> ARM["Physical arm"]
    DRIVER --> RAIL["Linear rail"]
    ARM --> RAIL
```

The later bridge snapshot reads the embedded dashboard HTML and control limits from a local file named `yarab.ino`, serves `sim.js` and `cad.json`, and forwards supported requests to the ESP32 at `192.168.4.1`. The bridge and browser files are not currently committed here. See [System Architecture](docs/SYSTEM_ARCHITECTURE.md) and [Software and Firmware Compatibility](docs/SOFTWARE_COMPATIBILITY.md).

## Results and known limitations

The project integrated a physical mechanism, ESP32 control, rail encoder and homing logic, four-bar kinematics, and software-based motion analysis. Later firmware source snapshots also include a rail `/goto` routine that converts a requested rail coordinate into an encoder target.

The main observed integration limitation was inconsistent completion of the intended rail extension during the scan/return sequence. A valid inverse-kinematics solution did not guarantee that the carriage reached the requested physical position. The available record does not establish a definitive instrumented root cause.

Important boundaries:

- The arm servos have no independent position feedback in the documented configuration. Their angles are commanded setpoints, not measured joint positions.
- Rail position is encoder-derived only after a valid home/reference state.
- Later firmware snapshots disagree on the encoder span and counts-per-millimetre conversion.
- The browser preview uses assumed visual calibration and animation speed, and its hard-coded joint ranges do not fully match the restrictive firmware variant.
- The reviewed preview does not implement collision checking.
- A complete, repeatable, hardware-validated autonomous pick-and-place cycle is not established by the available test record.

The validation matrix records the evidence level for each subsystem. Source-level implementation, numerical verification, bench testing, and hardware validation are kept distinct.

## Repository contents

| Path | Purpose |
|---|---|
| [Project overview](docs/PROJECT_OVERVIEW.md) | Objectives, subsystems, degrees of freedom, and analytical results |
| [Technical baseline](docs/TECHNICAL_BASELINE.md) | Historical dimensions, pin maps, firmware variants, and calibration discrepancies |
| [System architecture](docs/SYSTEM_ARCHITECTURE.md) | Phase 3 and later browser/bridge architecture |
| [Software compatibility](docs/SOFTWARE_COMPATIBILITY.md) | Bridge validation, preview mismatch, firmware requirements, and paired-file constraints |
| [Development history](docs/DEVELOPMENT_HISTORY.md) | Design, assembly, integration, debugging, and final observations |
| [Project status](docs/DEVELOPMENT_ROADMAP.md) | Final status and evidence required for stronger claims |
| [Validation matrix](docs/VALIDATION_MATRIX.md) | Capability-by-capability evidence assessment |
| [Lessons learned](docs/LESSONS_LEARNED.md) | Engineering retrospective |
| [Acknowledgements](docs/ACKNOWLEDGEMENTS.md) | Project support and guidance |
| [Physical and conceptual media](media/) | Prototype photographs and kinematic illustration |

## Reproducibility and release scope

The current GitHub repository contains documentation and selected visual evidence. It does not contain the canonical submitted firmware, the local Python bridge, browser simulation code, CAD mesh export, complete CAD assembly, wiring files, calibration datasets, or raw motion-test logs. As a result, a reader cannot currently rebuild, flash, or independently reproduce the complete system from this repository.

The project files include multiple firmware and simulator revisions. They must be archived as a matched, versioned release before the repository is described as runnable. In particular, the exact sketch flashed on the submitted ESP32 and the accepted rail calibration have not been established.

## Evidence language

- **Reported / documented:** stated in a project report or development record.
- **Implemented in source:** present in a reviewed source snapshot; deployment is not implied.
- **Numerically verified:** checked by a software calculation or model test.
- **Bench-tested:** exercised on a subsystem under controlled conditions.
- **Hardware-validated:** supported by recorded physical measurements and stated pass criteria.
- **Not established:** the available evidence does not support the claim.

These categories are deliberately separate. A source file containing a control routine does not prove that the routine was flashed or passed a physical test.

## Citation

See [`CITATION.cff`](CITATION.cff) for the machine-readable citation record.

## Project owner

**Rebal Sherif**  
Mechatronics Engineering, Cairo University
