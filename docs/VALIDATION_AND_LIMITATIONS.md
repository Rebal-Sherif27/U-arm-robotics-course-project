# Validation and limitations

## What the record supports

| Area | Evidence | Safe interpretation |
|---|---|---|
| Assembly and integration | Prototype photos, static CAD references and build history | The physical arm used existing GrabCAD-sourced geometry and was assembled/integrated with the rail. The project does not claim original mechanical design; photos do not establish accuracy, repeatability or payload capacity. |
| Final firmware | Supplied `yarab.ino` source and author's recollection | The author reports it was working one day before submission; no independent flash log is archived. |
| DH / FK / IK | Phase 2 report and Python source | The mathematical model and solvers were developed; physical positioning accuracy is a separate question. |
| Laptop-side simulator / bridge | V23 source package in `simulator/v23` | The Python bridge and browser CAD renderer provide visualisation and control interfaces; demo rail motion is synthetic and the visualiser is not physical test evidence, a physics engine or collision checker. |
| Rail encoder | Firmware and historical notes | Encoder feedback is available after homing; the assumed 850 mm / 7,537-count scale requires physical measurement. |

## Final sweep and scanning

The final sweep did not reliably extend the rail to its maximum. On a second attempt, the rail moved from the connector end toward the far end. That movement is recorded, but it is not a repeatability test and does not establish that the complete scanning sequence worked properly. No definitive instrumented root cause is available.

A valid IK solution is a mathematical result. It is not proof that the carriage reached the requested physical endpoint.

## Camera and vision

The camera-based feature was unfinished at submission. There is no confirmed working camera connection, image stream, OpenCV pipeline, object-detection result or closed-loop visual control. Do not rely on it as a working feature.

## Other boundaries

- Servo angles are commanded setpoints; independent arm-joint feedback is not documented.
- Rail scale requires ruler-referenced measurement in both directions.
- The gripper-tip TCP offset is not included in the archived wrist-point model.
- A validated collision checker is not included.
- A Wi-Fi STOP request is not a hardwired emergency stop.
- Repeatable autonomous pick-and-place or scanning is not established by the supplied test record.
