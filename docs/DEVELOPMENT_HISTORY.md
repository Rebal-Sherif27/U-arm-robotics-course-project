# Development history

This summary consolidates the Phase 2 report, supplied source snapshots and the author's first-hand account. It is not a timestamp-complete laboratory log.

## Early mechanical exploration

The arm adapted the meArm-UPV mechanism at approximately 2× scale and integrated it with a motorised linear carriage. Early work compared rail profiles, carriage plates and drive arrangements. The first rail reference images were exploratory options; their original capture dates are not recorded and they should not be mistaken for all-final components.

## Mechanical build and electrical integration

The arm links and brackets were fabricated and assembled with the rail carriage. Practical issues included fastener selection, missing nuts, spacer adjustments, pulley/belt fit and joint clearances. The electrical system combined an ESP32, servo driver, rail motor driver, encoder and home switch. The author reports repeated wiring and soldering work; two ESP32 boards were lost after wiring mistakes, but the exact cause of each failure was not recorded.

## Kinematics and stable firmware

The author derived the DH model and developed four-bar-aware FK/IK and trajectory logic. The author identifies `yarab.ino` as working one day before submission. Once it worked, the firmware was deliberately left stable.

## Simulator and preview iterations

V14–V23 were predominantly simulator/bridge iterations to align the visual preview with the working controller and physical geometry. A recurring issue was the base orientation/rest-pose mismatch. The version numbers describe simulator/bridge development, not a sequence of physical firmware reflashes.

## Final sweep and camera feature

The final sweep/scanning routine did not reliably reach maximum rail extension. On a later attempt, the rail moved from the connector end toward the far end, but this did not establish repeatable full-stroke scanning. The exact cause was not instrumentally determined.

The camera-based vision feature was not completed because there was insufficient time to make the camera work before submission. There was no operational camera stream, object-detection pipeline or visual-feedback loop in the submitted system.
