# Engineering Lessons Learned and Project Retrospective

This document records practical lessons from the T2 build, integration, calibration, and final testing process. It is intentionally candid: the purpose is to make the next robotics project faster, safer, and easier to debug—not to make every iteration look successful.

## 1. Establish one source of truth for every subsystem

During development, several different representations existed at the same time:

- Physical robot and its mechanical limits.
- ESP32 firmware limits and command-angle conventions.
- Analytical FK/IK model.
- CAD/digital-twin joint conventions and visual offsets.
- Laptop dashboard and trajectory/sweep logic.

A value that is correct in one representation is not automatically correct in another. For example, a base angle used to align the CAD model is not necessarily a physical servo offset. Similarly, a CAD reference pose must not silently change the ESP32 command range.

**Lesson:** Maintain a calibration/convention table for each axis. Record physical command angle, observed physical pose, model angle, CAD angle, sign, offset, valid range, and evidence. Keep display-only CAD offsets separate from actuator mappings.

## 2. Calibrate from physical reference poses—not intuition

The base calibration required repeated comparison between the physical robot and the digital twin. The final reference established in the project discussion was that the physical base at approximately 110° corresponded to the 180° base reference in the simulation, while the simulation's resting reference was later set to 95°.

This illustrates why a single number such as “zero” or “home” is ambiguous unless its coordinate frame is named.

**Lesson:** Define named reference poses before tuning:
- Physical mechanical/home pose.
- Firmware command reference.
- Analytical-model reference.
- CAD display/rest pose.

Use at least two or three well-separated reference poses to distinguish a constant offset from a sign or scale error. Do not infer a complete calibration from one matching pose.

## 3. Enforce joint constraints before commands are sent

A late-stage issue occurred when the interface allowed a pose to be requested even though the ESP32 rejected it under its shoulder/elbow clearance rule. The dashboard then appeared to offer a command that could not be executed.

**Lesson:** Constraints should be enforced at every layer:
1. Input controls should clamp or disable invalid values.
2. IK should reject candidates outside the configured joint and rail envelope.
3. Trajectory generation should validate every sampled point—not only the start and end.
4. The command bridge should perform a final validation before sending a pose.
5. Firmware remains the final authority and must reject invalid commands safely.

The interface should explain why a pose is unavailable and show the allowed range. Never rely on the operator to remember a clearance rule.

## 4. Mathematical reachability is not mechanical safety

The project exposed a critical distinction between a mathematically valid pose and a physically safe pose. A configuration with a high elbow-servo command appeared useful for maximum extension in the model, but the automatic sweep using that pose was later reported to damage or compromise the elbow mechanism.

The exact mechanical failure mechanism was not instrumented or conclusively diagnosed in the available records. The important fact is that the model's predicted extension did not establish physical safety.

**Lesson:**
- Do not use the edge of a software range as a routine operating point.
- Establish mechanical limits with low-speed, supervised tests and generous margins.
- Check linkage branch, singularities, interference, and actuator loading—not just endpoint geometry.
- A four-bar linkage's servo angle is not interchangeable with its equivalent forearm angle.
- A software clearance rule only protects against the specific interference it models; it is not a complete collision detector.
- Never label an unvalidated sweep “safe” or “maximum workspace.”

## 5. Validate trajectories as continuous paths

A valid start pose and a valid target pose do not guarantee that the path between them is valid. The project encountered rejected intermediate poses during trajectory execution because the shoulder/elbow clearance rule was violated at an intermediate command.

**Lesson:** Validate the entire trajectory before execution:
- Sample every point at the same resolution used by the controller.
- Check all joint limits and coupled constraints at every sample.
- Check four-bar closure and branch continuity.
- Check maximum joint step, velocity, and acceleration.
- Check rail limits and the complete rail path.
- Reject the complete trajectory before motion if any sample fails.

Do not discover an invalid intermediate point while the physical robot is already moving.

## 6. Separate rail positioning success from IK success

During final integration, the inverse-kinematics calculation could produce a candidate pose, but the physical rail sometimes stopped before reaching its requested encoder position. In that situation, the arm did not reach the fully extended configuration represented by the solved target.

The final project assessment was that IK was generally working, while rail travel/return behaviour remained the limiting issue. The scan did not consistently extend fully on its return leg. This is a more precise description than calling the entire IK system broken.

**Lesson:** Treat the motion as two independently verifiable stages:
1. Solve and validate the joint/rail target.
2. Move the rail and confirm the encoder reaches the requested coordinate within a defined tolerance.
3. Only then apply the corresponding arm pose, if that is the intended coordinated sequence.

Log target rail position, measured position, error, motor state, timeout, and stop reason. A successful IK solve is not proof of successful physical execution.

## 7. Design communication and polling around the motor watchdog

The laptop application, ESP32 dashboard, encoder polling, and keepalive requests all share a communication path. Excessive or competing requests can delay time-critical motor keepalives. A motor watchdog may then stop movement even though the target is valid.

**Lesson:**
- Identify the firmware watchdog timeout and design a heartbeat margin well below it.
- Give time-critical keepalive traffic priority over nonessential UI refreshes.
- Avoid multiple components polling the same status endpoint concurrently during motion.
- Use explicit motion states: idle, moving, settling, completed, cancelled, and faulted.
- On timeout or communication failure, stop motion and report the actual measured position.
- Test long moves and full rail traversals, not only short jogs.

The V22/V24 software iterations attempted to address request contention and IK rail completion. Those changes were statically checked, but the repository must not describe them as physically validated without a corresponding hardware test.

## 8. Test the full travel range in both directions

A rail can behave correctly over a short movement and still fail near an endpoint or on the return leg. The final scan observation was that the rail did not always extend to the full intended position when returning.

**Lesson:** A rail acceptance test should include:
- Short forward and reverse jogs.
- A partial-stroke move in each direction.
- A full-stroke move in each direction.
- A full out-and-back cycle.
- Repeated cycles from the same reference.
- Encoder target versus measured endpoint at every stop.
- Verification that the carriage does not drift, stall, or stop early.

Record the actual measured travel and repeatability. Do not assume the commanded travel equals physical travel.

## 9. Change one variable at a time and preserve known-good versions

Several calibration iterations became difficult to compare when base offsets, default poses, joint mappings, sweep poses, and motion logic were changed in close succession. Version naming alone is not enough unless the exact difference is recorded.

**Lesson:**
- Keep a known-good baseline before every experiment.
- Make one conceptual change per commit.
- Write the reason, expected effect, and validation method in the commit message.
- Maintain a short changelog for each version.
- Never overwrite the only working firmware or simulation package.
- Keep hardware firmware changes separate from CAD-only calibration changes.
- After a regression, revert to the last known-good revision instead of stacking speculative patches.

## 10. Treat the digital twin as a calibrated model, not ground truth

The digital twin was valuable for visualising poses and debugging geometry, but it depended on correct link dimensions, joint conventions, coordinate transforms, and offsets. A visually convincing match at one pose can hide an error elsewhere.

**Lesson:** Calibrate the model against multiple physical poses and report residual errors. Distinguish:
- Model prediction.
- Commanded servo setpoint.
- Encoder-measured rail position.
- Physically observed arm pose.

Do not describe servo positions as measured feedback when the servos have no independent position sensors.

## 11. Make fault messages actionable

Messages such as “no valid rail and joint solution” or “rail stopped before target” need enough diagnostic detail to guide the next action.

**Lesson:** For every failed motion, capture:
- Requested Cartesian target.
- Selected rail target.
- Solved base/shoulder/elbow values.
- Active joint and rail limits.
- Encoder position at start and stop.
- Position error and elapsed time.
- Firmware response and stop reason.
- Whether any joint command was actually applied.

A useful fault message should identify the failing subsystem and distinguish “IK has no solution” from “IK solved, but rail motion failed.”

## 12. Freeze the hardware after final acceptance

The project has been submitted and the decision was made not to continue physically adjusting the robot. That is a valid project boundary. Documentation and portfolio work can continue without risking the submitted hardware.

**Lesson:** Preserve the final submitted state:
- Archive the exact firmware and laptop application used.
- Record the final CAD files and calibration.
- Save photos and videos of the assembled robot.
- Mark later experimental versions as development-only.
- Do not silently replace the submitted baseline with an untested repair.

## 13. What should be done differently on the next robotics project

1. Write a system requirements and interface-control document before assembly.
2. Create a pin map, power budget, wiring diagram, and mechanical BOM before wiring.
3. Test each subsystem independently before integration.
4. Measure physical geometry and actuator ranges before building the kinematic model.
5. Establish coordinate frames and reference poses before CAD alignment.
6. Automate FK/IK unit tests and trajectory constraint tests.
7. Add a safe low-speed commissioning mode and a physical emergency-stop strategy.
8. Log all motion commands and feedback with timestamps.
9. Validate rail and arm motion separately, then validate coordinated motion.
10. Maintain a versioned test report and evidence folder from the first prototype onward.

## Final retrospective

The strongest engineering outcome is not that every iteration worked. It is that the project exposed the real integration challenges of a mechatronic system: mechanical tolerances, four-bar kinematics, coordinate calibration, coupled joint constraints, encoder-based linear positioning, communication timing, and the gap between simulation and physical behaviour.

The final assessment from the project team was that the inverse-kinematics workflow was largely functional, while rail travel—particularly completing the intended extension on the return/scan sequence—remained the principal observed limitation. The robot was submitted, and no further physical modifications are planned.

This retrospective is based on the project discussion and historical reports. Where exact test logs, failure measurements, or root-cause evidence are unavailable, the document records the observation without inventing a definitive diagnosis.
