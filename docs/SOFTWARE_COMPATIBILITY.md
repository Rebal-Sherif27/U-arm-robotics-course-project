# Software and Firmware Compatibility

## Purpose

T2 evolved through several firmware and operator-interface revisions. The uploaded files do not form one self-evidently matched release. This note records the specific compatibility problems found when comparing the later local Python bridge, browser simulation, and the firmware source variants available in the project files.

**The exact firmware flashed on the physical ESP32 is not established by the available records.** This page must not be read as identifying the deployed build.

## 1. Local bridge assumptions

The reviewed `t2_sim.py` snapshot reads a local firmware source file named `yarab.ino` and parses its HTML page and configuration. The bridge expects identifiers for:

- `BASE_MIN` and `BASE_MAX`
- `SHOULDER_MIN` and `SHOULDER_MAX`
- `ELBOW_MIN` and `ELBOW_MAX`
- `REST_BASE_DEG`, `REST_SHOULDER_DEG`, and `REST_ELBOW_DEG`
- A recognisable shoulder/elbow clearance expression

It injects the extracted values into the browser page as `T2_LIMITS`, `T2_START`, and `T2_CLEARANCE`. An older sketch without the rest-pose constants or a parseable clearance expression is not compatible with this dynamic parsing path.

A further implementation detail: the script reads `yarab.ino` at module import. Its demo mode therefore still depends on the firmware file being present. This is a packaging dependency, not proof of hardware connectivity.

## 2. Browser preview mismatch

The reviewed `sim.js` snapshot contains its own fixed preview configuration:

- Base: 35–180°.
- Shoulder: 0–180°.
- Elbow: 0–125°.
- Initial displayed pose: 35° / 50° / 60°.

Those constants are independent of the bridge-injected configuration in the reviewed file. The preview also does not apply the bridge-injected shoulder/elbow clearance rule before showing the approval action.

This is a concrete mismatch with the 95°-minimum firmware source: a pose with shoulder 50° and elbow 60° passes the browser preview's broader ranges but violates that firmware's shoulder minimum. The same preview limits also exceed its elbow maximum of 88°. The ESP32's own checks remain the final command guard, but the visual approval preview is misleading when the paired files are mismatched.

## 3. Firmware source variants inspected

| Source file | Base | Shoulder | Elbow | Rest / startup | Rail span and assumed travel |
|---|---:|---:|---:|---|---|
| `T2_Final_Rail_Aware_FK_IK.ino` | 35–180° | 0–180° | 0–125° | 35/50/60° startup | 7,537 counts / 850 mm |
| `T2_Robotic_Arm_ShoulderMin95.ino` | 35–180° | 95–180° | 0–88° | 110/180/30° rest | 7,131 counts / 850 mm |

The 95°-minimum variant includes the coupled rule: when shoulder is at or above 171°, elbow must not exceed 30°. The source comments explicitly say the 850 mm usable stroke assumption and calculated scale need physical revalidation.

The Phase 3 report is an earlier dated record. It specifies base 35–180°, shoulder 0–100°, elbow 0–125°, and says encoder counts/mm and absolute rail positioning were not sufficiently calibrated in that revision. These descriptions refer to different points in development.

## 4. Rail conversion differences

- 7,131 / 850 = **8.3894 counts/mm**.
- 7,537 / 850 = **8.8671 counts/mm**.
- The Phase 2 report's older preliminary estimate was approximately **3.95 counts/mm** over an estimated 925 mm stroke.

The 55 mm base-radius/world-coordinate offset in the later sketches is separate from the physical carriage stroke. The presence of a conversion constant in firmware is not proof that it is calibrated against a measured physical distance.

## 5. What the later firmware source implements

The two inspected rail-aware firmware variants contain a `/goto` handler that requires homing, converts a requested world-coordinate position into an encoder target, moves in the appropriate direction, checks a configured count tolerance, and uses encoder-stall detection to stop an unsuccessful move.

That establishes a later source-level target-count positioning implementation. It does **not** establish:
- Which of the variants is flashed.
- Which counts/mm calibration was finally accepted.
- That the carriage reaches the requested position accurately.
- That repeated full-stroke or scan/return tests passed.

## 6. Required matched-release checks

Before publishing a runnable release:

1. Identify and retain the exact source sketch used for the final ESP32 upload.
2. Keep that sketch with the matching bridge, `sim.js`, and `cad.json`.
3. Have the preview read the same joint limits, rest pose and coupled clearance rule as the bridge and firmware.
4. Test invalid poses at three layers: preview, bridge, and ESP32.
5. Recalibrate the rail using ruler-measured forward and reverse travel, recording raw counts and reference position.
6. Run demo mode without requiring physical firmware files, or document the firmware-source dependency clearly.
7. Clearly label simulated motion separately from hardware motion.

## Source files reviewed

- `t2_sim.py` — local Python bridge and firmware parsing.
- `sim.js` — browser CAD preview and command interception.
- `T2_Final_Rail_Aware_FK_IK.ino` — earlier rail-aware controller source.
- `T2_Robotic_Arm_ShoulderMin95.ino` — restrictive joint-range controller source.
- T2 Phase 3 Technical Report, dated 1 December 2026.
