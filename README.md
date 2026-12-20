# T2 — University Robotics Engineering Project: Rail-Mounted Robotic Arm

**Robotics Engineering (MDPS 423) · Cairo University, Faculty of Engineering · Fall 2026**

T2 is a four-DOF positioning manipulator: an assembled three-joint arm mounted on a motorised linear rail. The elbow servo drives a four-bar linkage; the gripper is a separate auxiliary actuator and is not a fifth positioning DOF. The mechanical assembly is based on an existing GrabCAD/meArm-UPV-style reference at approximately 2× scale; the work documented here focuses on assembly, fitment, integration and control rather than claiming original ground-up mechanical design.

## Physical prototype

| Full rail assembly | Arm and four-bar linkage |
|---|---|
| ![Full rail assembly](media/physical-prototype/01_full_rail_assembly.jpg) | ![Arm and four-bar linkage](media/physical-prototype/02_arm_and_four_bar_detail.jpg) |

![Rail-axis perspective](media/physical-prototype/03_rail_axis_perspective.jpg)

## CAD reference and assembly evidence

The mechanical CAD reference was sourced from GrabCAD rather than created as an original ground-up design. The project work focused on assembling and integrating the arm and rail, fitting and printing components, electrical integration, embedded control and software. The [photo gallery](docs/PHOTO_GALLERY.md) separates reference material from the as-built prototype and documents the assembly, wiring and enclosure.

![Early physical assembly](media/development/01_early_physical_assembly.webp)

## Laptop-side CAD simulator

The final project archive includes a **laptop-hosted simulator and ESP32 dashboard bridge**: a Python local server, a WebGL CAD renderer, an interactive pose preview with approve/cancel controls, and an offline demo mode. The [simulator guide](docs/LAPTOP_SIMULATOR_GUIDE.md) explains how to run it and distinguishes its V23 reference firmware from the separately archived final firmware.

## Simulator demonstration\n\nThe complete project archive includes the V23 laptop-side simulator source. The following evidence is captured from its **offline demo mode**; the rail animation is synthetic and is not physical robot test evidence.\n\n![V23 laptop simulator dashboard](media/simulator/01_v23_dashboard_overview.png)\n\n![V23 offline rail-motion demonstration](media/simulator/02_v23_offline_rail_motion.png)\n\n[Watch the V23 simulator walkthrough](media/simulator/t2_v23_simulator_walkthrough.webm) · [Capture instructions](docs/SIMULATOR_DEMO_MEDIA.md)\n\n## Competition showcase

T2 was presented at the Intelligent Industrial Robotics Competition at Cairo University as part of EXPO 2027. [IEEE RAS Egypt Chapter's event recap](https://lnkd.in/p/dJbz-uRa) features the competition and participating teams.

## Project documentation

| Guide | Purpose |
|---|---|
| [Project overview](docs/PROJECT_OVERVIEW.md) | Course scope, mechanism, development and authorship |
| [Build and electronics](docs/BUILD_AND_ELECTRONICS_GUIDE.md) | Assembly, wiring, failed parts, materials and safety |
| [Laptop simulator guide](docs/LAPTOP_SIMULATOR_GUIDE.md) | V23 Python bridge, WebGL CAD preview, demo mode and safety limits |
| [Firmware and simulator history](docs/FIRMWARE_AND_SIMULATOR.md) | Final firmware baseline and simulator revisions |
| [Intermediate test log](docs/INTERMEDIATE_TEST_LOG.md) | Bench tests between Phase 3 and final submission |
| [Development history](docs/DEVELOPMENT_HISTORY.md) | Mechanical, electrical and software development |
| [Validation and limitations](docs/VALIDATION_AND_LIMITATIONS.md) | What worked, what did not, and what is not claimed |
| [Phase 2 report summary](docs/PHASE_2_REPORT_SUMMARY.md) | Report revisions and earlier technical configuration |
| [Phase 3 report summary](docs/PHASE_3_REPORT_SUMMARY.md) | Kinematics, Jacobian and trajectory analysis |
| [Photo gallery](docs/PHOTO_GALLERY.md) | Curated design references, development and electronics photos |
| [Acknowledgements](docs/ACKNOWLEDGEMENTS.md) · [References](docs/REFERENCES.md) | People, peer contributions and external resources |

## Phase reports

- [Phase 2 Technical Progress Report summary](docs/PHASE_2_REPORT_SUMMARY.md) — the earlier report file is dated 30 October 2026; the revised T2 report is dated 10 November 2026.
- [Phase 3 technical report summary](docs/PHASE_3_REPORT_SUMMARY.md) — 1 December 2026.

The Phase 2 summary follows the later, revised 10 November report while identifying the 30 October document as an earlier snapshot.

## Firmware and final submission status

[`firmware/Yarab_firmware_source.zip`](firmware/Yarab_firmware_source.zip) contains the sanitised final firmware source supplied by the author. The Wi-Fi password is replaced with a placeholder; set a private value locally before compiling.

The author reports that `yarab.ino` was working one day before submission. The final rail sweep did not reliably reach maximum extension, and a repeatable full-stroke scanning sequence was not established. The camera/vision feature was not made operational. This is an engineering archive, not a safety-certified or fully reproducible release.

**Project author:** Rebal Sherif · Cairo University, Faculty of Engineering
