# T2 laptop-hosted CAD simulator — V23

This is the laptop-side simulator/dashboard package from the final project development. It combines a Python localhost bridge, the dashboard HTML, a WebGL CAD renderer and a decimated export of the supplied CAD assembly mesh.

## Files

- `t2_sim.py` — Python local web server and optional HTTP bridge to a compatible ESP32 dashboard API.
- `v23_web_assets.zip` — browser dashboard HTML, V23 joint-limit/pose configuration, compressed JavaScript renderer and compressed CAD mesh.

The separate image `../../media/simulator/t2_v23_cad_visualisation.jpg` is a labelled static CAD-visualisation export generated from the V23 mesh and transform calibration at the illustrative initial pose (base 110°, shoulder 180°, elbow 30°, rail coordinate 480 mm). It is not a browser screenshot or a physical motion test.

## Run without the robot

Requires Python 3 and a modern browser with WebGL support. The bridge uses only the Python standard library; no external Python packages are required.

From this directory:

```bash
python t2_sim.py --demo
```

The browser opens at `http://localhost:8000`. Demo mode simulates rail movement locally at an arbitrary 100 mm/s. This is for interface and visualisation testing only; it is not a measurement of the physical motor. It does not connect to or move the robot.

## Run with a compatible robot — not validated against the final firmware

The bridge has a robot mode for a compatible V23 ESP32 dashboard API at `192.168.4.1`. The joint limits and clearance rule in the ZIP belong to the V23 simulator reference snapshot, **not the final firmware archive and not a recommendation to flash a sketch**. The V23 shoulder/elbow constraints differ from the separately archived final working firmware.

Do not connect robot mode or combine these configurations until the firmware actually deployed on the ESP32 and this bridge have been reconciled against the exact source and wiring. The final firmware archive remains in the repository's `firmware/` directory.

## Interpretation and safety boundaries

The preview is a CAD visualisation driven by FK/IK, commanded servo setpoints and rail status. It is not a validated digital twin, physics simulation or collision checker. The simulator does not detect collisions. Servo movement in the model is animated from commanded setpoints at an assumed rate; actual servo joint angles are not measured. Rail position is taken from encoder status when homed, but the rail scale still requires physical calibration.

The demo rail movement is synthetic. The Wi-Fi STOP command is not a hardwired emergency stop. The browser code also contains a `?direct` mode that bypasses the approval preview; do not use it for normal operation. Keep the robot supervised and retain a physical way to remove motor power.
