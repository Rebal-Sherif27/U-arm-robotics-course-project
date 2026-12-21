# Laptop-hosted CAD simulator — V23

## What is included

The final project archive contains a laptop-side simulator/dashboard package, not just a static browser preview. The V23 package is archived in [`simulation/laptop-v23/`](../simulation/laptop-v23/):

- `t2_sim.py` runs a Python localhost server and, in robot mode, bridges browser requests to the ESP32 web API.
- `sim.js.gz` adds the WebGL CAD renderer, animated pose preview, and approve/cancel interaction to the dashboard.
- `cad_preview.json.gz` contains a lightweight, decimated display mesh of the supplied CAD assembly. It is served locally as `/cad.json`.
- `dashboard_reference.ino.gz` supplies the matching embedded dashboard HTML and V23 joint-limit/clearance constants used by the bridge. Its Wi-Fi password is replaced with a placeholder.

The browser model previews rail and joint movement before a pose is approved. After a command, the model follows the command state and available rail encoder status.

## Requirements

- Python 3 (standard library only; no third-party Python package is required by the bridge).
- A modern browser with WebGL support.
- For robot mode, a compatible ESP32 web API reachable at `192.168.4.1`.

## Offline demo mode

From the `simulation/laptop-v23` folder:

```bash
python t2_sim.py --demo
```

The bridge opens `http://localhost:8000`. Demo mode runs without the robot and simulates rail motion at an arbitrary 100 mm/s. This speed is a UI demonstration value, not a measurement of the physical drive.

## Robot-connected mode

1. Confirm the robot is mechanically clear and supervised, with a physical means of removing motor power available.
2. Connect the laptop to the ESP32 access point used by the compatible V23 controller (`RobotArm`, at `192.168.4.1`).
3. Run:

```bash
python t2_sim.py
```

4. Open `http://localhost:8000` if it does not open automatically.
5. Review the pose preview and use the approve/cancel controls before allowing a pose command.

The server binds to `127.0.0.1`, so the interface is intended to be used from the same laptop. The bridge serializes ordinary ESP32 requests and gives stop/keepalive requests a faster path because the ESP32 web server handles one request at a time.

## Rail coordinate and permitted travel

The robot/carriage has a permitted movement allowance of **850 mm along the rail**. This describes robot movement, not the overall physical rail length. The complete rail assembly length must also account for the diameter/footprint of the robot base; no numeric base diameter is stated in this guide. Keep the travel coordinate separate from the overall mechanical envelope.

The simulator-to-hardware alignment work involved multiple geometric and coordinate-frame adjustments. The 90-degree base-orientation correction was one such adjustment, not the only calibration performed. The simulator should therefore be understood as a calibrated engineering representation that was iteratively aligned to the physical assembly, not as proof of perfect physical correspondence.

## Version boundary — do not mix firmware snapshots

`dashboard_reference.ino.gz` is a V23 simulator reference snapshot included so the bridge can extract the matching HTML dashboard, startup pose, joint limits and clearance rule. **It is not the separately archived final working firmware and should not be flashed as a replacement.** The repository's `firmware/Yarab_firmware_source.zip` is a different source snapshot with different shoulder/elbow command ranges. The V23 bridge validates against its local reference sketch. Robot-connected operation therefore requires confirming that the ESP32 is running a compatible API and configuration before use; do not assume the two snapshots can be mixed.

## Limitations and safety

- The CAD preview is a visualization and operator aid, not a validated digital twin or collision checker. It does not detect collisions or prove a pose is mechanically safe.
- The model animates servo movement from commanded setpoints using an assumed animation rate. Actual servo joint angles are not measured by the archived system.
- The rail conversion is represented in the firmware/simulator configuration; the final sweep did not establish repeatable use of the full 850 mm permitted movement.
- The gripper-tip TCP is not part of the archived wrist-point kinematic model.
- The offline demo's rail movement is synthetic and provides no physical validation.
- A URL `?direct` mode bypasses the approval preview; it is not recommended for normal operation.
- The Wi-Fi STOP command is not a hardwired emergency stop. Keep the robot supervised and stop/remove motor power if it binds, stalls, overheats or behaves unexpectedly.
- This package does not provide the unfinished camera/vision feature, autonomous object detection or validated full-stroke scanning.

## Capturing screenshots and a walkthrough

The repository includes an automated capture script at `tools/capture_simulator_media.py`. It starts the simulator in `--demo` mode, captures the browser interface and an offline rail-motion sequence, and writes the outputs to `media/simulator/`.

See [Simulator visual evidence](SIMULATOR_DEMO_MEDIA.md) for the local command and the interpretation limits of the generated media. **The capture uses synthetic demo motion and does not connect to the physical ESP32.**
