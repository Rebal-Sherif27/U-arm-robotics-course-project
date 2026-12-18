# Validation Matrix

This matrix distinguishes analytical results, source-level implementation, interface behaviour, and physical validation. A capability is only marked hardware-validated when the record includes measured results and pass criteria.

| Capability | Evidence available | Physical validation status | Evidence needed for a stronger claim |
|---|---|---|---|
| Mechanical prototype | Assembly history and prototype photographs | Built and submitted; detailed as-built dimensional survey not included | As-built drawing, measured dimensions, and final revision record |
| Four-DOF model | Rail + base + shoulder + four-bar-coupled elbow model documented | Coordinate-frame and offset accuracy not established | Physical reference poses with model-prediction residuals |
| Forward / inverse kinematics | Analytical FK/IK implementation; Phase 3 report records a maximum FK-to-IK round-trip joint error of 8.5 × 10⁻¹⁴ in a software test | End-to-end physical target accuracy not established | Repeated physical targets and measured wrist position |
| Jacobian | 3×4 translational Jacobian; Phase 3 finite-difference comparison reported as 3.4 × 10⁻⁷ | Not validated on the physical arm | Recorded hardware motion and measured differential response |
| Workspace | 28,000-sample software workspace survey reported | Not a measured physical reach envelope | Supervised boundary trials with safe limits and measured coordinates |
| MoveJ / MoveL | Quintic trajectory generation and analysis documented | Phase 3 report does not establish physical trajectory tracking | Approved low-speed trials with planned-versus-measured path error |
| Joint command limits | Multiple firmware source snapshots define base/shoulder/elbow ranges; one variant adds a coupled shoulder/elbow clearance condition | Deployed limits and mechanical stops are unconfirmed | Identify flashed firmware, confirm mechanical boundaries, and record supervised limit tests |
| Python bridge `/pose` guard | Newer `t2_sim.py` source checks finite integer commands, parsed joint ranges, and the shoulder/elbow clearance condition before forwarding | Source-level behaviour; no complete regression-test record or hardware acceptance record is included | Automated tests for valid/invalid values, parser failures, and confirmation of the ESP32 response |
| Browser preview | CAD rendering and pose preview/approval flow present in `sim.js` | Visual preview only; no collision checking; preview limits remain wider than the restrictive firmware source | Make preview consume the same configuration as bridge/firmware, then test matching accept/reject outcomes |
| Rail encoder and homing | Phase 3 report records encoder acquisition and homing; later source uses a homed reference | Repeatability and absolute scale are not established | Repeated homing cycles with raw counts and measured datum variation |
| Rail target positioning | Later firmware snapshots contain `/goto`, target-count conversion, tolerance, and stall monitoring | Millimetre accuracy and consistent full-stroke completion are not established; scan/return extension was observed to be inconsistent | Ruler-referenced forward/reverse runs with target counts, measured distance, completion state, and stop reason |
| Rail calibration | Source variants use 7,131 or 7,537 counts for an assumed 850 mm stroke; Phase 2 records an earlier 3.95 counts/mm estimate | No single accepted calibration is established | Identify deployed sketch and measure raw encoder counts over known travel in both directions |
| Servo feedback | Firmware and preview track commanded servo angles | No independent measured joint-position feedback is documented | Add calibrated joint sensors or make claims explicitly about commanded setpoints |
| Gripper TCP | Gripper is an auxiliary actuator; analytical endpoint excludes fingertip offset | TCP calibration not established | Measure and document the gripper tool centre point |
| Collision checking | Reviewed browser preview explicitly states that collision checking is absent | Not implemented in reviewed preview | Add geometric collision checks and validate against the physical mechanism |
| Vision | Camera-to-laptop pipeline is proposed in the final poster | Sensor identity and image stream not verified in the project report | Verified image stream plus detection/localisation metrics |
| Integrated pick-and-place | Intended application and kinematic workflow are documented | End-to-end repeatable physical demonstration is not established | Continuous demonstration and trial log showing planning, execution, successful grasp, and placement |

## Interpretation

- **Numerically verified** means checked in a mathematical model or software test.
- **Implemented in source** means a feature appears in a reviewed source snapshot; deployment is not implied.
- **Bench-tested** means a subsystem was exercised under controlled conditions.
- **Hardware-validated** requires recorded measurements and stated pass criteria.
- **Not established** means the available evidence does not support a stronger claim.

A valid IK candidate is not proof that the rail reached the target. A rail encoder reading is not absolute unless the reference state is valid. Servo commands are not measured shaft positions.

## Minimum test record

For any future physical acceptance test, record:

1. Test ID, date, hardware revision, and exact firmware/software version.
2. Initial state, reference datum, and test setup.
3. Commanded target and acceptance tolerance.
4. Measured response and instrumentation used.
5. Pass/fail result and observed failure mode.
6. Raw log, plot, photograph, or continuous video.
7. Limitations or deviations from the procedure.
