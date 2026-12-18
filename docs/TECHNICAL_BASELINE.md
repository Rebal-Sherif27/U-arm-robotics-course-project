# Technical Baseline and Configuration History

This document separates report-era values from later source variants. It does not declare one of the uploaded firmware files to be the deployed hardware baseline: the exact sketch flashed on the submitted ESP32 has not been identified.

## 1. Kinematic configuration

The positioning mechanism has four degrees of freedom:

`q = [d_{rail}, q_{base}, q_{shoulder}, q_{elbow}]`

The rail is prismatic; base, shoulder, and elbow are revolute. The elbow servo drives a four-bar linkage, so the servo command angle is not the same as the equivalent forearm angle. The gripper opens and closes independently.

The analytical model reports the wrist point. The gripper fingertip/tool-centre-point offset is excluded from the documented model.

## 2. Geometry used by the analytical model

The Phase 2 model dimensions retained by the later kinematics and firmware excerpts are:

| Parameter | Value | Meaning |
|---|---:|---|
| `l0` | 10.0 mm | Base-axis offset |
| `h1` | 129.0 mm | Base-to-shoulder vertical offset |
| `l1` | 30.2 mm | Horizontal shoulder offset |
| `l2` | 160.0 mm | Upper-arm link |
| `l3` | 160.0 mm | Forearm link |
| `l31` | 47.8 mm | Inner four-bar crank |
| `l3o` | 60.0 mm | Outer four-bar crank |
| `l4` | 160.0 mm | Rear parallel link |
| `l5`, `d5` | 0.0 mm | Wrist endpoint convention; gripper offset excluded |

These are model dimensions. The repository does not include a final as-built measurement report proving every value against the submitted mechanism.

## 3. Historical report configurations

### Phase 2 report — 30 October 2026

The report lists an ESP32-WROOM-32U, three MG995 arm servos, an SG90 gripper servo, a 12 V 25GA370 DC gear motor with incremental encoder, an L298N motor driver, and an XL4016 buck converter for the servo supply.

| Function | Phase 2 report value |
|---|---|
| Encoder A/B | GPIO 32 / GPIO 33 |
| Motor direction inputs | GPIO 25 / GPIO 23 |
| Base servo | GPIO 4 |
| Tilt 1 servo | GPIO 17 |
| Tilt 2 servo | GPIO 2 |
| Gripper servo | GPIO 19 |

The report recorded preliminary rail endpoint counts of +940 and −2711, a span of about 3,651 counts. It estimated 925 mm of usable travel and approximately 3.95 counts/mm. These are historical estimates, not the later rail conversion constants.

### Phase 3 report — 1 December 2026

The Phase 3 report documents analytical FK/IK, a 3×4 translational Jacobian, singularity analysis, a 28,000-sample software workspace survey, a simplified static gravity-torque estimate, and quintic MoveJ/MoveL trajectory analysis.

The report's interface and pin-map description differs from Phase 2. It lists a Python Tkinter GUI, an ESP32 web interface, servo GPIOs 5/2/4, encoder GPIOs 32/33, and a home input on GPIO 19. It records manual rail-coordinate entry because the encoder scale was not sufficiently confirmed for absolute positioning in that revision.

Reported numerical checks include a Jacobian finite-difference comparison of 3.4 × 10⁻⁷ and a maximum FK-to-IK round-trip joint error of 8.5 × 10⁻¹⁴. These figures describe software tests from the report, not physical tracking accuracy.

## 4. Later firmware source variants

The project files contain multiple sketches with different limits and rail conversions. The following table is a source comparison, not a statement about which firmware is flashed.

| Source snapshot | Base range | Shoulder range | Elbow range | Rest / startup | Rail conversion in source |
|---|---:|---:|---:|---|---:|
| `T2_Final_Rail_Aware_FK_IK.ino` | 35–180° | 0–180° | 0–125° | 35/50/60° startup | 7,537 counts / 850 mm = 8.8671 counts/mm |
| `T2_Robotic_Arm_Trajectory_RailFix.ino` | 35–180° | 85–180° | 0–88° | 110/180/30° | 7,131 counts / 850 mm = 8.3894 counts/mm |
| `T2_Robotic_Arm_ShoulderMin95.ino` | 35–180° | 95–180° | 0–88° | 110/180/30° | 7,131 counts / 850 mm = 8.3894 counts/mm |

The 95°-minimum variant enforces a coupled clearance condition: when shoulder is at or above 171°, elbow must be no greater than 30°. Its source comments describe the 850 mm travel as an assumption that still requires checking against a measured physical stroke.

The December project handoff also identified a `T2_Simulation_Motor_Recovery.ino` candidate in a v2 simulation package with the same restrictive shoulder/elbow envelope and rest pose. That candidate is not committed in this repository and is not evidence of the deployed firmware.

## 5. Pin map in the 95°-minimum source

The `T2_Robotic_Arm_ShoulderMin95.ino` snapshot assigns:

| Function | Source value |
|---|---|
| PCA9685 I²C SDA / SCL | GPIO 2 / GPIO 32 |
| Base / elbow / shoulder PCA channels | 0 / 2 / 8 |
| L298N motor direction inputs | GPIO 27 / GPIO 14 |
| Encoder A / B | GPIO 33 / GPIO 25 |
| Home switch | GPIO 22 |

This pin map conflicts with the Phase 2 and Phase 3 report-era maps. Confirm the actual harness and the deployed sketch before using any table here as a wiring instruction.

## 6. Rail coordinate and calibration discrepancies

The later rail-aware sketches use a world-coordinate convention:

`d_{world} = 55 	ext{mm} + x_{carriage}`

The 55 mm term is a base-radius/world-coordinate offset. It is not additional physical carriage travel. The later source files assume 850 mm of physical rail travel, giving a world-coordinate range of 55–905 mm.

Their encoder conversions disagree:

- 7,131 counts / 850 mm = **8.3894 counts/mm**.
- 7,537 counts / 850 mm = **8.8671 counts/mm**.
- Phase 2's earlier estimate: approximately **3.95 counts/mm** over an estimated 925 mm.

The restrictive 95° source records raw endpoints of −27 counts at home and −7,158 at the far end. It uses A-channel CHANGE decoding, a 16-count target tolerance, and encoder-stall detection. Its far-end protection is an encoder-based software limit; the source notes no far-end physical limit switch.

A constant in firmware is not itself a calibration result. The accepted scale, usable stroke, direction, and repeatability require ruler-referenced measurements in both directions.

## 7. Later rail-target command

The later rail-aware source variants include a `/goto` handler. At source level, it requires a valid homed state, checks the requested world coordinate, converts the target into encoder counts, and monitors target error and encoder activity.

This establishes that target-count positioning was implemented in those source snapshots. It does not establish millimetre accuracy, successful full-stroke travel, or repeated scan/return completion on the submitted hardware.

## 8. Software and coordinate conventions

- Servo values are commanded setpoints; no independent servo potentiometer or encoder feedback is documented.
- Rail position is encoder-derived only after the controller has established a valid reference.
- CAD display offsets must remain separate from actuator command mappings.
- The digital twin's wrist endpoint is not the gripper fingertip TCP.
- Software limits are not proof of mechanical limits.
- Mathematical reachability does not prove collision-free or mechanically safe motion.

## 9. Deployed configuration status

The exact firmware file and compiled binary uploaded to the physical ESP32 are not identified in the GitHub archive. The local bridge snapshot expects a file named `yarab.ino`; the existence of other sketches with similar endpoints does not make them interchangeable.

A previous source comparison recorded that the `yarab.ino` copy paired with the simulator did not contain the `REST_*` constants and clearance expression expected by the newer bridge. The sketch itself is not committed here, so that observation cannot be independently rechecked from this repository.

Until the upload record or an explicit hardware confirmation identifies the deployed sketch, treat the live joint limits, pin map, rest pose, and rail calibration as **unconfirmed**.
