# Validation and limitations

## What the record supports

| Area | Evidence | Safe interpretation |
|---|---|---|
| Mechanical prototype | Prototype photos and build history | The robot was assembled by the author. The course TA supplied initial cut files; the CAD assembly/layout and physical integration were developed independently by Rebal. Photos do not establish accuracy, repeatability or payload capacity. |
| CAD origin | Course cut files and the author's CAD/assembly work; comparison with a similar public GrabCAD design | The T2 assembly is not an unchanged GrabCAD model. Do not attribute the complete CAD assembly to GrabCAD or imply another student co-developed the project. |
| Final firmware | Supplied `yarab.ino` source and author's recollection | The author reports it was working one day before submission; no independent flash log is archived. |
| DH / FK / IK | Phase 2 report and Python source | The mathematical model and solvers were developed; physical positioning accuracy is a separate question. |
| Simulation-to-hardware calibration | Simulator revisions and author's account of repeated alignment work | Multiple geometric, coordinate-frame and pose-alignment adjustments were required to make the simulator correspond to the physical robot. The 90-degree base-orientation correction was one part of this work, not the full calibration. This does not independently quantify final accuracy. |
| Laptop simulator / bridge | V23 `t2_sim.py`, `sim.js.gz`, CAD mesh and V23 dashboard reference sketch | A laptop-hosted Python bridge, WebGL CAD visualization, pose preview/approval layer and offline demo mode are included. Robot-connected operation requires a compatible ESP32 API; the source does not prove physical motion accuracy or collision safety. |
| Rail travel | Final firmware constants and project geometry notes | **850 mm is the permitted robot/carriage movement along the rail, not the complete rail assembly length.** To describe the full assembly length, add the robot base diameter to the 850 mm movement allowance. The base diameter is not specified here. |
| Rail encoder conversion | Final firmware source and intermediate test log | The firmware contains a 7,537-count / 850 mm conversion (8.8671 counts/mm). This is a configured conversion, not proof that the whole permitted movement was achieved repeatably in the final sweep. The test log's approximately 15,008-count observed span is a separate recorded quantity; the decoding/reference conventions should be stated before treating the values as directly comparable. |

## Simulator-specific boundaries

The V23 laptop simulator is more than a static CAD preview: it animates a target pose, presents an approve/cancel step, and can bridge requests to a compatible ESP32 dashboard. Its limits remain important:

- It does not include a validated collision checker or prove that a displayed pose is mechanically safe.
- Servo animation follows commanded setpoints at an assumed rate; actual joint angles are not independently measured.
- The simulator required multiple geometry/coordinate alignment adjustments against the physical robot. The base's 90-degree orientation correction was one of several alignment tasks, not the only calibration performed.
- The rail coordinate is interpreted as permitted robot/carriage movement. The 850 mm travel allowance is not the full physical rail length; the robot base diameter must be added when describing the overall length.
- Offline demo mode uses synthetic rail motion and is not physical test evidence.
- The V23 dashboard reference sketch uses different shoulder/elbow limits from the separately archived final firmware; these configurations must not be mixed without reconciliation.
- The Wi-Fi STOP request is not a hardwired emergency stop.

## Final sweep and scanning

The final sweep did not reliably use the full permitted rail movement. On a second attempt, the rail moved from the connector end toward the far end. That movement is recorded, but it is not a repeatability test and does not establish that the complete scanning sequence worked properly. No definitive instrumented root cause is available.

A valid IK solution is a mathematical result. It is not proof that the carriage reached the requested physical endpoint.

## Intended application, gripper and camera/vision limitations

The intended application was a rail-mounted pick-and-place concept in which the arm would survey its reachable workspace and use a camera to identify objects. This was the design intent, not a completed physical demonstration.

### Gripper

The gripper was an auxiliary mechanism, not a fifth positioning DOF. Printed gripper prototypes were made in both PLA and TPU. The printed gear did not correctly mesh with the SG90 servo output gear. During testing the gear interface wore/slipped, so the servo could rotate without reliably transmitting motion to the gripper; the gripper remained closed. The gripper was not commissioned and no successful grasp or pick-and-place sequence was established.

### Camera and workspace scan

An ESP camera was prepared for the intended vision feature, but camera integration was not operational at submission. No working image stream, object-detection pipeline or closed-loop visual control was established. The planned workspace sweep/object scan was not completed as a working physical function.


## Other boundaries

- Servo angles are commanded setpoints; independent arm-joint feedback is not documented.
- The permitted 850 mm robot movement is distinct from total rail assembly length.
- The gripper-tip TCP offset is not included in the archived wrist-point model.
- A validated collision checker is not included.
- A Wi-Fi STOP request is not a hardwired emergency stop.
- Repeatable autonomous pick-and-place or scanning is not established by the supplied test record.
