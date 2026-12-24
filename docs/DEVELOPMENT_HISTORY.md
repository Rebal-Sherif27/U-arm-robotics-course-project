# Development history

This summary consolidates the Phase 2 and Phase 3 report versions, supplied firmware/source snapshots, the intermediate bench-test handover and the author's first-hand corrections. It is not a timestamp-complete laboratory log.

## 1. Initial concept, course cut files and rail exploration

The course teaching assistant supplied the initial cut files used as fabrication inputs. Rebal independently developed the CAD assembly and mechanical layout around those inputs, then assembled and integrated the mechanism with a motorised linear rail. The course project was assigned to four-person teams, but T2 was executed by Rebal alone as a one-person effort. The completed T2 CAD/assembly has similarities to a publicly available GrabCAD model, but it is not the same model and was not an unchanged download or direct reproduction.

The following AI-generated illustration was supplied as an initial concept reference; it is not an as-built design.

![AI-generated initial concept reference](../media/design-references/01_ai_concept_board.webp)

A supplied CAD assembly was also used as a geometry reference. It is a static assembly without motion mates/constraints, so it should not be represented as a motion-ready or kinematically validated model.

![Supplied static CAD assembly reference](../media/design-references/02_supplied_static_cad_assembly.webp)

## 2. CAD, printing, assembly and end-effector iterations

The TA-provided cut files were the initial fabrication inputs. The CAD assembly, mechanical layout, fitment decisions, component adjustments and integration of the arm with the motorised rail were developed and carried out independently by Rebal. The final prototype views are in the [photo gallery](PHOTO_GALLERY.md).

![Early physical assembly](../media/development/01_early_physical_assembly.webp)

Practical issues included fastener selection, missing nuts, spacer adjustment, pulley/belt fit and joint clearances.

The acrylic-vs-PLA material decision is recorded in the [build guide](BUILD_AND_ELECTRONICS_GUIDE.md): acrylic was difficult to rework, prone to cracking in this application and less suitable for the loaded moving joints; 3D-printed PLA was preferred for the custom structural parts.

A separate gripper prototype was printed twice, once in TPU and once in PLA. The drive-gear tooth geometry was not correctly matched to the small servo output geometry. Repeated actuation progressively wore/stripped the printed teeth, leaving the gripper unable to open and close reliably and jammed in the closed position. The project therefore did not reach a reliable working gripper or completed pick-and-place demonstration. This is recorded as a prototype iteration and design limitation, not a working end-effector result.

## 3. Electrical integration and failures

The electrical system combined ESP32 development boards, an external servo supply, PCA9685 servo PWM, an H-bridge rail driver, an encoder and a home switch. The enclosure and perfboard photographs in the [photo gallery](PHOTO_GALLERY.md) document the evolving electronics layout and wiring.

Two MG995 servo motors burned during development. An early ZK-5AD motor-driver unit also burned during testing after an early test-sketch attempt; it was not the final driver. The first L298N was unreliable and was later replaced. The replacement L298N passed basic forward/reverse tests.

One ESP32 board was damaged after a suspected power/ground wiring error near the 3.3 V connection. The laptop-connected ESP32 continued operating and did not damage the laptop. The wiring and grounding checks were part of the author's own troubleshooting and integration work.

## 4. Kinematics and stable firmware

The author derived the DH model and developed four-bar-aware FK/IK and trajectory logic. The author identifies `yarab.ino` as working one day before submission. Once it worked, the firmware was deliberately left stable.

## 5. Simulation-to-hardware geometry and calibration

A significant part of the simulator work was making its geometry and coordinate representation correspond to the physical robot. This required multiple rounds of alignment and calibration across the digital model and assembled mechanism. The 90-degree base-orientation correction was one visible part of this work, not the entirety of it. The work should not be reduced to a single base rotation; multiple geometric, coordinate-frame and pose-alignment details were reconciled between simulation and hardware.

These calibration steps improved the simulator's correspondence to the physical assembly. They do not establish a quantified positioning-accuracy specification or collision-free operation.

## 6. Phase 3 and intermediate testing

The Phase 3 report (1 December 2026) presented Jacobian, singularity, workspace, simplified torque-estimation and trajectory analysis. It distinguished mathematical/software checks from physical validation.

Subsequent bench tests established limited PCA9685 and servo function, L298N direction control, signed encoder acquisition, short rail jogs and short-range closed-loop positioning. A later upload/startup incident caused unexpected rail motion and invalidated the temporary encoder reference; the cause was not conclusively established. Full-stroke scanning was therefore not accepted as passed. See the [intermediate test log](INTERMEDIATE_TEST_LOG.md).

## 7. Rail movement versus full rail assembly length

The **850 mm figure is the permitted robot/carriage movement along the rail**. It is not the full physical rail assembly length. The full rail length description must account for the base diameter in addition to the permitted movement; the base diameter is not stated in this repository. The final full-stroke scan did not reliably use the entire permitted movement, so the design allowance should not be presented as a successfully demonstrated full-stroke result.

## 8. Laptop-side simulator and dashboard iterations

V14–V23 were predominantly laptop-side simulator, browser-dashboard and Python-bridge iterations around the physical firmware baseline. The V23 package is preserved in [`simulation/laptop-v23/`](../simulation/laptop-v23/) and described in the [laptop simulator guide](LAPTOP_SIMULATOR_GUIDE.md).

The laptop application runs a Python localhost server, serves the ESP32 dashboard HTML, loads the CAD mesh into a browser WebGL renderer, previews FK/IK target poses and lets the operator approve or cancel a pose before forwarding a command. Robot mode bridges to a compatible ESP32 API; `--demo` runs an offline mock rail for interface testing.

The revisions addressed visual base orientation, rest pose, CAD alignment, pose/limit handling, request serialization, rail keepalive and sweep behaviour. V23 includes a simulation-side workspace-sweep preview intended to traverse the configured rail/base workspace limits. It checks software pose limits and provides a planning/preview visual; it is not a validated collision checker, autonomous physical scan or proof of the robot's full physical workspace. V23 removed an unverified elbow extension from the automatic workspace sweep and retained a coupled shoulder/elbow restriction.

The V23 `dashboard_reference.ino.gz` is included to provide the matching embedded HTML and configuration to the laptop bridge. It is a simulator reference snapshot, not the separately archived final firmware baseline and should not be flashed as a replacement.

## 9. Final sweep and camera feature

The intended next-stage application was a camera-assisted workspace scan followed by object detection and potential manipulation. An ESP32 camera module was prepared, but its image stream and the vision/object-detection pipeline were not brought online before submission. No visual-feedback loop or successful camera-based object detection is claimed.

The final sweep did not reliably use the full 850 mm permitted robot movement. On a later attempt, the rail moved from the connector end toward the far end, but this did not establish repeatable full-stroke scanning. The exact cause was not instrumentally determined. The workspace-sweep preview in V23 remains simulation-side evidence only.