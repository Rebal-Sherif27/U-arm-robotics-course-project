# Development History

This timeline summarises the design and integration stages recorded in the project reports, source snapshots, and test discussions. It is a reconstructed history, not a timestamp-complete laboratory log. Where an exact date or measurement is unavailable, the event is described by stage rather than assigned a date.

## Stage 1 — Mechanical concept and component planning

The project began as a robotic arm mounted on a motorised linear rail. The rail extends the arm's working envelope and allows it to serve multiple positions along a longer workspace.

Early work covered the 25GA370 geared DC motor, belt-driven carriage, rail structure, ESP32 control, servo actuation for the base/shoulder/elbow/gripper, and the CAD mechanism.

**Lesson:** Freeze mechanical interface dimensions and prepare a complete bill of materials before ordering. Record fastener standards, quantities, spacers, pulley bores, belt dimensions, and motor-bracket requirements.

## Stage 2 — Mechanical assembly and fit

Assembly exposed practical fit issues, including M4/M5 fastener selection, missing nuts, spacer requirements, GT2 pulley and belt matching, and carriage/idler alignment with the rail profile.

**Lesson:** Verify each mechanical connection against CAD and use a fastener schedule. Do not assume a washer kit contains matching nuts.

## Stage 3 — Electrical bring-up and power distribution

The system integrated an ESP32, rail motor, motor driver, servos, encoder, and a separate servo supply. Servo current transients made power distribution and common grounding important.

The design work considered separating motor and servo supplies, using a buck converter for the servos, motor stall current, a PCA9685 servo controller, and routing connectors through the moving carriage.

**Lesson:** Draw the power tree before wiring. Record voltage, expected and stall current, supply source, protection, and grounding for every load.

The final as-built wiring and exact component ratings are not fully captured in the GitHub archive.

## Stage 4 — ESP32 programming and communication

The ESP32 became the interface between the operator application and the physical actuators. Development included servo commands, rail motor control, encoder acquisition, status reporting, and Wi-Fi communication.

An upload issue was encountered: `Failed to connect to ESP32: Wrong boot mode detected (0x13)! The chip needs to be in download mode.` The board sometimes required the BOOT button during upload.

**Lesson:** Record the selected board profile, USB-UART interface, boot/reset wiring, and upload procedure.

## Stage 5 — Rail encoder and travel reference

The rail axis required a relationship between encoder counts and physical carriage travel. The project used a home/reference input and encoder measurements to establish position.

Later firmware snapshots added encoder-derived rail coordinates and a target-count `/goto` routine. Those snapshots disagree on the raw encoder span and counts/mm conversion. The observed scan/return limitation remained unresolved in the final project record.

**Lesson:** Encoder counts are relative. Record the home datum, count direction, measured stroke, counts/mm, and conditions that invalidate the reference. Measure travel in both directions to expose backlash or missed counts.

## Stage 6 — Four-bar kinematics

A simple two-link model was insufficient because the elbow servo drives a four-bar linkage. The elbow command angle and effective forearm orientation are different quantities.

The project developed forward and inverse kinematics incorporating the linkage geometry and the rail coordinate.

**Lesson:** Keep actuator coordinates, linkage joint coordinates, and Cartesian model coordinates separate. Test linkage closure, FK/IK round trips, joint boundaries, and branch continuity.

## Stage 7 — CAD digital-twin alignment

The physical arm was compared with a CAD simulation using reference poses. Base orientation required a display/calibration offset; shoulder and elbow mappings also required attention to command direction and the four-bar conversion.

Later browser-preview source records a fixed mounting-yaw estimate and assumed servo animation speed. These are visualisation parameters, not measured calibration results.

**Lesson:** Calibrate one axis at a time with multiple named reference poses. A visual match at one pose does not establish a correct coordinate transform.

## Stage 8 — Joint limits and coupled clearance

Later firmware variants used different joint ranges. The restrictive shoulder variant sets a 95° minimum and 88° elbow maximum, with an additional rule requiring elbow no greater than 30° when shoulder is at or above 171°.

The browser preview retained a wider 0–180° shoulder and 0–125° elbow range. A pose can therefore appear acceptable in the preview even though the restrictive firmware rejects it.

**Lesson:** Use a single configuration source for the UI, inverse kinematics, trajectory validator, bridge, and firmware. Keep the final firmware check as an independent safety guard.

## Stage 9 — Trajectory and workspace-sweep behaviour

Trajectory and sweep functionality was developed around the kinematic model. The project record describes intermediate commands being rejected when they violated the shoulder/elbow clearance rule. Sweep execution also experienced interruptions.

The available records do not contain instrumented measurements that establish a definitive mechanical root cause for the reported elbow issue.

**Lesson:** Validate every sampled point in the complete trajectory before execution. Check joint ranges, coupled constraints, linkage closure, branch continuity, rail limits, velocity, and acceleration.

## Stage 10 — IK execution and rail completion

The inverse-kinematics workflow could produce a joint/rail candidate, but the physical rail sometimes stopped before reaching the requested encoder coordinate. The arm consequently did not reach the extended configuration represented by the solution.

**Lesson:** Separate solver validity from actuator completion. Record target and measured rail coordinates, position error, timeout, motor state, and stop reason. Do not treat a valid IK solution as proof of completed motion.

## Stage 11 — Submission and hardware freeze

The course project was submitted. The decision was made not to make further physical changes to this hardware revision.

Documentation, source archiving, and portfolio preparation can continue without modifying the submitted robot.

## Stage 12 — Sim-first bridge validation

A later Python bridge revision added validation at the `/pose` boundary. It reads joint ranges and a shoulder/elbow clearance expression from `yarab.ino`, rejects malformed or invalid commands, serialises ordinary ESP32 requests, and prioritises keepalive and STOP traffic.

The paired browser preview still uses its own hard-coded wider joint limits and does not apply the parsed clearance rule. This leaves a UI consistency defect, although the bridge provides an additional command guard when it is paired with the intended firmware source.

**Lesson:** Test the complete matched stack, not isolated files. A preview acceptance, bridge acceptance, and ESP32 acceptance should agree on the same joint configuration.

## Final project state

The prototype was submitted. The principal observed limitation is inconsistent completion of the intended rail extension during scan/return motion. Exact deployed firmware, the accepted rail calibration, and a complete reproducible software release are not established by the current GitHub archive.
