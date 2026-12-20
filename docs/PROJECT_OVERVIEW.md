# Project overview

## Course and objective

This project was completed for **Robotics Engineering MDPS 423** at Cairo University, Faculty of Engineering. The Phase 2 brief was open-ended: choose and justify an application, define the robot configuration and workspace, develop a kinematic model, design an end effector, assemble and wire the mechanism, implement manual control, and demonstrate the intended task. Camera systems, computer vision and image processing were explicitly not required in Phase 2.

The selected concept was a rail-mounted pick-and-place arm. The arm adapts a meArm-UPV-style mechanism at approximately 2× scale and adds a motor-driven linear carriage to extend the workspace.

## Degrees of freedom

There are four positioning coordinates: rail translation (prismatic), base rotation, shoulder rotation and elbow-servo rotation. The elbow servo drives a four-bar linkage, so its command angle is not the effective forearm angle. The gripper is a separate actuator and is not a fifth positioning DOF.

## Engineering work

The project covered mechanical adaptation and 3D printing, rail and carriage assembly, electrical integration, ESP32 control, DH modelling, four-bar-aware forward/inverse kinematics, workspace reasoning and trajectory development. A browser CAD preview and Python bridge were developed as a separate software layer.

The author reports deriving the DH model and implementing the core kinematics and trajectory mathematics. AI tools were used during programming and debugging, but the work required repeated inspection, corrections and physical integration; it should be described as iterative engineering development.

## Simulation

The later V14–V23 snapshots were principally simulator, browser-preview and Python-bridge iterations around an already-working physical firmware baseline. They addressed visual base orientation, rest pose, CAD alignment, UI constraints, request handling and rail keep-alive/sweep behaviour. They are not a record of many firmware rewrites or repeated physical flashes.

## Submission boundary

The author identifies `yarab.ino` as the final working controller baseline, operating one day before submission. The final rail sweep did not reliably use the full extension, and the camera-based feature was not completed. See [Validation and limitations](VALIDATION_AND_LIMITATIONS.md).
