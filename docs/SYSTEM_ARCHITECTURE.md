# System Architecture

## Scope

The project evolved through more than one software architecture. The Phase 3 report describes a Python Tkinter desktop GUI communicating with the ESP32 over Wi-Fi HTTP. A later uploaded software snapshot uses a local Python HTTP bridge that serves a browser dashboard and CAD preview, then forwards supported requests to the ESP32. The later bridge and browser files are not yet archived together in this repository, and the exact firmware deployed on the physical controller has not been confirmed.

## Phase 3 report architecture

```mermaid
flowchart LR
    OP["Operator"] --> GUI["Python Tkinter GUI"]
    GUI --> KIN["Four-bar FK / fixed-rail IK"]
    GUI --> HTTP["Wi-Fi HTTP"]
    HTTP <--> ESP["ESP32-WROOM"]
    ESP --> SERVO["Base / shoulder / elbow servos"]
    ESP --> MOTOR["Rail DC motor + driver"]
    ENCODER["Rail encoder"] --> ESP
    HOME["Home switch"] --> ESP
    SERVO --> ROBOT["Physical rail-mounted arm"]
    MOTOR --> ROBOT
    ROBOT --> ENCODER
```

The Phase 3 report lists `kinematics.py`, ESP32 firmware, and `Python_Powered_GUI.py` as the cooperating components. It also documents an embedded ESP32 web page as an alternative operator interface. It warns against issuing commands simultaneously from both interfaces.

## Later browser / bridge snapshot

```mermaid
flowchart LR
    OP["Operator"] <--> BROWSER["Browser dashboard"]
    BRIDGE["Local Python HTTP bridge"] <--> BROWSER
    CAD["CAD mesh data: cad.json"] --> BROWSER
    JS["Preview layer: sim.js"] --> BROWSER
    BRIDGE <--> ESP["ESP32 HTTP server / RobotArm AP"]
    ESP --> PCA["PCA9685 / servo outputs"]
    ESP --> DRIVER["Motor driver / rail motor"]
    ENCODER["Rail encoder"] --> ESP
    HOME["Home switch"] --> ESP
    PCA --> ROBOT["Physical rail-mounted arm"]
    DRIVER --> ROBOT
    ROBOT --> ENCODER
```

In the reviewed later snapshot, the Python bridge reads the embedded page from a local firmware file named `yarab.ino`, serves the page and local simulation assets, and proxies supported HTTP calls to the ESP32 access point at `192.168.4.1`. The browser renders CAD mesh data from `cad.json` and uses `sim.js` for the preview and approval flow.

This later bridge is not a Tkinter desktop GUI. It is a local HTTP server plus a browser-based dashboard. The bridge, `yarab.ino`, `sim.js`, and `cad.json` must be treated as a matched release; mixing versions can break firmware parsing or command checks.

## Subsystem responsibilities and evidence boundary

| Subsystem | Responsibility | Evidence boundary |
|---|---|---|
| Operator interface | Joint controls, rail jog, FK/IK, status, and target input | Phase 3 report documents a Tkinter GUI; later source includes a browser dashboard. A screenshot marked CONNECTION LOST / NOT HOMED is interface evidence, not a live connected control test. |
| Kinematics | Four-bar-aware FK/IK with rail coordinate | Analytical equations and software round-trip checks are documented. They do not establish physical wrist-position accuracy. |
| Jacobian and singularity analysis | 3×4 translational Jacobian, manipulability and condition-number checks | Numerically compared against finite differences at a reference pose; not physically validated. |
| Trajectory planner | Quintic MoveJ and MoveL planning | Offline simulation only in the Phase 3 report; those trajectories were not executed on the physical arm. |
| ESP32 controller | Servo command interface, rail motor direction, encoder acquisition, home-switch handling, Wi-Fi HTTP | Multiple source revisions exist. The deployed firmware identity and exact as-built wiring are not established in this repository. |
| Rail axis | DC motor, driver, encoder and home reference | Phase 3 report says no calibrated absolute rail positioning in that revision. Later source variants include a `/goto` target-count routine; millimetre scale and full-stroke performance remain unverified across variants. |
| CAD preview | Rendered articulated model and motion preview | Software visualisation only. The reviewed `sim.js` says collision checking is absent and uses assumed visual calibration offsets / animation speed. |

## Firmware / preview compatibility

The later bridge attempts to extract joint limits, rest pose, and a coupled shoulder/elbow clearance rule from the chosen firmware source. The reviewed `sim.js` snapshot instead contains independent hard-coded joint limits and startup angles. A restrictive firmware can therefore reject a pose that the browser preview appears to accept.

The bridge also expects particular firmware constant names and a parseable clearance expression. Older controller sketches without those symbols are not drop-in compatible. The variants and mismatch are described in [Software Compatibility](SOFTWARE_COMPATIBILITY.md).

## Vision extension boundary

The poster describes a proposed ESP32-S3 camera-to-laptop pipeline. It explicitly labels the vision/control loop as not implemented or validated. Camera access-point connectivity was tested, but the image sensor and stream were not verified in the project report. Do not present vision-based autonomous operation as a completed capability.

## Coordinate convention

The positioning model is:

`q = [d_rail, q1, q2, q3]`

It contains one prismatic rail coordinate and three revolute arm coordinates. The elbow servo drives a four-bar linkage; its command angle differs from the effective forearm angle. The reported FK/IK endpoint is the wrist point, with the gripper fingertip offset excluded.

## Source basis

- T2 Phase 3 Technical Report, 1 December 2026.
- T2 Final Poster, CUFE-STEP Fall 2026.
- Later uploaded `t2_sim.py`, `sim.js`, and controller sketch excerpts.
- `docs/SOFTWARE_COMPATIBILITY.md` for the source-level version comparison.
