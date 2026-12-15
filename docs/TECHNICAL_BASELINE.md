# Technical Baseline

This document consolidates the supplied Phase 2 progress report and software excerpts. It deliberately preserves unresolved discrepancies instead of silently choosing one set of values.

## 1. Hardware described in the Phase 2 report

| Subsystem | Historical configuration |
|---|---|
| Controller | ESP32-WROOM-32U development board |
| Main joints | Three MG995 servos |
| Gripper | SG90 servo |
| Rail motor | 12 V 25GA370 DC gear motor with incremental encoder |
| Motor driver | L298N |
| Servo supply | XL4016 buck converter |
| Encoder A/B | GPIO 32 / GPIO 33 |
| Motor direction inputs | GPIO 25 / GPIO 23 |
| Servo GPIOs | Base 4; tilt 1 17; tilt 2 2; gripper 19 |

These values are transcribed from the historical report; they are not asserted to be the latest live firmware configuration. Verify the current wiring and firmware before changing hardware. The report notes GPIO 2 is an ESP32 strapping pin.

## 2. Rail and encoder measurements

The report recorded preliminary endpoint readings of +940 and -2711 counts, a span of about 3651 counts. It estimated 925 mm usable travel and approximately 3.95 counts/mm (about 0.25 mm/count). These are preliminary historical values, not the current calibration. Replace them with a ruler-based measurement and controlled encoder test.

A raw encoder count is not automatically an absolute carriage position. Position must be tied to a valid reference or a validated restoration method. Record home datum, sign convention, usable travel, and counts/mm together.

## 3. Analytical geometry in supplied kinematics.py

| Parameter | Value | Meaning |
|---|---:|---|
| l0 | 10.0 mm | Base-axis offset |
| h1 | 129.0 mm | Base-to-shoulder vertical offset |
| l1 | 30.2 mm | Horizontal shoulder offset |
| l2 | 160.0 mm | Upper arm link |
| l3 | 160.0 mm | Forearm link |
| l31 | 47.8 mm | Inner four-bar crank |
| l3o | 60.0 mm | Outer four-bar crank |
| l4 | 160.0 mm | Rear parallel link |
| l5, d5 | 0.0 mm | Wrist endpoint convention; gripper offset excluded |

The forward-kinematics function converts the elbow servo angle to an equivalent forearm angle through four-bar closure, then calculates the wrist position including rail displacement. The inverse-kinematics function solves base, shoulder, and elbow servo angles for a fixed rail position and checks geometric reachability and optional software limits.

## 4. Joint-limit discrepancy

The supplied kinematics.py declares base 35–180 degrees, shoulder 0–100 degrees, and elbow 0–125 degrees. The Phase 2 report documents historical firmware limits of base 0–180 degrees, tilt 1 0–112 degrees, and tilt 2 0–73 degrees. Neither set should be assumed to represent the latest calibrated hardware limits. Reconcile against current firmware and physical stops before commanding motion.

## 5. Software components identified in supplied excerpts

### Tkinter control dashboard
The supplied desktop dashboard connects to the ESP32 at 192.168.4.1, polls /status, sends joint commands through /pose, sends rail jog commands through /motor, and performs local FK and fixed-rail IK. It imports limits from kinematics.py, so the limit discrepancy above applies to this dashboard excerpt.

### Offline CAD Cartesian planner
The supplied planner describes itself as offline and does not send actuator commands. It maps CAD coordinates to world coordinates, solves passive linkage closure and Cartesian IK using SciPy least_squares, and generates sampled MoveJ or MoveL trajectories with quintic time scaling. It checks linkage closure, endpoint residual, line deviation, and discontinuous branch changes.

The excerpt uses a provisional 891 mm rail travel and a 215 mm CAD home offset. These are CAD-planner datums, not confirmed firmware travel limits. It identifies the distal platform pivot as a provisional wrist point, not a calibrated tool centre point (TCP).

## 6. Coordinate and calibration records required

Maintain explicit records for rail home and direction, rail axis relative to the base, base/shoulder/elbow command conventions, wrist versus gripper TCP, CAD-to-world axes and translation, and units. Keep CAD display offsets separate from actuator command mappings.

## 7. Safety and validation caveats

- Software limits are not necessarily mechanical limits.
- Servo values are commanded setpoints, not measured joint feedback.
- Encoder feedback applies to the rail axis only.
- A Wi-Fi STOP is not a hardwired emergency stop.
- The supplied offline planner excerpt does not establish collision checking.
- Mathematical reachability does not prove collision-free or safe physical motion.
- Do not claim accuracy or repeatability without recorded repeated hardware trials.

## 8. Source basis

- Robotics Graduation Project – Phase 2 Progress Report, 30 October 2026.
- Supplied excerpts of kinematics.py, the Tkinter dashboard, and the offline CAD planner.
- Current firmware, CAD calibration package, and physical test records remain to be committed as canonical sources.
