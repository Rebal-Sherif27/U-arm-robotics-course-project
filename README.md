# T2 — University Robotics Engineering Project: Rail-Mounted Robotic Arm

**Robotics Engineering (MDPS 423) · Cairo University, Faculty of Engineering · Fall 2026**

T2 is a four-degree-of-freedom positioning manipulator: a three-joint arm mounted on a motorised linear rail. The elbow servo drives a four-bar linkage; the gripper is an auxiliary actuator, not a fifth positioning DOF. The mechanical assembly follows a sourced GrabCAD/meArm-UPV-style reference at approximately 2× scale. The project work documented here focuses on assembly, fitment, component adaptation, electrical integration, embedded control, kinematics and software—not original ground-up mechanical design.

## Physical prototype

| Complete rail-mounted prototype | Arm and four-bar elbow detail |
|---|---|
| ![Complete rail-mounted prototype](media/physical-prototype/01_full_rail_assembly.jpg) | ![Arm and four-bar elbow detail](media/physical-prototype/02_arm_and_four_bar_detail.jpg) |

The [photo gallery](docs/PHOTO_GALLERY.md) contains distinct views of the rail, early assembly, control enclosure, wiring and simulator. Each image is labelled by what it documents.

## What was engineered

- **Mechanical integration:** assembly of the referenced arm and linear rail, fitment and adjustment of mechanical interfaces, pulley/belt alignment, spacers, fasteners, joint clearances and printed replacement/custom parts.
- **Kinematic modelling:** DH-based coordinate modelling, forward and inverse kinematics, and explicit treatment of the elbow's four-bar coupling rather than assuming the servo angle equals the forearm angle.
- **Analysis and motion planning:** workspace reasoning, Jacobian and singularity analysis, and trajectory development.
- **Embedded control and integration:** ESP32-based command interface, servo actuation through PCA9685, DC rail drive through an H-bridge, encoder counting, home-switch handling, Wi-Fi communication and a laptop-side bridge.
- **Operator interface and visualization:** a Python localhost server, WebGL CAD viewer, live status display, target-pose preview, pre-command approve/cancel step, animated candidate-pose overlay (the movement “ghost”/shadow), and rail-position display from encoder status after homing.

## Laptop simulator and pre-confirmation preview

The V23 laptop package is archived in [simulation/laptop-v23](simulation/laptop-v23/). It is not just a static CAD image: the browser visualizes the mechanism, previews a proposed pose before the command is sent, and gives the operator a chance to approve or cancel. The candidate movement is shown as a visual overlay/ghost so the operator can compare the proposed configuration with the current one before committing the command.

**The preview is an operator aid, not a collision checker or a safety proof.** Servo animation follows commanded setpoints at an assumed rate; actual servo angles are not independently measured. The rail position is based on encoder status after homing and still depends on physical calibration. The `?direct` route bypasses the normal confirmation step and is not recommended.

The guide explains the interaction sequence, bridge modes, version boundaries and limitations: [Laptop simulator guide](docs/LAPTOP_SIMULATOR_GUIDE.md).

### Simulator evidence

The screenshots below are intended to show distinct states: the full interface, the candidate pose before approval, and the decision controls. The walkthrough demonstrates the flow in sequence.

![V23 simulator dashboard overview](media/simulator/01_v23_dashboard_overview.png)

![V23 pose preview before approval](media/simulator/02_v23_pending_pose_preview.png)

![V23 approve or cancel decision state](media/simulator/03_v23_confirmation_controls.png)

[Watch the V23 simulator walkthrough](media/simulator/t2_v23_simulator_walkthrough.webm) · [Capture instructions](docs/SIMULATOR_DEMO_MEDIA.md)

**Evidence note:** automated capture runs the Python bridge in offline `--demo` mode. Any simulated rail movement is synthetic and does not command the ESP32 or prove physical motion. The preview screens demonstrate the software interaction, not mechanical collision clearance or accurate physical tracking.

## CAD reference and physical build

The mechanical CAD reference was sourced from GrabCAD; it was not an original ground-up design. The project gallery separates reference material from the as-built prototype and development evidence. See [Development history](docs/DEVELOPMENT_HISTORY.md) and [Build and electronics](docs/BUILD_AND_ELECTRONICS_GUIDE.md).

## Competition showcase

T2 was presented at the Intelligent Industrial Robotics Competition at Cairo University as part of EXPO 2027. [IEEE RAS Egypt Chapter's event recap](https://lnkd.in/p/dJbz-uRa) features the competition and participating teams.

## Project documentation

| Guide | Purpose |
|---|---|
| [Project overview](docs/PROJECT_OVERVIEW.md) | Project scope, mechanism, engineering work and contribution boundaries |
| [Build and electronics](docs/BUILD_AND_ELECTRONICS_GUIDE.md) | Assembly, wiring, failures, materials and workshop safety |
| [Laptop simulator guide](docs/LAPTOP_SIMULATOR_GUIDE.md) | V23 Python bridge, WebGL CAD preview, approve/cancel workflow and safety limits |
| [Simulator visual evidence](docs/SIMULATOR_DEMO_MEDIA.md) | Capture steps and interpretation of screenshots/video |
| [Firmware and simulator history](docs/FIRMWARE_AND_SIMULATOR.md) | Final firmware baseline and simulator revisions |
| [Intermediate test log](docs/INTERMEDIATE_TEST_LOG.md) | Bench tests between Phase 3 and final submission |
| [Development history](docs/DEVELOPMENT_HISTORY.md) | Mechanical, electrical and software development |
| [Validation and limitations](docs/VALIDATION_AND_LIMITATIONS.md) | What worked, what did not and what is not claimed |
| [Phase 2 report summary](docs/PHASE_2_REPORT_SUMMARY.md) | Report revisions and earlier technical configuration |
| [Phase 3 report summary](docs/PHASE_3_REPORT_SUMMARY.md) | Kinematics, Jacobian and trajectory analysis |
| [Photo gallery](docs/PHOTO_GALLERY.md) | Curated physical, development, electronics and simulator evidence |
| [Acknowledgements](docs/ACKNOWLEDGEMENTS.md) · [References](docs/REFERENCES.md) | People, peer contributions and external resources |

## Phase reports

- [Phase 2 Technical Progress Report summary](docs/PHASE_2_REPORT_SUMMARY.md) — the revised report is dated 10 November 2026; the 30 October document is an earlier snapshot.
- [Phase 3 technical report summary](docs/PHASE_3_REPORT_SUMMARY.md) — 1 December 2026.

## Firmware and final-submission boundary

[`firmware/Yarab_firmware_source.zip`](firmware/Yarab_firmware_source.zip) contains the sanitised final firmware source supplied by the author. The Wi-Fi password is replaced with a placeholder; set a private value locally before compiling.

The author reports that `yarab.ino` was working one day before submission. The final rail sweep did not reliably reach maximum extension, and a repeatable full-stroke scanning sequence was not established. The camera/vision feature was not made operational. This is an engineering archive, not a safety-certified or fully reproducible release.

**Project author:** Rebal Sherif · Cairo University, Faculty of Engineering
