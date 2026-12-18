# Software and Firmware Compatibility

## Review scope

This document compares the later local bridge and browser preview snapshots available in the project files, including `t2_sim(2).py` and `sim(1).js` dated 15 December 2026, with the firmware variants described in [Technical Baseline](TECHNICAL_BASELINE.md).

The files are not a matched release by default. The exact sketch flashed on the physical ESP32 remains unconfirmed.

## 1. Runtime layout

The later sim-first package uses:

| File | Role |
|---|---|
| `t2_sim.py` | Local Python HTTP server and request bridge |
| `yarab.ino` | Source file from which the bridge extracts the embedded ESP32 dashboard HTML and joint configuration |
| `sim.js` | Browser-side CAD renderer, pose preview, and approval interception |
| `cad.json` | Exported CAD mesh and assembly data |

The bridge listens on `127.0.0.1:8000` and proxies supported requests to the ESP32 access point at `192.168.4.1`. Its recognised API paths include `/status`, `/fk`, `/ik`, `/pose`, `/motor`, `/goto`, and `/keepalive`.

The Phase 3 Tkinter application is an earlier interface architecture. It should not be described as the user interface for this later browser-based snapshot.

## 2. Firmware file dependency

The reviewed bridge reads `yarab.ino` from the same directory. It extracts the embedded page from the sketch's `R"HTML(... )HTML"` block and parses these identifiers:

- `BASE_MIN`, `BASE_MAX`
- `SHOULDER_MIN`, `SHOULDER_MAX`
- `ELBOW_MIN`, `ELBOW_MAX`
- `REST_BASE_DEG`, `REST_SHOULDER_DEG`, `REST_ELBOW_DEG`
- The shoulder/elbow clearance expression matching `shoulderDeg >= value && elbowDeg > value`

The bridge also reads `yarab.ino` at module import. If the file is absent, the Python process can fail before the server starts, including in `--demo` mode. If required constants or the embedded HTML block are absent, the dashboard page-generation request can fail. Demo mode therefore does not remove the local sketch-file dependency.

A sketch named `T2_Simulation_Motor_Recovery.ino` or `T2_Robotic_Arm_ShoulderMin95.ino` is not automatically compatible by filename. The bridge expects the local file `yarab.ino`; the file must be the intended paired source and contain the symbols and embedded page that the bridge parses.

## 3. Bridge-side command validation in the newer Python snapshot

The 15 December bridge snapshot adds checks at the `/pose` boundary before forwarding a joint command to the ESP32:

1. Reads each joint's minimum and maximum from `yarab.ino`.
2. Requires all three joint query parameters.
3. Rejects non-finite values and values that are not whole degrees.
4. Rejects values outside the parsed per-joint limits.
5. Parses and enforces the shoulder/elbow clearance condition.
6. Rebuilds the forwarded request from the validated integer values.

The bridge returns HTTP 422 for out-of-range or clearance-invalid poses and HTTP 400 for malformed commands or parsing failures. This is a useful additional command guard; it does not replace the firmware checks.

The same snapshot serialises ordinary ESP32 requests with a lock, lets keepalive and rail STOP requests bypass that queue, and retries a failed network request once. These are source-level behaviours. The available project record does not include a regression-test log proving each case under load.

## 4. Browser preview is still out of sync

The reviewed `sim(1).js` snapshot contains its own fixed preview configuration:

- Base: 35–180°.
- Shoulder: 0–180°.
- Elbow: 0–125°.
- Initial displayed pose: 35° / 50° / 60°.

Although the Python bridge injects `T2_LIMITS`, `T2_START`, and `T2_CLEARANCE` into the served page, this JavaScript snapshot continues to use its own hard-coded `FW` and `START` values. It does not apply the parsed shoulder/elbow clearance condition before opening the approval prompt.

This creates two different behaviours:

- With the restrictive 95°-minimum firmware, a shoulder command of 50° is invalid even though the browser preview accepts it.
- When the bridge is paired with a source that contains the restrictive limits and clearance expression, the bridge rejects that request with HTTP 422 before forwarding it. If the bridge is bypassed or paired with a different sketch, the ESP32 remains the final command guard.

The preview can therefore show a pose that is not executable. This is a user-interface consistency defect, even though the bridge adds a second validation layer.

## 5. CAD preview is not measured joint feedback

The browser model distinguishes the encoder-derived rail reading from commanded servo angles. Its animation uses an assumed servo speed of 200 degrees/second; the CAD mounting yaw is described in the source as a visual estimate. Neither value is a measured calibration.

The reviewed preview explicitly states that collision checking is not implemented. A visually plausible animation does not prove mechanical clearance, trajectory safety, or physical tracking accuracy.

## 6. Demo mode

The bridge's `--demo` mode returns synthetic status data and simulates rail movement at an arbitrary 100 mm/s. It is useful for demonstrating the browser interaction without connecting to the motor, but it is not a physical model of the motor, encoder, homing switch, or robot dynamics.

It still requires the local `yarab.ino` file and the local browser assets.

## 7. Firmware variants

| Source snapshot | Base | Shoulder | Elbow | Rest pose | Encoder scale assumption |
|---|---:|---:|---:|---|---:|
| `T2_Final_Rail_Aware_FK_IK.ino` | 35–180° | 0–180° | 0–125° | 35/50/60° startup | 7,537 / 850 = 8.8671 counts/mm |
| `T2_Robotic_Arm_Trajectory_RailFix.ino` | 35–180° | 85–180° | 0–88° | 110/180/30° | 7,131 / 850 = 8.3894 counts/mm |
| `T2_Robotic_Arm_ShoulderMin95.ino` | 35–180° | 95–180° | 0–88° | 110/180/30° | 7,131 / 850 = 8.3894 counts/mm |

The 95°-minimum source rejects poses where shoulder is at or above 171° and elbow exceeds 30°. These source variants disagree on joint limits and rail conversion. None is identified as the deployed build.

## 8. Matched-release requirements

Before describing the package as runnable or publishing a release:

1. Identify the exact sketch flashed to the physical ESP32 and preserve that file unchanged.
2. Choose one canonical local firmware filename or make the bridge accept an explicit firmware path.
3. Make the browser preview consume the bridge-injected limits, rest pose, and clearance rule instead of maintaining separate constants.
4. Check invalid poses in the preview, bridge, and firmware, and test that each layer reports the same reason.
5. Verify `--demo` works without a physical firmware file, or document and test the current dependency.
6. Keep `t2_sim.py`, `yarab.ino`, `sim.js`, and `cad.json` together as a versioned matched package.
7. Recalibrate the rail against measured forward and reverse travel before publishing a millimetre-accuracy claim.
8. Label synthetic demo motion, CAD animation, encoder feedback, commanded servo values, and physical motion separately.

## Current conclusion

The newer bridge improves command validation and request scheduling, but the browser preview remains configured for a wider joint envelope. The package is not yet a self-contained, verified release, and the currently deployed firmware and accepted rail calibration remain unconfirmed.
