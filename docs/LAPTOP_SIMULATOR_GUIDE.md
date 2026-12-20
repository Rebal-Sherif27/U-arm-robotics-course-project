# Laptop-hosted CAD simulator — V23

## What is included

The V23 package in [`simulation/laptop-v23/`](../simulation/laptop-v23/) is a laptop-side dashboard, visualizer and optional ESP32 bridge:

- `t2_sim.py` runs the Python localhost server. In robot mode, it forwards browser requests to the ESP32 web API and applies the V23 reference sketch's joint command limits and shoulder/elbow clearance rule.
- `sim.js.gz` contains the browser-side WebGL CAD renderer, interactive joint/rail visualization and pose preview / approve-cancel interface.
- `cad_preview.json.gz` contains a lightweight, decimated display mesh of the supplied CAD assembly, served locally as `/cad.json`.
- `dashboard_reference.ino.gz` supplies the matching dashboard HTML and V23 joint-limit/clearance constants used by the bridge. Its Wi-Fi password is replaced with a placeholder.

## What the preview is for

The preview is a deliberate **pre-command review stage**, not merely an animation after the robot moves. When a candidate pose is prepared, the browser displays the proposed configuration before the command is sent. The visual “shadow” or ghost of the movement makes the candidate pose distinguishable from the current configuration, so the operator can inspect the direction and shape of the intended movement.

The approve/cancel decision is the command gate:

- **Approve:** submit the candidate pose through the bridge to the compatible ESP32 API.
- **Cancel:** discard the pending candidate rather than sending that pose command.

This creates a human-in-the-loop workflow: prepare a target, inspect the preview, then decide whether it should be sent. It reduces accidental command submission, but it does not guarantee a safe path or mechanically feasible movement.

After a command, the display can animate the commanded joint setpoints and show rail position from encoder status after homing. The servo animation uses an assumed visual rate; the archived system does not independently measure the actual servo joint angles.

## Run offline without the robot

Requires Python 3 and a modern browser with WebGL support. The bridge uses the Python standard library; no third-party Python package is needed to run the application.

From the `simulation/laptop-v23` directory:

```bash
python t2_sim.py --demo
```

Open `http://localhost:8000` if it does not open automatically. Demo mode runs without the ESP32 and simulates rail movement at an arbitrary 100 mm/s. This value exists for interface demonstration and is not a measurement of the physical drive.

## Run with a compatible robot

1. Confirm the mechanism is clear, supervised and has a physical means of removing motor power.
2. Connect the laptop to the ESP32 access point used by the compatible V23 controller (`RobotArm`, reachable at `192.168.4.1`).
3. Run:

```bash
python t2_sim.py
```

4. Open `http://localhost:8000` if the browser does not open automatically.
5. Prepare a candidate pose, inspect its preview and use **Approve** or **Cancel** before normal command submission.

The server binds to `127.0.0.1`, so the interface is intended to be used from the same laptop. The bridge serializes ordinary ESP32 requests and gives stop/keepalive requests a faster path because the ESP32 web server handles one request at a time.

## Version boundary — do not mix firmware snapshots

`dashboard_reference.ino.gz` is a V23 simulator reference snapshot included so the bridge can extract the matching HTML dashboard, startup pose, joint limits and clearance rule. **It is not the separately archived final working firmware and should not be flashed as a replacement.** The repository's `firmware/Yarab_firmware_source.zip` is a different source snapshot with different shoulder/elbow command ranges. The V23 bridge validates against its local reference sketch. Robot-connected operation therefore requires confirming that the ESP32 is running a compatible API and configuration before use; do not assume the two snapshots can be mixed.

## Limitations and safety

- The CAD preview is an operator visualization, not a validated digital twin or collision checker. It does not detect collisions or prove that a pose or path is mechanically safe.
- The movement shadow is a visual indication of the proposed pose; it is not a swept-volume calculation, obstacle map or physical clearance measurement.
- Servo animation follows commanded setpoints at an assumed rate; actual servo joint angles are not measured by the archived system.
- Rail position is displayed from encoder status after homing, but the rail conversion and full physical stroke still require ruler-referenced calibration.
- The gripper-tip TCP is not part of the archived wrist-point kinematic model.
- Offline demo rail movement is synthetic and provides no physical validation.
- A URL `?direct` mode bypasses the normal approval preview; it is not recommended.
- The Wi-Fi STOP command is not a hardwired emergency stop. Keep the robot supervised and remove motor power if it binds, stalls, overheats or behaves unexpectedly.
- The camera/vision feature, autonomous object detection and validated full-stroke scanning were not completed.

## Screenshots and walkthrough

The [photo gallery](PHOTO_GALLERY.md) shows distinct screenshots of the overall dashboard, pending target pose and confirmation controls. The reproducible capture workflow is described in [Simulator visual evidence](SIMULATOR_DEMO_MEDIA.md).
