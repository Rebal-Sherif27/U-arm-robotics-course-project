# System Architecture

## Scope

This diagram summarizes the documented Phase 3 software and hardware architecture. It is an architectural view, not a wiring diagram or proof that every path was physically validated.

## Functional architecture

```mermaid
flowchart LR
    OP["Operator"] --> GUI["Python desktop GUI"]
    GUI --> KIN["Four-bar-aware FK / IK"]
    GUI --> PLAN["Offline trajectory planning"]
    KIN --> PLAN
    PLAN --> PREVIEW["Simulation / trajectory preview"]
    PREVIEW -->|operator approval| BRIDGE["Wi-Fi HTTP interface"]
    BRIDGE <--> ESP["ESP32-WROOM controller"]
    ESP --> SERVO["Base / shoulder / elbow servos"]
    ESP --> MOTOR["Rail DC motor + driver"]
    ENCODER["Rail encoder"] --> ESP
    HOME["Rail home switch"] --> ESP
    SERVO --> ROBOT["Physical rail-mounted arm"]
    MOTOR --> ROBOT
    ROBOT --> ENCODER
```

## Subsystem responsibilities

| Subsystem | Responsibility | Evidence boundary |
|---|---|---|
| Python desktop GUI | Operator interface, joint/Cartesian commands, local kinematics, status display | A dashboard screenshot exists, but it displayed disconnected / not-homed status; it is not evidence of a live connected session. |
| FK / IK model | Maps rail and arm coordinates to a wrist position and solves arm configurations for a selected rail position | Analytical/software results are documented. Physical wrist-position accuracy is not established by the available Phase 3 evidence. |
| Offline trajectory planner | Generates and evaluates MoveJ / MoveL trajectories | Offline simulation results only; do not imply that the planner itself drives actuators. |
| Wi-Fi HTTP interface | Exchanges commands and status with the ESP32 | The presentation documents this interface. Avoid claiming robust real-time or fault-tolerant communications without test records. |
| ESP32-WROOM | Controls the reported actuator interface and rail motor; reads encoder/home inputs | Exact final firmware and as-built pin map are not included in this repository. |
| Arm actuators | Base, shoulder, and elbow servo actuation; elbow uses a four-bar linkage | Servo setpoints are commands, not independent joint feedback. |
| Rail axis | DC motor, driver, encoder, and home switch | The Phase 3 report states that encoder scale was not calibrated and closed-loop rail position control was not implemented/validated. Do not describe the rail as calibrated closed-loop positioning. |

## Vision extension boundary

The presentation and poster also describe a proposed camera-to-target pipeline:

`ESP32-S3 camera → image stream → laptop detector → deck-plane localization → candidate target → FK/IK and trajectory preview → operator approval`

This is a proposed extension, not a validated capability. The available project material reports that camera AP connectivity was checked, while sensor identity and image streaming remained unverified. Vision must not be represented as commanding motor PWM directly.

## Important coordinate convention

The positioning model is:

`q = [d_rail, q1, q2, q3]`

It contains one prismatic rail coordinate and three revolute arm coordinates. The elbow servo drives a four-bar linkage, so the servo command angle is not interchangeable with the equivalent forearm angle. The FK/IK endpoint documented in the Phase 3 material is the wrist point; the gripper fingertip offset is excluded.

## Source documents

- `docs/PROJECT_OVERVIEW.md`
- `docs/TECHNICAL_BASELINE.md`
- `docs/DEVELOPMENT_HISTORY.md`
- `docs/DEVELOPMENT_ROADMAP.md`
- T2 Robotics Final Presentation (Fall 2026)
- T2 Robotics Final A1 Poster (Fall 2026)
