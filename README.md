# T2 — University Robotics Engineering Project: Rail-Mounted Robotic Arm

**Robotics Engineering (MDPS 423) · Cairo University, Faculty of Engineering · Fall 2026**

T2 is a four-DOF positioning manipulator: an assembled three-joint arm mounted on a motorised linear rail. The elbow servo drives a four-bar linkage; the gripper is a separate auxiliary actuator and is not a fifth positioning DOF.

**Individual authorship:** This course project was assigned to four-person teams, but Rebal Sherif executed the T2 implementation alone as a one-person effort. He carried out the CAD development, mechanical assembly and fitment, fabrication/adjustments, electrical integration, embedded control, kinematic modelling and simulator development independently. The course TA supplied the initial cut files used as fabrication inputs; these were a course-provided starting point, not a co-developed project. The resulting CAD/assembly is Rebal's own development around those inputs. It has similarities to a publicly available GrabCAD design, but it is not the same model and was not copied or used unchanged.

## Physical prototype

| Full rail assembly | Arm and four-bar linkage |
|---|---|
| ![Full rail assembly](media/physical-prototype/01_full_rail_assembly.jpg) | ![Arm and four-bar linkage](media/physical-prototype/02_arm_and_four_bar_detail.jpg) |

![Rail-axis perspective](media/physical-prototype/03_rail_axis_perspective.jpg)

## CAD reference, cut files and assembly evidence

The course TA supplied the initial cut files. Rebal independently developed the CAD assembly and the remaining mechanical layout/integration around those inputs. A similar-looking public GrabCAD model exists, but the T2 assembly is not identical to it; do not describe the T2 CAD as a direct GrabCAD download or unchanged reproduction.

### Supplied static CAD assembly reference

This is the supplied static CAD assembly used as a geometry reference. It has no motion mates/constraints, so it is not the V23 simulator and should not be presented as a validated articulated simulation.

![Supplied static CAD assembly reference](media/design-references/02_supplied_static_cad_assembly.webp)

The [photo gallery](docs/PHOTO_GALLERY.md) contains the physical prototype, early assembly, electronics and wiring images. The static CAD reference above is shown here once rather than repeated in the gallery.

![Early physical assembly](media/development/01_early_physical_assembly.webp)

## Rail travel and geometry

The **850 mm value is the permitted robot/carriage movement along the rail**, not the total physical length of the rail assembly. To describe the full rail length including the robot base footprint, add the base diameter to the 850 mm permitted movement; the base diameter is not specified in this repository. Keep usable travel, base footprint and overall rail length as separate dimensions.

## Kinematics, simulation and calibration

The software and analysis work covered DH-based modelling, four-bar-aware forward/inverse kinematics, Jacobian and workspace/singularity analysis, trajectory development and rail positioning. The simulator required multiple geometry and coordinate-frame adjustments to correspond to the physical arm; the 90-degree base-orientation correction was one part of that calibration, not the whole effort.

The final project archive includes a **laptop-hosted simulator and ESP32 dashboard bridge**: a Python local server, WebGL CAD renderer, FK/IK pose workflow, target-pose preview, and approve/cancel controls.

![V23 laptop simulator and CAD viewport](https://raw.githubusercontent.com/Rebal-Sherif27/U-arm-robotics-course-project/473a6f3df3c2a3b2e97ff33c13f18effa59dfe92e4290fabf09f92d2df186176/media/simulator/01_v23_dashboard_overview.png)

*One representative simulator/dashboard capture from offline demo mode. The demo rail status is synthetic and is not physical test evidence. This image is shown once; the separate near-duplicate dashboard capture and synthetic rail-motion walkthrough were removed.*

The simulator also contains a **workspace-sweep preview** intended to traverse the modelled workspace/limits as a precursor to camera-assisted scanning. This is a simulation-side feature; a repeatable physical scan across the full permitted rail movement was not established. The preferred visual evidence remains a direct capture of the yellow FK/IK target-pose ghost before approval; it should replace the representative image above when captured from the actual V23 front end, not be added as a duplicate.

## Gripper iteration and intended vision task

The intended application was a camera-assisted workspace scan leading toward object detection and pick-and-place. The gripper was prototyped and printed twice, in TPU and PLA, but the servo/gear tooth geometry was not correctly matched. Repeated testing progressively stripped the printed gear teeth and left the mechanism unable to open and close reliably (it remained jammed closed). A reliable gripper was therefore **not achieved**.

An ESP32 camera module was prepared, but its image stream and object-detection pipeline were not brought online before submission. The archive does not claim working camera vision, autonomous object detection, physical workspace scanning or a completed pick-and-place task. These remain unfinished next-stage objectives, not demonstrated capabilities.

For the compact dashboard layout, the FK and IK controls should sit **directly below the 3D simulation viewport**, keeping the viewport as the primary visual area. The [simulator guide](docs/LAPTOP_SIMULATOR_GUIDE.md) distinguishes the V23 simulator reference from the separately archived final firmware.

## Competition showcase

T2 was presented at the Intelligent Industrial Robotics Competition at Cairo University as part of EXPO 2027. [IEEE RAS Egypt Chapter's event recap](https://lnkd.in/p/dJbz-uRa) features the competition and participating teams.

## Project documentation

| Guide | Purpose |
|---|---|
| [Project overview](docs/PROJECT_OVERVIEW.md) | Individual authorship, course scope, mechanism, CAD basis and simulation alignment |
| [Build and electronics](docs/BUILD_AND_ELECTRONICS_GUIDE.md) | Assembly, supplied cut-file inputs, gripper iteration, wiring and safety |
| [Laptop simulator guide](docs/LAPTOP_SIMULATOR_GUIDE.md) | V23 Python bridge, WebGL CAD preview, FK/IK pose approval and safety limits |
| [Firmware and simulator history](docs/FIRMWARE_AND_SIMULATOR.md) | Final firmware baseline and simulator revisions |
| [Intermediate test log](docs/INTERMEDIATE_TEST_LOG.md) | Bench tests between Phase 3 and final submission |
| [Development history](docs/DEVELOPMENT_HISTORY.md) | Mechanical, electrical, calibration and software development |
| [Validation and limitations](docs/VALIDATION_AND_LIMITATIONS.md) | What worked, what did not, and what is not claimed |
| [Phase 2 report summary](docs/PHASE_2_REPORT_SUMMARY.md) | Report revisions and earlier technical configuration |
| [Phase 3 report summary](docs/PHASE_3_REPORT_SUMMARY.md) | Kinematics, Jacobian and trajectory analysis |
| [Photo gallery](docs/PHOTO_GALLERY.md) | Physical prototype, design references, development and electronics photos |
| [Acknowledgements](docs/ACKNOWLEDGEMENTS.md) · [References](docs/REFERENCES.md) | Limited guidance, course-provided inputs and external resources |

## Phase reports

- [Phase 2 Technical Progress Report summary](docs/PHASE_2_REPORT_SUMMARY.md) — the earlier report file is dated 30 October 2026; the revised T2 report is dated 10 November 2026.
- [Phase 3 technical report summary](docs/PHASE_3_REPORT_SUMMARY.md) — 1 December 2026.

The Phase 2 summary follows the later, revised 10 November report while identifying the 30 October document as an earlier snapshot.

## Firmware and final submission status

[`firmware/Yarab_firmware_source.zip`](firmware/Yarab_firmware_source.zip) contains the sanitised final firmware source supplied by the author. The Wi-Fi password is replaced with a placeholder; set a private value locally before compiling.

The author reports that `yarab.ino` was working one day before submission. The final rail sweep did not reliably reach maximum extension, and a repeatable full-stroke scanning sequence was not established. The camera/vision feature was not made operational. This is an engineering archive, not a safety-certified or fully reproducible release.

**Project author:** Rebal Sherif · Cairo University, Faculty of Engineering