# Project overview

## University project and objective

**T2** was developed for **Robotics Engineering (MDPS 423)** at Cairo University, Faculty of Engineering, during **Fall 2026**. The Phase 2 brief was open-ended: choose and justify an application, define robot configuration and workspace, develop a kinematic model, design an end effector, assemble and wire the mechanism, implement manual control, and demonstrate the intended task. Camera systems, computer vision and image processing were not required in Phase 2.

The selected concept was a rail-mounted pick-and-place arm. The arm adapts a meArm-UPV-style mechanism at approximately 2× scale and adds a motor-driven linear carriage to extend the workspace.

## Degrees of freedom

There are four positioning coordinates: rail translation (prismatic), base rotation, shoulder rotation and elbow-servo rotation. The elbow servo drives a four-bar linkage, so its command angle is not the effective forearm angle. The gripper is a separate auxiliary actuator and is not a fifth positioning DOF. The reported kinematic endpoint is the wrist, not the gripper fingertip TCP.

## Engineering work and development stages

The mechanical reference was taken from GrabCAD; this was not an original ground-up mechanical design. The physical work focused on assembling and fitting the referenced arm and rail components, 3D printing/fitment where required, and integrating the mechanical assembly with its electronics and control system. The software and analysis work covered DH modelling, four-bar-aware forward/inverse kinematics, workspace reasoning, Jacobian/singularity analysis and trajectory development.

The software work also included a **laptop-hosted Python bridge and WebGL CAD simulator**, which is included in the complete project archive. It serves the ESP32 dashboard, displays the CAD assembly, previews candidate poses and provides an approve/cancel step before sending commands. See the [laptop simulator guide](LAPTOP_SIMULATOR_GUIDE.md). Its limitations are documented separately: no collision checker, no measured servo-angle feedback and no validated full-stroke scan.

Phase 3 (1 December 2026) documented Jacobian, singularity, torque-estimation and trajectory analysis. Subsequent intermediate bench testing added useful subsystem evidence: PCA9685 communication, limited servo operation, bidirectional rail jogging, encoder decoding, and short-range encoder-based positioning. These tests did not establish repeatable full-stroke scanning; see the [intermediate test log](INTERMEDIATE_TEST_LOG.md).

## Digital models and peer contributions

The earlier URDF / robot-description work was contributed by **Basant Yasser Mohamed and her Team 15 colleagues**. The **final URDF included in the final project submission was completed by Rebal Sherif**. These are distinct stages and should not be conflated.

The project also consulted a peer-shared exploded/assembly model and an interactive Claude artifact. Their individual creators were not identified in the available record; they are acknowledged as peer references, not as Rebal's individual work. See [Acknowledgements](ACKNOWLEDGEMENTS.md) and [References](REFERENCES.md).

## Submission boundary

The author identifies `yarab.ino` as the final working controller baseline, operating one day before submission. The final rail sweep did not reliably use the full extension, and the camera-based feature was not completed. The final archive does not claim a validated autonomous camera pipeline, repeatable full-stroke scan or safety-certified operation. See [Validation and limitations](VALIDATION_AND_LIMITATIONS.md).
