# Development Roadmap and Verification Plan

## Status convention
- Documented: described in a supplied report or source excerpt.
- Implemented in prototype: code or hardware implementation is evidenced, but full validation is not implied.
- Numerically checked: checked in software or simulation.
- Hardware validation pending: requires a recorded physical test.
- Open: unresolved or not evidenced by the available sources.

## Evidence-based status snapshot

| Workstream | Current evidence | Next proof required |
|---|---|---|
| Mechanical arm and rail | Phase 2 report and assembly photos | Photograph current assembly and record revisions |
| Servo control | Historical report describes individual PWM tests | Verify current wiring, limits, and safe range |
| Rail encoder | Historical manual encoder acquisition test | Recalibrate using measured physical travel |
| Powered rail motion | Historical report says forward worked and reverse was unreliable | Re-test both directions at low speed |
| Homing and travel limits | Listed as pending in historical report | Verify current firmware and physical reference method |
| Position retention | Historical report lists NVS storage as future work | Power-cycle and manual-movement tests before claiming persistence |
| Four-bar FK/IK | Supplied Python implementation | Reconcile conventions and compare with measured poses |
| ESP32 FK/IK | C++ appendix in historical report | Compile and test on hardware |
| CAD digital twin | Supplied offline CAD planner excerpt | Calibrate against multiple physical reference poses |
| Collision checking | Not evidenced in supplied planner excerpt | Implement and validate before making safety claims |
| Integrated pick-and-place | Intended application in report | Record an end-to-end physical demonstration |

## Work packages

### WP1 — Freeze the canonical baseline
Record exact ESP32 board, firmware revision, pin map, servo models, motor driver, power rails, encoder wiring, and current dashboard limits. Preserve known-working firmware and make future changes on a separate branch with explicit approval.

**Exit evidence:** dated wiring diagram, firmware commit, pin map, and live status snapshot.

### WP2 — Verify rail motion and position reference
Test forward and reverse at low speed. Confirm motor direction and encoder sign. Measure usable travel physically, recalculate counts/mm, and verify stop behaviour, Wi-Fi-loss behaviour, reboot behaviour, and position after manual carriage movement.

**Exit evidence:** endpoint counts, measured distance, scale calculation, repeated trials, and limitations.

### WP3 — Reconcile kinematics and joint conventions
Measure link lengths and pivot offsets. Confirm the physical four-bar branch. Map firmware commands to analytical angles. Compare FK against measured landmark positions, then test IK using safe, supervised poses.

**Exit evidence:** geometry table, convention diagram, calibration data, FK residuals, and documented IK tests.

### WP4 — Calibrate the digital twin
Define rail, base, shoulder, elbow, wrist, and tool frames. Calibrate CAD-to-world rotation and translation using physical reference poses. Keep visual CAD offsets separate from actuator mappings and record residual errors.

**Exit evidence:** calibration procedure, matched pose images, and quantitative residual table.

### WP5 — Validate planning
Test representative and boundary configurations, linkage closure, branch continuity, joint/rail constraints, endpoint error, sample jumps, velocity, and acceleration. Add collision checking before describing plans as collision-safe. Keep offline preview and physical execution distinct.

**Exit evidence:** reproducible tests, logs/plots, and hardware test protocol.

### WP6 — Demonstrate pick-and-place
Define a test object, pickup point, place point, and rail reference. Begin with slow, supervised movements. Verify grasp, release, and clearance. Repeat the task and record success rate, cycle time, and position deviation. Do not publish accuracy or repeatability claims without measured trials.

**Exit evidence:** continuous demonstration video, setup description, trial table, and known failure cases.

## Test record template
For every test, record test ID; date/operator; hardware revision; firmware/software commit; initial state; procedure; expected result; observed measurements; pass criteria; result (pass/fail/inconclusive); evidence files; and limitations.

## Portfolio evidence to collect
- Overall robot photographs from front, side, and top.
- Video of rail travel and independent arm articulation.
- Close-up of the four-bar linkage and gripper.
- Wiring and power architecture diagram.
- CAD assembly and coordinate-frame diagram.
- FK/IK workflow and workspace plot.
- Digital-twin calibration comparisons.
- Rail calibration and repeatability logs.
- End-to-end pick-and-place video when completed.
- Design iterations, failed approaches, and engineering decisions.

## Immediate next step
Consolidate the latest canonical firmware, CAD package, desktop dashboard, kinematics source, and physical calibration evidence into this repository. Update this roadmap from that current baseline rather than relying solely on the historical Phase 2 report.
