# System Architecture

## Overview

T2 combines a rail-mounted four-DOF manipulator, ESP32 actuator controller, encoder-referenced rail axis, four-bar-aware kinematic model, and CAD-based digital twin. The software architecture changed during development; the Phase 3 report and the later browser/bridge package describe different interface revisions.

## 1. Physical and control architecture

The mechanical system consists of a three-revolute-joint arm mounted on a motorised prismatic rail. The elbow servo drives a four-bar linkage. A separate gripper servo provides end-effector opening and closing.

The later firmware source snapshots describe an ESP32, PCA9685 servo controller, L298N rail motor driver, incremental rail encoder, and home switch. Their pin maps differ from the earlier reports; see [Technical Baseline](TECHNICAL_BASELINE.md).

```mermaid
flowchart LR
    ESP["ESP32 controller + Wi-Fi HTTP"]
    PCA["PCA9685 servo outputs"]
    DRIVER["L298N motor driver"]
    BASE["Base servo"]
    SHOULDER["Shoulder servo"]
    ELBOW["Elbow servo"]
    GRIPPER["Gripper servo"]
    MOTOR["DC rail motor"]
    ENCODER["Incremental encoder"]
    HOME["Home switch"]
    RAIL["Rail carriage + arm"]

    ESP --> PCA
    PCA --> BASE
    PCA --> SHOULDER
    PCA --> ELBOW
    PCA --> GRIPPER
    ESP --> DRIVER --> MOTOR --> RAIL
    RAIL --> BASE
    ENCODER --> ESP
    HOME --> ESP
```

The encoder measures the rail axis only. The documented servo configuration has no independent joint encoders or potentiometers, so the controller's joint values are commanded setpoints rather than measured shaft angles.

## 2. Phase 3 report architecture

The Phase 3 report describes a Python Tkinter desktop GUI communicating with the ESP32 over Wi-Fi HTTP. It also documents the embedded ESP32 web page as an operator interface. The report warns against simultaneous command sources.

Its analytical software includes four-bar-aware forward and inverse kinematics, a 3×4 translational Jacobian, singularity analysis, workspace sampling, and offline MoveJ/MoveL trajectory generation. The trajectories documented in that report were not physically executed as a validated trajectory-tracking system.

## 3. Later local bridge and browser preview

A later sim-first software snapshot uses a local Python HTTP server and browser interface:

```mermaid
flowchart LR
    OP["Operator"] <--> UI["Browser dashboard"]
    PY["t2_sim.py · 127.0.0.1:8000"] <--> UI
    HTML["Embedded dashboard HTML in yarab.ino"] --> PY
    CAD["cad.json · CAD mesh data"] --> JS["sim.js · preview and approval"]
    JS --> UI
    PY <--> ESP["ESP32 HTTP server · 192.168.4.1"]
    ESP --> PCA["PCA9685"]
    ESP --> DRIVER["L298N"]
    PCA --> JOINTS["Arm servos"]
    DRIVER --> MOTOR["Rail motor"]
    ENCODER["Rail encoder"] --> ESP
    HOME["Home switch"] --> ESP
```

The bridge reads the embedded HTML from `yarab.ino`, inserts configuration values parsed from that sketch, and serves `sim.js` and `cad.json`. It proxies the supported API routes to the ESP32 access point.

The newer Python snapshot validates `/pose` commands against firmware limits and the shoulder/elbow clearance rule before forwarding them. However, the reviewed browser JavaScript retains its own wider hard-coded joint ranges and does not consume the injected clearance configuration. The bridge can reject a pose that the preview allowed. See [Software and Firmware Compatibility](SOFTWARE_COMPATIBILITY.md).

This is a local Python bridge plus browser CAD preview, not a Tkinter desktop GUI.

## 4. Component responsibilities and evidence boundaries

| Component | Responsibility | Evidence boundary |
|---|---|---|
| ESP32 controller | Servo commands, rail motor outputs, encoder acquisition, home-switch handling, HTTP endpoints | Multiple source variants exist. The flashed sketch and final wiring are not identified in the archive. |
| PCA9685 and servos | Drive base, shoulder, elbow, and gripper | Command output is documented; independent joint feedback is not. |
| Rail motor and encoder | Translate the carriage and report encoder counts | Later source implements target-count motion; the accepted millimetre scale and full-stroke performance are not validated. |
| Kinematics | Four-bar FK/IK using rail, base, shoulder, and elbow coordinates | Numerical model checks are reported; physical endpoint accuracy is not established. |
| Jacobian and singularity analysis | Describe local translational behaviour and singular configurations | Numerical comparison against finite differences is reported; physical validation is not. |
| Trajectory analysis | Generate and analyse quintic MoveJ/MoveL samples | Offline analysis; not a validated physical trajectory-tracking result. |
| Python bridge | Serve browser files and proxy supported HTTP requests | Source snapshot includes request validation and scheduling; end-to-end testing is not recorded in the repository. |
| Browser CAD preview | Render the assembly and preview proposed poses | Visualisation only. The reviewed code uses assumed calibration values and does not implement collision checking. |

## 5. Kinematic coordinate convention

The positioning state is:

`q = [d_{rail}, q_{base}, q_{shoulder}, q_{elbow}]`

The four-bar closure converts the elbow servo command into the forearm orientation used by the geometry. The reported Cartesian endpoint is the wrist point; the gripper-tip offset is excluded.

The later firmware sketches use a world rail coordinate in which the home coordinate is offset by 55 mm:

`d_{world} = 55 	ext{mm} + x_{carriage}`

That offset is part of the coordinate transform, not additional physical carriage stroke.

## 6. Vision extension

The final poster describes a proposed ESP32-S3 camera-to-laptop pipeline. The image sensor and continuous image stream were not verified in the project report, and the vision/control loop is not a completed capability. It should remain labelled as proposed work.

## 7. Release status

The GitHub repository currently contains documentation and selected photographs/illustrations, not the complete runtime files. A reproducible release requires the exact paired firmware, bridge, browser script, CAD data, dependencies, configuration, and validation records. The currently deployed firmware remains unconfirmed.
