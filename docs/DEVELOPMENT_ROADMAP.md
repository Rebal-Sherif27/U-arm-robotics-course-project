# Final Project Status and Verification Record

## Project closure

T2 was completed and submitted. This document records the final evidence status supported by the Phase 2 and Phase 3 reports, later firmware and interface source snapshots, and the development record.

Project completion is not treated as proof that every intended capability passed physical validation. Where the available evidence describes an implementation, simulation, historical test, or unresolved limitation, that distinction is retained.

## Evidence terminology

- **Documented:** Described in a supplied report, source excerpt, or development record.
- **Implemented in prototype:** A software or hardware implementation is evidenced; full validation is not implied.
- **Bench-tested:** A subsystem was exercised in a controlled test.
- **Numerically / simulation-verified:** Checked in software or a simulation environment.
- **Hardware-validated:** Supported by a recorded physical test under stated conditions.
- **Open / not established:** The available evidence does not establish the claim.

## Final status snapshot

| Workstream | Evidence in the project record | Final documentation status |
|---|---|---|
| Mechanical arm and rail | Assembly and mechanical development are documented in the project history and Phase 2 material. | Built and submitted; final revision photographs and a complete as-built drawing should accompany any detailed configuration claims. |
| Servo control | Historical report describes individual PWM tests and the development record documents servo command and limit work. | Prototype control documented; do not imply independent joint-position feedback. |
| Rail motor and encoder | Phase 3 documents encoder acquisition, homing and rail jog. Later firmware snapshots add an encoder-count `/goto` target routine. | Rail target-count positioning is implemented in later source variants; scale constants disagree and final scan/return extension remained inconsistent. |
| Homing and travel reference | Phase 3 report documents startup homing; later target-positioning code requires a valid homed state. | Behaviour varies by firmware revision. The flashed sketch and final physical calibration are not identified by the current archive. |
| Four-bar FK/IK | Supplied Python implementation and development history describe four-bar-aware forward and inverse kinematics. | Analytical implementation documented; physical positioning accuracy requires separate measured-pose evidence. |
| ESP32-side kinematics | A C++ appendix is identified in the historical report. | Compilation and final hardware validation are not established by the available repository contents. |
| CAD digital twin | An offline CAD planner excerpt and calibration history are documented. | Offline modelling and planning are documented; do not imply that the planner itself sends actuator commands. |
| Trajectory execution | Trajectory and sweep development, intermediate constraint rejections, and execution issues are recorded. | Partial execution behaviour documented; do not claim all planned paths completed successfully. |
| Collision checking | The supplied offline planner excerpt does not establish collision checking. | Not established; do not describe the system as collision-safe. |
| Integrated pick-and-place | Pick-and-place is the intended application, but the available records identify incomplete rail extension during scan/return. | Do not claim fully validated autonomous pick-and-place unless separate end-to-end physical evidence is added. |

Later firmware variants and the preview/bridge mismatch are compared in [Software and Firmware Compatibility](SOFTWARE_COMPATIBILITY.md). The compatibility record is source-level evidence; it does not identify the deployed binary.

## Final known limitation

The final project assessment recorded that the inverse-kinematics workflow was generally functional, while the rail did not consistently complete the intended extension during the scan/return sequence.

This distinction matters:
- A valid IK candidate establishes a mathematical solution under the model's assumptions.
- A commanded rail coordinate is a target, not proof that the carriage reached it.
- Physical execution must be assessed using the measured encoder position and the controller's completion or stop state.

The available record does not establish a definitive instrumented root cause for the inconsistent rail completion. The limitation is therefore reported as an observed behaviour, not assigned an unproven diagnosis.

## Validation claims and evidence discipline

Before publishing a quantitative performance claim, retain the corresponding test record. At minimum, a useful record should identify:

- Test ID and date.
- Hardware revision and firmware/software version.
- Initial state and reference datum.
- Target command and expected result.
- Measured response, including encoder position where applicable.
- Pass criteria and actual outcome.
- Evidence file, such as a log, photograph, plot, or continuous demonstration video.
- Limitations and any relevant environmental or setup conditions.

Servo command values must not be described as measured joint angles unless independent feedback is available. Encoder feedback applies to the rail axis only. A Wi-Fi STOP must not be described as a hardwired emergency stop.

## Further work — outside the submitted project

The following are useful directions for a future revision or a new build; they are not represented as unfinished obligations for the submitted project:

1. Archive the exact submitted firmware, desktop application, CAD assembly, and calibration files as a versioned final baseline.
2. Publish the final as-built wiring diagram, power architecture, pin map, and mechanical bill of materials.
3. Reconcile historical rail measurements and joint limits against the final hardware configuration.
4. Add repeatable rail tests in both directions, including full out-and-back cycles with target-versus-measured encoder records.
5. Compare FK predictions with multiple measured physical reference poses.
6. Validate complete trajectories against joint limits, coupled clearance constraints, linkage closure, branch continuity, rail limits, and actuator constraints before execution.
7. Add and validate collision checking before making collision-safety claims.
8. Preserve an end-to-end demonstration and trial record if autonomous pick-and-place performance is demonstrated in a future revision.

## Project boundary

The robot was submitted, and no further physical modifications are planned for this project version. Documentation, source archiving, and portfolio presentation can continue without changing the submitted hardware baseline.
