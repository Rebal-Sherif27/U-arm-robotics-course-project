# Project overview

## University project and objective

**T2** was developed for **Robotics Engineering (MDPS 423)** at Cairo University, Faculty of Engineering, during **Fall 2026**. The Phase 2 brief was open-ended: choose and justify an application, define robot configuration and workspace, develop a kinematic model, design an end effector, assemble and wire the mechanism, implement manual control, and demonstrate the intended task. Camera systems, computer vision and image processing were not required in Phase 2.

The selected concept was a rail-mounted pick-and-place arm. The course TA supplied the initial cut files used as fabrication inputs. Rebal independently developed the CAD assembly and the remaining mechanical design/layout, then assembled, fitted and integrated the physical arm and motorised carriage. The resulting design has similarities to a publicly available GrabCAD model, but it is not identical and should not be described as a direct copy or as an unchanged downloaded assembly.

## Individual authorship and scope

The course project was assigned to four-person teams, but Rebal completed this implementation alone as a one-person effort. No teammates co-developed the CAD, assembly, electronics, embedded control, kinematic analysis or laptop simulator. The TA-provided cut files were course-provided starting inputs, not a co-authored project contribution. Limited advice received during a troubleshooting session is acknowledged separately and is not presented as project implementation work.

## Degrees of freedom

There are four positioning coordinates: rail translation (prismatic), base rotation, shoulder rotation and elbow-servo rotation. The elbow servo drives a four-bar linkage, so its command angle is not the effective forearm angle. The gripper is a separate auxiliary actuator and is not a fifth positioning DOF. The reported kinematic endpoint is the wrist, not the gripper fingertip TCP.

## Gripper prototype and intended task

The selected application was a rail-mounted pick-and-place arm. The gripper was prototyped and printed twice, using TPU and PLA. Its printed drive gear did not correctly match the small servo's tooth geometry; repeated tests progressively stripped the printed teeth, and the gripper became unable to open and close reliably, remaining jammed closed. A reliable end effector was not achieved, and no successful object-gripping or pick-and-place task is claimed.

The intended next stage was a camera-assisted scan of the robot's workspace followed by object detection and potential manipulation. An ESP32 camera module was prepared, but the camera image stream and vision/object-detection pipeline were not made operational before submission.

## Rail travel and assembly length

The **850 mm figure is the permitted movement of the robot/carriage along the rail**. It is not the overall rail assembly length. When describing the complete rail length, include the robot base diameter in addition to the 850 mm movement allowance. The base diameter is not stated in the available project record, so this repository does not claim a numeric full-assembly length.

## Engineering work and simulation-to-hardware alignment

The software and analysis work covered DH modelling, four-bar-aware forward/inverse kinematics, workspace reasoning, Jacobian/singularity analysis and trajectory development.

The laptop simulator also required repeated calibration and alignment against the physical robot. The 90-degree base-orientation correction was one part of that work, not the entire calibration. Multiple geometric, coordinate-frame and pose-alignment details had to be reconciled between the simulation and assembled mechanism. These adjustments improved correspondence between the digital model and hardware; they do not, by themselves, prove perfect physical positioning accuracy or collision safety.

The software work also included a **laptop-hosted Python bridge and WebGL CAD simulator**, which is included in the complete project archive. It serves the ESP32 dashboard, displays the CAD assembly, previews candidate poses and provides an approve/cancel step before sending commands. The simulator also includes a workspace-sweep preview that traverses the configured model workspace/limits; this is a simulated planning/preview feature, not a validated physical scan. See the [laptop simulator guide](LAPTOP_SIMULATOR_GUIDE.md). Its limitations are documented separately: no collision checker, no measured servo-angle feedback and no validated full-stroke scan.

Phase 3 (1 December 2026) documented Jacobian, singularity, torque-estimation and trajectory analysis. Subsequent intermediate bench testing added subsystem evidence: PCA9685 communication, limited servo operation, bidirectional rail jogging, encoder decoding, and short-range encoder-based positioning. These tests did not establish repeatable full-stroke scanning; see the [intermediate test log](INTERMEDIATE_TEST_LOG.md).

## Submission boundary

The author identifies `yarab.ino` as the final working controller baseline, operating one day before submission. The final rail sweep did not reliably use the full permitted extension, and the camera-based feature was not completed. The final archive does not claim a validated autonomous camera pipeline, repeatable full-stroke scan, reliable gripper, autonomous object detection or safety-certified operation. See [Validation and limitations](VALIDATION_AND_LIMITATIONS.md).