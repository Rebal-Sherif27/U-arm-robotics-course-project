# Project overview

## University project and objective

**T2** was developed for **Robotics Engineering (MDPS 423)** at Cairo University, Faculty of Engineering, during **Fall 2026**. The Phase 2 brief was open-ended: choose and justify an application, define robot configuration and workspace, develop a kinematic model, assemble and wire the mechanism, implement control, and demonstrate the intended task. Camera systems, computer vision and image processing were not required in Phase 2.

The selected task was to assemble and integrate a frame-mounted arm with a four-bar elbow linkage onto a motorised linear rail. The starting arm geometry was sourced from an existing GrabCAD model; the project work was assembly, fit/adjustment and system integration, not original mechanical design of the arm.

## Degrees of freedom

There are four positioning coordinates: rail translation (prismatic), base rotation, shoulder rotation and elbow-servo rotation. The elbow servo drives a four-bar linkage, so its command angle is not the effective forearm angle. The gripper is a separate auxiliary actuator and is not a fifth positioning DOF. The reported kinematic endpoint is the wrist, not the gripper fingertip TCP.

## Assembly and integration work

The project covered physical assembly and fit adjustments, rail/carriage integration, 3D-printed components, electrical integration, ESP32 control, DH modelling, four-bar-aware forward/inverse kinematics, workspace reasoning and trajectory development. A laptop-side CAD simulator/control dashboard was developed with a Python bridge and browser-based 3D visualisation; its V23 source is included in [simulator/v23](../simulator/v23/README.md).

Phase 3 (1 December 2026) documented Jacobian, singularity, torque-estimation and trajectory analysis. Subsequent intermediate bench testing added subsystem evidence: PCA9685 communication, limited servo operation, bidirectional rail jogging, encoder decoding, and short-range encoder-based positioning. These tests did not establish repeatable full-stroke scanning; see the [intermediate test log](INTERMEDIATE_TEST_LOG.md).

## Laptop-side simulator

The V23 simulator renders the CAD assembly in a browser, animates commanded joint setpoints, displays rail status and exposes FK/IK and pose-preview controls. Its demo mode uses synthetic rail motion and does not connect to the robot. It is a CAD visualisation/control interface, not a physics engine, collision checker or validated digital twin. See [Firmware and simulator](FIRMWARE_AND_SIMULATOR.md).

## Digital models and peer contributions

The earlier URDF / robot-description work was contributed by **Basant Yasser Mohamed and her Team 15 colleagues**. The **final URDF included in the final project submission was completed by Rebal Sherif**. These are distinct stages and should not be conflated.

The project also consulted a peer-shared exploded/assembly model and an interactive Claude artifact. Their individual creators were not identified in the available record; they are acknowledged as peer references, not as Rebal's individual work. See [Acknowledgements](ACKNOWLEDGEMENTS.md) and [References](REFERENCES.md).

## Submission boundary

The author identifies `yarab.ino` as the final working controller baseline, operating one day before submission. The final rail sweep did not reliably use the full extension, and the camera-based feature was not completed. The final archive does not claim a validated autonomous camera pipeline, repeatable full-stroke scan or safety-certified operation. See [Validation and limitations](VALIDATION_AND_LIMITATIONS.md).
