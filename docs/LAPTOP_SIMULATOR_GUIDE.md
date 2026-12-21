# Laptop-hosted CAD simulator — V23

## What is included

The final project archive contains a laptop-side simulator/dashboard package, not just a static browser preview. The V23 package is archived in [`simulation/laptop-v23/`](../simulation/laptop-v23/):

- `t2_sim.py` runs a Python localhost server and, in robot mode, bridges browser requests to the ESP32 web API.
- `sim.js.gz` adds the WebGL CAD renderer, animated pose preview, and approve/cancel interaction to the dashboard.
- `cad_preview.json.gz` contains a lightweight, decimated display mesh of the supplied CAD assembly. It is served locally as `/cad.json`.
- `dashboard_reference.ino.gz` supplies the matching embedded dashboard HTML and V23 joint-limit/clearance constants used by the bridge. Its Wi-Fi password is replaced with a placeholder.

The browser workflow calculates a candidate pose through forward kinematics (FK) or inverse kinematics (IK), displays that target as a yellow ghost in the CAD view, and lets the operator approve or cancel before sending a command. The ghost is a target visualization, not measured joint feedback.

## Requirements

- Python 3 (standard library only; no third-party Python package is required by the bridge).
- A modern browser with WebGL support.
- For robot mode, a compatible ESP32 web API reachable at `192.168.4.1`.

## Offline demo mode

From the `simulation/laptop-v23` folder:

```bash
python t2_sim.py --demo
```

The bridge opens `http://localhost:8000`. Demo mode runs without the robot and simulates rail motion at an arbitrary 100 mm/s. This speed is a UI demonstration value, not a measurement of the physical drive. The offline mode must not be described as a recording of physical robot motion.

## Robot-connected mode

1. Confirm the robot is mechanically clear and supervised, with a physical means of removing motor power available.
2. Connect the laptop to the ESP32 access point used by the compatible V23 controller (`RobotArm`, at `192.168.4.1`).
3. Run:

```bash
python t2_sim.py
```

4. Open `http://localhost:8000` if it does not open automatically.
5. Calculate the target using FK or IK, inspect the yellow ghost pose, and use Approve or Cancel before allowing a command.

The server binds to `127.0.0.1`, so the interface is intended to be used from the same laptop. The bridge serializes ordinary ESP32 requests and gives stop/keepalive requests a faster path because the ESP32 web server handles one request at a time.

## Compact dashboard layout

For the intended compact presentation, keep the WebGL simulation viewport as the primary panel and place the FK and IK controls in a compact region **directly below that viewport**. This avoids squeezing the 3D model between tall side-by-side control panels. This documentation records the requested layout; the current compressed dashboard and renderer files have not yet been re-authored to implement this visual rearrangement.

## Rail coordinate and permitted travel

The robot/carriage has a permitted movement allowance of **850 mm along the rail**. This describes robot movement, not the overall physical rail length. The complete rail assembly length must also account for the diameter/footprint of the robot base; no numeric base diameter is stated in this guide. Keep the travel coordinate separate from the overall mechanical envelope.

The simulator-to-hardware alignment work involved multiple geometric and coordinate-frame adjustments. The 90-degree base-orientation correction was one such adjustment, not the only calibration performed. The simulator should therefore be understood as an engineering representation that was iteratively aligned to the physical assembly, not as proof of perfect physical correspondence.

## Version boundary — do not mix firmware snapshots

`dashboard_reference.ino.gz` is a V23 simulator reference snapshot included so the bridge can extract the matching HTML dashboard, startup pose, joint limits and clearance rule. **It is not the separately archived final working firmware and should not be flashed as a replacement.** The repository's `firmware/Yarab_firmware_source.zip` is a different source snapshot with different shoulder/elbow command ranges. The V23 bridge validates against its local reference sketch. Robot-connected operation therefore requires confirming that the ESP32 is running a compatible API and configuration before use; do not assume the two snapshots can be mixed.

## Limitations and safety

- The CAD preview is a visualization and operator aid, not a validated digital twin or collision checker. It does not detect collisions or prove a pose is mechanically safe.
- The model animates servo movement from commanded setpoints using an assumed animation rate. Actual servo joint angles are not measured by the archived system.
- The rail conversion is represented in the firmware/simulator configuration; the final sweep did not establish repeatable use of the full 850 mm permitted movement.
- The gripper-tip TCP is not part of the archived wrist-point kinematic model.
- The offline demo's rail movement is synthetic and provides no physical validation.
- The Wi-Fi STOP command is not a hardwired emergency stop. Keep the robot supervised and stop/remove motor power if it binds, stalls, overheats or behaves unexpectedly.
- This package does not provide the unfinished camera/vision feature, autonomous object detection or validated full-stroke scanning.

## Visual evidence

The single visual evidence target is the pre-approval yellow ghost-pose state. See [Simulator visual evidence](SIMULATOR_DEMO_MEDIA.md) for its intended capture and interpretation. The old full-page screenshots and synthetic rail-motion walkthrough have been retired.
