# T2 laptop-hosted CAD simulator — V23

This is the laptop-side simulator/dashboard package from the final project development. It combines a Python localhost bridge, the embedded ESP32 dashboard HTML, a WebGL CAD renderer and a lightweight export of the supplied CAD assembly mesh.

## Files

- `t2_sim.py` — Python local web server and optional HTTP bridge to a compatible ESP32 dashboard API.
- `sim.js.gz` — compressed browser-side JavaScript source for the WebGL CAD renderer, pose preview and approve/cancel interaction.
- `cad_preview.json.gz` — compressed, decimated CAD assembly mesh (about 95% fewer triangles); served locally as `/cad.json`.
- `dashboard_reference.ino.gz` — compressed V23 Arduino reference snapshot used to extract embedded dashboard HTML, initial pose, joint limits and clearance rule. Its Wi-Fi password is replaced by a placeholder.

## Run without the robot

Requires Python 3 and a modern browser with WebGL support. The bridge uses only the Python standard library; no external Python packages are required.

From this directory:

```bash
python t2_sim.py --demo
```

The browser opens at `http://localhost:8000`. Demo mode simulates rail movement locally at an arbitrary 100 mm/s. This is for interface and visualisation testing only; it is not a measurement of the physical motor. It does not connect to or move the robot.

## Run with a compatible robot — not validated against the final firmware

The bridge has a robot mode for a compatible V23 ESP32 dashboard API at `192.168.4.1`. However, `dashboard_reference.ino.gz` is a V23 simulator reference snapshot, **not the final firmware archive and not a recommendation to flash this file**. The V23 shoulder/elbow constraints differ from the separately archived final working firmware.

Do not connect robot mode or combine these configurations until the firmware actually deployed on the ESP32 and this bridge have been reconciled against the exact source and wiring. The reference sketch has its Wi-Fi password replaced by `SET_A_PRIVATE_PASSWORD`; set a private value locally only if testing that historical V23 reference.

## Interpretation and safety boundaries

The preview is a CAD visualisation driven by FK/IK, commanded servo setpoints and rail status. It is not a validated digital twin, physics simulation or collision checker. The simulator does not detect collisions. Servo movement in the model is animated from commanded setpoints at an assumed rate; actual servo joint angles are not measured. Rail position is taken from encoder status when homed, but the rail scale still requires physical calibration.

The demo rail movement is synthetic. The Wi-Fi STOP command is not a hardwired emergency stop. The browser code also contains a `?direct` mode that bypasses the approval preview; do not use it for normal operation. Keep the robot supervised and retain a physical way to remove motor power.
