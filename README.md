# T2 — University Robotics Engineering Project: Rail-Mounted Robotic Arm

**Robotics Engineering (MDPS 423) · Cairo University, Faculty of Engineering · Fall 2026**

T2 is a four-coordinate positioning system: a three-joint arm mounted on a motorised linear rail, with a four-bar elbow linkage. The gripper is a separate auxiliary actuator, not a fifth positioning DOF. The arm geometry came from an existing GrabCAD model; the project focused on assembly and rail integration rather than original mechanical design.

## Physical prototype

| Full rail assembly | Arm and four-bar linkage |
|---|---|
| ![Full rail assembly](media/physical-prototype/01_full_rail_assembly.jpg) | ![Arm and four-bar linkage](media/physical-prototype/02_arm_and_four_bar_detail.jpg) |

![Rail-axis perspective](media/physical-prototype/03_rail_axis_perspective.jpg)

## Assembly and build evidence

The [photo gallery](docs/PHOTO_GALLERY.md) distinguishes the initial concept and supplied CAD references from the actual assembly, prototype, wiring and electronics evidence.

![Early physical assembly](media/development/01_early_physical_assembly.webp)

## Laptop-side simulator

The V23 laptop-side CAD simulator and ESP32 dashboard bridge are included in [`simulator/v23`](simulator/v23/README.md). Run `python simulator/v23/t2_sim.py --demo` to preview the interface without connecting to the robot. The image below is a CAD visualisation export from the V23 mesh and transforms, not evidence of physical motion.

![T2 V23 laptop-side CAD visualisation](media/simulator/t2_v23_cad_visualisation.jpg)

## Competition showcase

T2 was presented at the Intelligent Industrial Robotics Competition at Cairo University as part of EXPO 2027. [IEEE RAS Egypt Chapter's event recap](https://lnkd.in/p/dJbz-uRa) features the competition and participating teams.

## Project documentation

| Guide | Purpose |
|---|---|
| [Project overview](docs/PROJECT_OVERVIEW.md) | Course scope, mechanism, assembly and authorship |
| [Build and electronics](docs/BUILD_AND_ELECTRONICS_GUIDE.md) | Assembly, wiring, failed parts, materials and safety |
| [Intermediate test log](docs/INTERMEDIATE_TEST_LOG.md) | Bench tests between Phase 3 and final submission |
| [Firmware and simulator](docs/FIRMWARE_AND_SIMULATOR.md) | Final firmware baseline and laptop-side simulator source |
| [Development history](docs/DEVELOPMENT_HISTORY.md) | Assembly, electrical integration and software development |
| [Validation and limitations](docs/VALIDATION_AND_LIMITATIONS.md) | What worked, what did not, and what is not claimed |
| [Phase 2 report summary](docs/PHASE_2_REPORT_SUMMARY.md) | Report revisions and earlier technical configuration |
| [Phase 3 report summary](docs/PHASE_3_REPORT_SUMMARY.md) | Kinematics, Jacobian and trajectory analysis |
| [Photo gallery](docs/PHOTO_GALLERY.md) | Prototype, assembly, electronics and simulator visuals |
| [Acknowledgements](docs/ACKNOWLEDGEMENTS.md) · [References](docs/REFERENCES.md) | People, peer contributions and external resources |

## Phase reports

- [Phase 2 Technical Progress Report summary](docs/PHASE_2_REPORT_SUMMARY.md) — the earlier report file is dated 30 October 2026; the revised T2 report is dated 10 November 2026.
- [Phase 3 technical report summary](docs/PHASE_3_REPORT_SUMMARY.md) — 1 December 2026.

The Phase 2 summary follows the later, revised 10 November report while identifying the 30 October document as an earlier snapshot.

## Firmware and final submission status

[`firmware/Yarab_firmware_source.zip`](firmware/Yarab_firmware_source.zip) contains the sanitised final firmware source supplied by the author. The Wi-Fi password is replaced with a placeholder; set a private value locally before compiling.

The author reports that `yarab.ino` was working one day before submission. The final rail sweep did not reliably reach maximum extension, and a repeatable full-stroke scanning sequence was not established. The camera/vision feature was not made operational. This is an engineering archive, not a safety-certified or fully reproducible release.

**Project author:** Rebal Sherif · Cairo University, Faculty of Engineering
