# Phase 3 report summary

**Report date: 1 December 2026**

The Phase 3 report extended the kinematic work with Jacobian and singularity analysis, a simplified static gravity-torque estimate, and quintic joint-space and task-space trajectory analysis. Its numerical results are analytical/software checks, not physical validation.

## Model and positioning coordinates

The report describes a 4-DOF positioning system: a prismatic rail axis plus base, shoulder and elbow rotations. The elbow servo drives a four-bar linkage; the gripper is an auxiliary actuator and the reported FK/IK endpoint is the wrist, not the fingertip TCP.

## Phase 3 controller configuration (historical)

The Phase 3 report documents direct ESP32 PWM for the three servos, not the later PCA9685 final firmware:

| Function | Phase 3 report-era assignment |
|---|---|
| Base / shoulder / elbow servo signal | GPIO 5 / 2 / 4 |
| Rail motor driver | L298N, GPIO 27 / 14 |
| Encoder A / B | GPIO 32 / 33 |
| Home switch | GPIO 19 |
| Command ranges | Base 35–180°, shoulder 0–100°, elbow 0–125° |

The report notes that counts-per-millimetre calibration and usable rail travel were not confirmed sufficiently for closed-loop absolute rail positioning. It also notes that the far-end limit switch was not confirmed. These settings must not be mixed with the later `yarab.ino` source, which uses a PCA9685 and different encoder/home pins.

## Analytical and software results

- A 3 × 4 translational Jacobian derived for the rail-plus-arm coordinates, including the four-bar chain rule.
- Numerical comparison of the analytical Jacobian with a central finite-difference Jacobian at a reference pose; reported maximum element-wise difference approximately (3.4 \times 10^{-7}).
- An FK-to-IK software round-trip with a reported maximum joint error approximately (8.5 \times 10^{-14}) at the stated test pose.
- A 28,000-sample software workspace survey, with singularity discussion for the base-axis configuration and four-bar dead point.
- Quintic rest-to-rest MoveJ and MoveL trajectory analysis.
- A simplified static gravity-torque estimate for the printed PLA links.

These results validate aspects of the mathematical implementation against the software model. They do not validate physical accuracy, link strength, servo torque margin, collision avoidance or repeatable trajectory execution on the built robot.

## Final submission

The Phase 3 document is an earlier technical report snapshot. Read it alongside [firmware and simulator notes](FIRMWARE_AND_SIMULATOR.md), the [intermediate test log](INTERMEDIATE_TEST_LOG.md) and [validation record](VALIDATION_AND_LIMITATIONS.md). The author identifies `yarab.ino` as the working physical firmware baseline immediately before submission; the final rail sweep did not reliably reach full extension, and the camera feature was not completed.
