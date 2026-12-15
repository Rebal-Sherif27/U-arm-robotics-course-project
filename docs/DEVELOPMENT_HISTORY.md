# Development Timeline and Debugging History

This is a reconstructed engineering timeline based on the available project reports, uploaded source snapshots, and development records. It is not a timestamp-complete lab notebook. Dates are included only where supported; otherwise stages are used.

## Stage 1 — Mechanical concept and component planning

The project began as a robotic arm mounted on a motorised linear rail. The rail was intended to expand the arm's working envelope and allow the arm to service multiple positions along a longer workspace.

Early work included selecting the 25GA370 geared DC motor for rail motion, designing the rail carriage and belt-driven transmission, planning the ESP32 controller, integrating servo actuation for the base/shoulder/elbow/gripper, and developing a CAD model.

**Engineering lesson:** Freeze mechanical interface dimensions and produce a complete BOM before ordering. Explicitly identify screw, nut, washer, spacer, pulley bore, belt width, and motor-bracket requirements. Include quantities and fastener standards, not just part names.

## Stage 2 — Mechanical assembly and fit issues

Assembly raised practical fit questions: M4 versus M5 fasteners, missing nuts despite washers being available, the need for an additional 3 mm spacer, matching the GT2 pulley bore and belt width, and fitting the carriage/idler hardware to the V-slot profile.

**Engineering lesson:** Create a fastener schedule and verify every connection against CAD before final assembly. Keep labelled M3/M4/M5 fasteners, washers, spacers, and T-nuts. Do not assume a washer kit includes matching nuts.

## Stage 3 — Electrical bring-up and power distribution

The system integrated an ESP32, DC rail motor, motor driver, servos, encoder, and a separate servo supply. Power distribution was a key concern because servo current transients can cause voltage dips and controller instability.

Topics investigated included separating motor and servo power, using a buck converter rather than feeding servos directly from 12 V, common grounding, motor stall current, a PCA9685 servo controller, and wiring/connectors on moving parts.

**Engineering lesson:** Draw the power tree before wiring. For every load, record nominal voltage, expected current, stall/peak current, supply source, protection, and ground path. Never select a motor driver based only on nominal voltage or no-load current.

The final as-built wiring and exact component ratings still need to be verified against the submitted hardware before early design discussions are treated as the final electrical specification.

## Stage 4 — ESP32 programming and communication

The ESP32 became the interface between the laptop application and physical actuators. Development included servo commands, rail motor control, encoder acquisition, status reporting, and Wi-Fi communication.

An upload issue was encountered: Failed to connect to ESP32: Wrong boot mode detected (0x13)! The chip needs to be in download mode. The board sometimes required the BOOT button during upload despite earlier uploads working without manual intervention.

**Engineering lesson:** Record the exact board, USB-UART interface, boot/reset wiring, selected board profile, and upload procedure. A previously successful upload does not prove the board will always enter download mode automatically.

## Stage 5 — Rail encoder and travel calibration

The rail axis required a relationship between encoder counts and physical carriage travel. The project explored measuring encoder counts while moving the carriage and using the home switch/reference to establish a known coordinate.

Later software used encoder-derived rail position and a homed/reference state. Project history also records that position could be retained across an application restart when firmware continued to report a valid reference.

**Engineering lesson:** Encoder counts are relative. Define home datum, direction, scale, usable stroke, and what invalidates the reference. Validate the scale with measured physical distance over as much of the usable travel as can be tested safely. Record forward and reverse results to expose backlash, missed counts, and direction-dependent behaviour.

## Stage 6 — Kinematics and four-bar linkage modelling

The arm required more than a simple two-link planar model because the elbow uses a four-bar linkage. The elbow servo angle and equivalent forearm orientation are different quantities.

The project developed forward and inverse kinematics, incorporated four-bar geometry, and used the rail coordinate as an additional positioning variable.

**Engineering lesson:** Keep actuator coordinates, linkage joint coordinates, and Cartesian model coordinates explicitly separate. Unit tests should cover four-bar closure, FK/IK round trips, joint boundaries, and branch continuity.

## Stage 7 — CAD digital twin alignment

A major calibration effort compared physical reference poses with the CAD simulation. The base orientation required a distinct CAD offset. The project discussion established a physical-to-simulation correspondence around the 110° physical base command and the 180° simulation reference. The simulation resting pose was subsequently set to 95°.

Shoulder and elbow CAD mappings also required attention to the difference between physical command direction and model angle direction.

**Engineering lesson:** Do not tune all joints simultaneously. Calibrate one axis at a time using named reference poses, then verify the complete arm at several configurations. A visual match at one pose is not sufficient evidence of a correct coordinate transform.

## Stage 8 — Joint limits and coupled clearance constraints

The active control system used software ranges for base, shoulder, and elbow, together with a coupled clearance rule: when shoulder is at or above 171°, elbow must be at or below 30°.

A prior interface allowed some invalid combinations to be requested, after which firmware rejected them. This created confusing behaviour: the UI appeared to permit a pose that the controller would not accept.

**Engineering lesson:** Encode coupled constraints in controls, IK candidate filtering, trajectory validation, and the final command bridge. Firmware rejection is an important final guard, but it should not be the first place the operator discovers an invalid pose.

## Stage 9 — Trajectory execution and sweep behaviour

The project added trajectory and workspace-sweep functionality. During testing, trajectories stopped when an intermediate command violated the ESP32 shoulder/elbow clearance rule. Sweep execution also experienced pauses/stops, and the elbow was reported as compromised after versions V21/V22 used problematic elbow behaviour.

The exact mechanical root cause was not established by instrumented measurements in the available records. This entry records the reported symptom; the available records do not establish a definitive mechanical root cause.

**Engineering lesson:** Validate every sample in the complete motion path before starting. Use conservative, physically demonstrated poses for sweeps. Do not use a theoretical endpoint or software limit as an assumed safe operating pose. Keep the stop control accessible and supervise physical movement.

## Stage 10 — IK execution and rail completion

The IK solver could produce a valid joint/rail candidate, but physical execution sometimes stopped because the rail did not reach the target encoder coordinate. Screenshots showed rail-position errors after stopping short. The arm consequently did not reach the fully extended configuration represented by the IK solution.

The final user assessment was that inverse kinematics was generally working, while the scan/return sequence did not consistently extend the rail fully.

**Engineering lesson:** Separate solver validity from actuator completion. Record target and measured rail coordinates, position error, timeout, motor state, and stop reason. Do not apply the solved joint pose if the required rail coordinate has not been reached.

## Stage 11 — Final submitted state

The project was submitted. The decision was made not to make further physical changes to the robot. Documentation and portfolio preparation can continue from the archived final state.

The final known limitation to disclose is inconsistent full rail extension during the scan/return sequence. Do not describe a fully validated autonomous scan cycle unless separate evidence proves that claim.

## Later software revisions

Later uploaded firmware and simulator files introduced different joint ranges, rest poses, encoder spans, and a rail target-count command. The variants are compared in [Software Compatibility](SOFTWARE_COMPATIBILITY.md). They should not be treated as a single deployed baseline until the exact sketch flashed on the controller is identified. The browser preview also retains hard-coded ranges in the reviewed snapshot, so the displayed approval state may not match a more restrictive firmware configuration.

## How to use this timeline

When source files, test videos, or logs are added, attach them to the relevant stage and update the entry with date/revision, exact configuration, observed symptom, hypothesis, change made, test procedure and measured result, and whether the change was accepted, reverted, or left unresolved.

As primary evidence becomes available, attach it to the relevant stage and turn this summary into a traceable engineering log.
