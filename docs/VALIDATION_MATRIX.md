# Validation Matrix

This matrix separates analytical/software evidence from physical validation. It reflects the project documentation and the Phase 3 presentation/poster. It must be updated only when a corresponding test record is available.

| Capability | Documented result | Physical validation status | What would constitute adequate evidence |
|---|---|---|---|
| Four-DOF model | Rail + base + shoulder + four-bar-coupled elbow model documented | Physical frame/offset accuracy not established | Measured reference poses with model-prediction residuals |
| Forward / inverse kinematics | Analytical FK/IK implementation and software round-trip work documented | End-to-end physical target accuracy not established | Repeated physical targets with measured wrist position |
| Jacobian | 3×4 translational Jacobian and finite-difference comparison reported in Phase 3 material | Not validated on the physical arm | Recorded hardware motion and measured differential response |
| Workspace | 28,000-sample software workspace analysis reported | Not a measured physical reach envelope | Physical boundary trials with safe limits and recorded coordinates |
| MoveJ / MoveL | Offline quintic trajectory generation and analysis documented | Phase 3 report states trajectories were not executed on the physical arm | Approved low-speed trials with planned-versus-measured path error |
| Rail encoder | Phase 3 report records encoder acquisition and homing; later source snapshots use encoder counts and a homed reference. | Phase 3 report says the scale and usable endpoints were not calibrated. Later firmware variants use different counts/mm constants; deployed version and accepted scale are unknown. | Ruler-referenced forward/reverse tests, with raw counts, physical distance, repeatability and versioned calibration |
| Rail position control | Phase 3 report states no closed-loop absolute position control in that revision. Later source snapshots include a `/goto` handler that converts a requested coordinate to an encoder target, applies a count tolerance and monitors for encoder stall. | Later source-level target-count control is implemented in at least two uploaded variants; physical positioning accuracy and full-stroke performance are not established, and the flashed version is unknown. | Identify deployed firmware; log target and measured counts, ruler distance, completion state and stop reason across repeated in/out moves |
| Homing | Home/reference behaviour appears in earlier project records | Repeatability is not established by the Phase 3 evidence | Repeated homing cycles with measured datum variation |
| Servo calibration | Servo commands and historical limits are documented | Servo offsets and measured joint positions remain unverified | Physical angle measurements across the working range |
| Gripper / TCP | Gripper is an auxiliary actuator; wrist-point model excludes fingertip offset | Gripper TCP calibration not established | Calibrated tool-centre-point measurement |
| Vision | Proposed ESP32-S3 camera-to-laptop pipeline documented | Sensor identity and image stream not verified in the presentation | Verified image stream plus detection/localization metrics |
| Integrated pick-and-place | Intended application and proposed vision/control flow documented | End-to-end physical demonstration not established in Phase 3 material | Continuous video and trial log showing perception, planning, approval, execution, and successful placement |

## Interpretation

- **Software-verified** means checked in code, numerical analysis, or simulation.
- **Hardware-tested** means exercised on the physical prototype; it does not automatically mean repeatable or accurate.
- **Hardware-validated** requires recorded measurements and stated pass criteria.
- **Pending / not established** means the available evidence does not support a stronger claim.

The Phase 3 report identifies physical trajectory tracking, calibrated rail positioning, gripper TCP, camera streaming and integrated pick-and-place as pending. Later uploaded firmware source contains a rail target-count routine, but the encoder spans and joint limits differ between variants. Implementation in a source file must not be treated as proof of deployed or physically validated behaviour.

## Recommended evidence record

For each future physical test, record:

1. Test ID, date, hardware revision, and firmware/software version.
2. Initial state, reference datum, and test setup.
3. Commanded target and acceptance tolerance.
4. Measured response and instrumentation used.
5. Pass/fail result and observed failure mode.
6. Raw log, plot, photograph, or continuous video.
7. Any limitations, exclusions, or deviations from the procedure.
