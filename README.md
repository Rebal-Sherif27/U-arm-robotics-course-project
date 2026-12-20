# T2 — Rail-Mounted Robotic Arm

**Robotics Engineering MDPS 423 · Cairo University · Fall 2026**

T2 is a four-DOF positioning robot: a three-joint arm mounted on a motorised linear rail. The arm uses a four-bar elbow linkage; the gripper is a separate end effector. Its mechanical concept adapts a roughly 2× scaled meArm-UPV design.

> **Submission record:** the author identifies `yarab.ino` as the working final controller baseline, operating one day before submission. The later V14–V23 work mainly adjusted the simulator, browser preview and Python bridge around that baseline—not a sequence of physical firmware rewrites. The camera feature was not completed. The final rail sweep did not reliably use the full extension.

## Physical prototype

| Full rail assembly | Arm and four-bar linkage |
|---|---|
| ![Full rail assembly](media/physical-prototype/01_full_rail_assembly.jpg) | ![Arm and four-bar linkage](media/physical-prototype/02_arm_and_four_bar_detail.jpg) |

![Rail axis perspective](media/physical-prototype/03_rail_axis_perspective.jpg)

## Start here

| Guide | Purpose |
|---|---|
| [Project overview](docs/PROJECT_OVERVIEW.md) | Course brief, mechanism and development stages |
| [Build and electronics](docs/BUILD_AND_ELECTRONICS_GUIDE.md) | Parts, pinout revisions, power and soldering lessons |
| [Firmware and simulator](docs/FIRMWARE_AND_SIMULATOR.md) | Final firmware baseline and simulator history |
| [Development history](docs/DEVELOPMENT_HISTORY.md) | Short account of the build and late-stage iterations |
| [Validation and limitations](docs/VALIDATION_AND_LIMITATIONS.md) | What worked, what did not, and what is not claimed |
| [Phase 2 report summary](docs/PHASE_2_REPORT_SUMMARY.md) | Condensed report-era geometry, controller and scope |
| [Acknowledgements](docs/ACKNOWLEDGEMENTS.md) · [References](docs/REFERENCES.md) | Contributors and external resources |

## Firmware

[`firmware/Yarab_firmware_source.zip`](firmware/Yarab_firmware_source.zip) contains the sanitised final firmware source supplied by the author. The Wi-Fi password is replaced with a placeholder; set a private value locally before compiling.

## Final status

The author reports that `yarab.ino` was working immediately before submission. The final sweep did not reliably reach maximum rail extension. A later attempt moved the rail from the connector end toward the far end, but a repeatable full-stroke scanning cycle was not established. The camera/vision feature was not made operational and must not be treated as a working capability.

This is an engineering archive, not a safety-certified or fully reproducible release. Servo angles are commanded setpoints, rail calibration requires physical measurement, and no validated collision checker or camera pipeline is included.

**Author:** Rebal Sherif · Cairo University, Faculty of Engineering
