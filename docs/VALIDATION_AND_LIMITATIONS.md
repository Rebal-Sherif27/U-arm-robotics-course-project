# Validation and limitations

## What the record supports

| Area | Evidence | Safe interpretation |
|---|---|---|
| Mechanical prototype | Prototype photos and build history | The robot was assembled; photos do not establish accuracy, repeatability or payload capacity. |
| Final firmware | Supplied `yarab.ino` source and author's recollection | The author reports it was working one day before submission; no independent flash log is archived. |
| DH / FK / IK | Phase 2 report and Python source | The mathematical model and solvers were developed; physical positioning accuracy is a separate question. |
| Laptop simulator / bridge | V23 `t2_sim.py`, `sim.js.gz`, CAD mesh and V23 dashboard reference sketch | A laptop-hosted Python bridge, WebGL CAD visualization, pose preview/approval layer and offline demo mode are included. Robot-connected operation requires a compatible ESP32 API; the source does not prove physical motion accuracy or collision safety. |
| Rail encoder | Firmware and historical notes | Encoder feedback is available after homing; the assumed 850 mm / 7,537-count scale requires physical measurement. |

## Simulator-specific boundaries

The V23 laptop simulator is more than a static CAD preview: it animates a target pose, presents an approve/cancel step, and can bridge requests to a compatible ESP32 dashboard. Its limits remain important:

- It does not include a validated collision checker or prove that a displayed pose is mechanically safe.
- Servo animation follows commanded setpoints at an assumed rate; actual joint angles are not independently measured.
- Rail position can be read from the encoder after homing, but the rail scale requires ruler-referenced calibration.
- Offline demo mode uses synthetic rail motion and is not physical test evidence.
- The V23 dashboard reference sketch uses different shoulder/elbow limits from the separately archived final firmware; these configurations must not be mixed without reconciliation.
- The Wi-Fi STOP request is not a hardwired emergency stop.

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
