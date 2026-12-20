# Project overview

## University project and objective

**T2** was developed for **Robotics Engineering (MDPS 423)** at Cairo University, Faculty of Engineering, during **Fall 2026**. The Phase 2 brief required an application concept, configuration/workspace definition, kinematic modelling, end-effector design, physical assembly and wiring, manual control, and a demonstration of the intended task. Camera systems, computer vision and image processing were not required in Phase 2.

The selected concept was a rail-mounted pick-and-place arm. The arm adapts a meArm-UPV-style mechanism at approximately 2× scale and adds a motor-driven linear carriage to extend the workspace. The mechanical geometry was based on a sourced CAD reference; it should not be described as a ground-up original mechanical design.

## Degrees of freedom and mechanism

The positioning system has four coordinates: rail translation (prismatic), base rotation, shoulder rotation and elbow-servo rotation. The elbow servo drives a four-bar linkage, so the actuator command angle is not the effective forearm angle. The gripper is an auxiliary actuator rather than a fifth positioning DOF. The archived kinematic endpoint is the wrist, not the gripper fingertip TCP.

## Engineering work

The project work included:

- Assembly and fitment of the referenced arm and motorised rail, adjustment of mechanical interfaces, pulley/belt alignment, spacers and fasteners, joint-clearance checks, and 3D-printed components where required.
- Electrical integration across the ESP32 controller, PCA9685 servo PWM board, DC rail motor driver, encoder and home switch.
- Embedded command handling, servo actuation, rail jogging/positioning, encoder decoding, homing logic and Wi-Fi communication.
- DH-based modelling, forward/inverse kinematics with the four-bar relationship accounted for, workspace reasoning, Jacobian/singularity analysis and trajectory development.
- A laptop-hosted Python bridge and WebGL CAD visualization, including live dashboard integration, target-pose preview, a pre-command approval/cancel gate and an animated candidate-pose “ghost” overlay.

## Laptop simulator interaction

The simulator has two distinct operating purposes:

1. **Preview before command:** the browser visualizes the current mechanism and a proposed target pose. The candidate movement is shown as an overlay/ghost (the “shadow” of the movement), allowing the operator to inspect the proposed configuration before it is committed.
2. **Command and status:** after approval, the bridge forwards the request to a compatible ESP32 web API. The page can show rail status from the encoder after homing and animate commanded joint setpoints.

The approve/cancel step separates visualization from command submission. The operator can cancel a proposed movement rather than sending it to the robot. This is a human-in-the-loop command workflow, not an autonomous safety system.

The simulator is an operator interface, not a validated digital twin. It has no validated collision checker; the arm overlay does not prove clearance. Servo animation is based on commanded setpoints at an assumed rate, not measured joint-angle feedback. Rail position depends on homing and a calibrated encoder-to-distance conversion. The offline demonstration uses synthetic movement and is not physical test evidence. See [Laptop simulator guide](LAPTOP_SIMULATOR_GUIDE.md).

## Analysis and test evidence

Phase 3 (1 December 2026) documented Jacobian, singularity, torque-estimation and trajectory analysis. Subsequent intermediate bench testing recorded PCA9685 communication, limited servo operation, bidirectional rail jogging, encoder decoding and short-range encoder-based positioning. Those tests did not establish repeatable full-stroke scanning; see [Intermediate test log](INTERMEDIATE_TEST_LOG.md).

## Digital models and peer contributions

The earlier URDF / robot-description work was contributed by **Basant Yasser Mohamed and her Team 15 colleagues**. The **final URDF included in the final project submission was completed by Rebal Sherif**. These are distinct stages and should not be conflated.

The project also consulted a peer-shared exploded/assembly model and an interactive Claude artifact. Their individual creators were not identified in the available record; they are acknowledged as peer references, not as Rebal's individual work. See [Acknowledgements](ACKNOWLEDGEMENTS.md) and [References](REFERENCES.md).

## Submission boundary

The author identifies `yarab.ino` as the final working controller baseline, operating one day before submission. The final rail sweep did not reliably use the full extension, and the camera-based feature was not completed. The final archive does not claim a validated autonomous camera pipeline, repeatable full-stroke scan or safety-certified operation. See [Validation and limitations](VALIDATION_AND_LIMITATIONS.md).
