# Development history

This summary consolidates the Phase 2 and Phase 3 report versions, supplied firmware/source snapshots, the intermediate bench-test handover and the author's first-hand corrections. It is not a timestamp-complete laboratory log.

## 1. Initial concept and rail exploration

The mechanical starting point was an existing CAD assembly/reference sourced from GrabCAD; this was not an original ground-up mechanical design. The work documented here focuses on the physical assembly, fitment, component adjustments and integration of the arm with a motorised linear rail. The following AI-generated illustration was supplied as an initial concept reference; it is not an as-built design.

![AI-generated initial concept reference](../media/design-references/01_ai_concept_board.webp)

A supplied CAD assembly was also used as a geometry reference. It is a static assembly without motion mates/constraints, so it should not be represented as a motion-ready or kinematically validated model.

![Supplied static CAD assembly reference](../media/design-references/02_supplied_static_cad_assembly.webp)

## 2. CAD, printing and assembly

A CAD model sourced from GrabCAD was used as the mechanical reference. The physical arm and rail were then assembled and integrated; this photo records an early assembly stage. The final prototype views are in the [photo gallery](PHOTO_GALLERY.md).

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

## 6. Laptop-side simulator and dashboard iterations

V14–V23 were predominantly laptop-side simulator, browser-dashboard and Python-bridge iterations around the physical firmware baseline. The V23 package is preserved in [`simulation/laptop-v23/`](../simulation/laptop-v23/) and described in the [laptop simulator guide](LAPTOP_SIMULATOR_GUIDE.md).

The laptop application runs a Python localhost server, serves the ESP32 dashboard HTML, loads the CAD mesh into a browser WebGL renderer, previews FK/IK target poses and lets the operator approve or cancel a pose before forwarding a command. Robot mode bridges to a compatible ESP32 API; `--demo` runs an offline mock rail for interface testing.

The revisions addressed visual base orientation, rest pose, CAD alignment, pose/limit handling, request serialization, rail keepalive and sweep behaviour. V23 removed an unverified elbow extension from the automatic workspace sweep and retained a coupled shoulder/elbow restriction. That was a conservative software change, not physical collision validation or proof of maximum workspace.

The V23 `dashboard_reference.ino.gz` is included to provide the matching embedded HTML and configuration to the laptop bridge. It is a simulator reference snapshot, not the separately archived final firmware baseline and should not be flashed as a replacement.

## 7. Final sweep and camera feature

The final sweep did not reliably reach maximum rail extension. On a later attempt, the rail moved from the connector end toward the far end, but this did not establish repeatable full-stroke scanning. The exact cause was not instrumentally determined.

The camera-based vision feature was not completed because there was insufficient time to make the camera work before submission. There was no operational camera stream, object-detection pipeline or visual-feedback loop in the submitted system.
