# Project overview

## University project and objective

**T2** was developed for **Robotics Engineering (MDPS 423)** at Cairo University, Faculty of Engineering, during **Fall 2026**. The course assignment was structured for four-person teams; Rebal completed this project independently. The Phase 2 brief was open-ended: choose and justify an application, define robot configuration and workspace, develop a kinematic model, design an end effector, assemble and wire the mechanism, implement manual control, and demonstrate the intended task. Camera systems, computer vision and image processing were not required in Phase 2.

The selected concept was a rail-mounted pick-and-place arm. The course TA supplied the initial cut files used as fabrication inputs. Rebal independently developed the CAD assembly and the remaining mechanical design/layout, then assembled, fitted and integrated the physical arm and motorised carriage. The resulting design has similarities to a publicly available GrabCAD model, but it is not identical and should not be described as a direct copy or as an unchanged downloaded assembly.

## Individual authorship and scope

This was an individually executed project; no teammates co-developed the CAD, assembly, electronics, embedded control, kinematic analysis or laptop simulator. The TA-provided cut files were course-provided starting inputs, not a co-authored project contribution. Limited advice received during a troubleshooting session is acknowledged separately and is not presented as project implementation work.

## Intended application and incomplete subsystems

The intended application was a rail-mounted pick-and-place concept: position the arm along the rail, survey its reachable workspace and use a camera to identify objects. This was the intended application, not a completed autonomous demonstration.

The auxiliary gripper was prototyped with 3D-printed PLA and TPU parts. Its printed gear did not correctly mesh with the SG90 servo output gear. During tests the interface wore and slipped, so the servo rotated without reliably driving the gripper; it remained closed and was not commissioned. No successful grasp or pick-and-place sequence was demonstrated.

An ESP camera was prepared for the planned vision feature, but camera integration was not operational by submission. No working image stream, object-detection pipeline, closed-loop visual control or completed physical workspace scan was established.

## Degrees of freedom

There are four positioning coordinates: rail translation (prismatic), base rotation, shoulder rotation and elbow-servo rotation. The elbow servo drives a four-bar linkage, so its command angle is not the effective forearm angle. The gripper is a separate auxiliary actuator and is not a fifth positioning DOF. The reported kinematic endpoint is the wrist, not the gripper fingertip TCP.

## Rail travel and assembly length

The **850 mm figure is the permitted movement of the robot/carriage along the rail**. It is not the overall rail assembly length. When describing the complete rail length, include the robot base diameter in addition to the 850 mm movement allowance. The base diameter is not stated in the available project record, so this repository does not claim a numeric full-assembly length.

## Engineering work and simulation-to-hardware alignment

The software and analysis work covered DH modelling, four-bar-aware forward/inverse kinematics, workspace reasoning, Jacobian/singularity analysis and trajectory development.

The laptop simulator also required repeated calibration and alignment against the physical robot. The 90-degree base-orientation correction was one part of that work, not the entire calibration. Multiple geometric, coordinate-frame and pose-alignment details had to be reconciled between the simulation and assembled mechanism. These adjustments improved correspondence between the digital model and hardware; they do not, by themselves, prove perfect physical positioning accuracy or collision safety.

The software work also included a **laptop-hosted Python bridge and WebGL CAD simulator**, which is included in the complete project archive. It serves the ESP32 dashboard, displays the CAD assembly, previews candidate poses and provides an approve/cancel step before sending commands. See the [laptop simulator guide](LAPTOP_SIMULATOR_GUIDE.md). Its limitations are documented separately: no collision checker, no measured servo-angle feedback and no validated full-stroke scan.

Phase 3 (1 December 2026) documented Jacobian, singularity, torque-estimation and trajectory analysis. Subsequent intermediate bench testing added subsystem evidence: PCA9685 communication, limited servo operation, bidirectional rail jogging, encoder decoding, and short-range encoder-based positioning. These tests did not establish repeatable full-stroke scanning; see the [intermediate test log](INTERMEDIATE_TEST_LOG.md).

## Submission boundary

The author identifies `yarab.ino` as the final working controller baseline, operating one day before submission. The final rail sweep did not reliably use the full permitted extension, and the camera-based feature was not completed. The final archive does not claim a validated autonomous camera pipeline, repeatable full-stroke scan or safety-certified operation. See [Validation and limitations](VALIDATION_AND_LIMITATIONS.md).
