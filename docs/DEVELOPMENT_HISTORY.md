# Development history

This summary consolidates the Phase 2 and Phase 3 report versions, supplied firmware/source snapshots, the intermediate bench-test handover and the author's first-hand corrections. It is not a timestamp-complete laboratory log.

## 1. Initial concept and rail exploration

The project adapted a meArm-UPV-style arm at approximately 2× scale and mounted it on a motorised linear rail. The following AI-generated illustration was supplied as an initial concept reference; it is not an as-built design.

![AI-generated initial concept reference](../media/design-references/01_ai_concept_board.webp)

A supplied CAD assembly was also used as a geometry reference. It is a static assembly without motion mates/constraints, so it should not be represented as a motion-ready or kinematically validated model.

![Supplied static CAD assembly reference](../media/design-references/02_supplied_static_cad_assembly.webp)

## 2. CAD, printing and assembly

The arm was modelled in CAD, then fabricated and assembled with the rail carriage. This photo records an early physical assembly stage; the final prototype views are in the [photo gallery](PHOTO_GALLERY.md).

![Early physical assembly](../media/development/01_early_physical_assembly.webp)

Practical issues included fastener selection, missing nuts, spacer adjustment, pulley/belt fit and joint clearances.

The acrylic-vs-PLA material decision is recorded in the [build guide](BUILD_AND_ELECTRONICS_GUIDE.md): acrylic was difficult to rework, prone to cracking in this application and less suitable for the loaded moving joints; 3D-printed PLA was preferred for the custom structural parts.

## 3. Electrical integration and failures

The electrical system combined ESP32 development boards, an external servo supply, PCA9685 servo PWM, an H-bridge rail driver, an encoder and a home switch. The enclosure and perfboard photographs in the [photo gallery](PHOTO_GALLERY.md) document the evolving electronics layout and wiring.

Two MG995 servo motors burned during development. An early ZK-5AD motor-driver unit also burned during testing after an early test-sketch attempt; it was not the final driver. The first L298N was unreliable and was later replaced. The replacement L298N passed basic forward/reverse tests.

One ESP32 board was damaged after a suspected power/ground wiring error near the 3.3 V connection. The laptop-connected ESP32 continued operating and did not damage the laptop. The later ground-reference correction was worked through with Ali Ibrahim; see the [build guide](BUILD_AND_ELECTRONICS_GUIDE.md).

## 4. Kinematics and stable firmware

The author derived the DH model and developed four-bar-aware FK/IK and trajectory logic. The author identifies `yarab.ino` as working one day before submission. Once it worked, the firmware was deliberately left stable.

## 5. Phase 3 and intermediate testing

The Phase 3 report (1 December 2026) presented Jacobian, singularity, workspace, simplified torque-estimation and trajectory analysis. It distinguished mathematical/software checks from physical validation.

Subsequent bench tests established limited PCA9685 and servo function, L298N direction control, signed encoder acquisition, short rail jogs and short-range closed-loop positioning. A later upload/startup incident caused unexpected rail motion and invalidated the temporary encoder reference; the cause was not conclusively established. Full-stroke scanning was therefore not accepted as passed. See the [intermediate test log](INTERMEDIATE_TEST_LOG.md).

## 6. Simulator and preview iterations

V14–V23 were predominantly simulator, browser-preview and Python-bridge iterations around the working physical firmware baseline. They addressed visual base orientation, rest pose, CAD alignment, UI constraints, request handling and rail keep-alive/sweep behaviour. They are not a record of repeated physical firmware rewrites.

## 7. Final sweep and camera feature

The final sweep did not reliably reach maximum rail extension. On a later attempt, the rail moved from the connector end toward the far end, but this did not establish repeatable full-stroke scanning. The exact cause was not instrumentally determined.

The camera-based vision feature was not completed because there was insufficient time to make the camera work before submission. There was no operational camera stream, object-detection pipeline or visual-feedback loop in the submitted system.
