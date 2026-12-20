# T2 laptop-hosted CAD simulator — V23

This is the laptop-side simulator/dashboard package from the final project archive. It combines a Python localhost bridge, the embedded ESP32 dashboard HTML, a WebGL CAD renderer and the CAD assembly mesh. It can run in offline demo mode or communicate with a compatible T2 ESP32 access point.

## Files

- `t2_sim.py` — Python local web server and HTTP bridge to the ESP32.
- `sim.js.gz` — compressed browser-side JavaScript source for the WebGL CAD renderer, pose preview and approve/cancel interaction.
- `cad_preview.json.gz` — compressed, lightweight decimation of the supplied CAD assembly mesh (about 95% fewer triangles); the local bridge serves it as `/cad.json`. The kinematic values and command logic are not derived from this decimated display mesh.
- `dashboard_reference.ino.gz` — compressed V23 Arduino source snapshot used to extract the dashboard HTML, initial pose, joint limits and clearance rule. The Wi-Fi password is replaced by a placeholder.

## Run without the robot

Requires Python 3 and a modern browser with WebGL support. The JavaScript and reference sketch are gzip-compressed in the archive; the bridge decompresses them at runtime. The Python bridge uses only the standard library; no external Python packages are required.

```bash
python t2_sim.py --demo
```

The browser opens at `http://localhost:8000`. Demo mode simulates the rail locally at an arbitrary 100 mm/s. This is for interface and visualization testing only; it is not a measurement of the physical motor.

## Run with a compatible robot

1. Verify that the physical robot and its wiring are in a safe, supervised state.
2. Connect the laptop to the ESP32 access point used by the compatible V23 controller (`RobotArm`, reachable at `192.168.4.1`).
3. Run:

```bash
python t2_sim.py
```

4. Open `http://localhost:8000` if the browser does not open automatically.
5. Use the preview and approval controls before sending a pose. Keep a physical means of removing motor power available.

The local server binds to `127.0.0.1`; it is intended to be used from the same laptop. Robot mode requires a compatible ESP32 web API at `192.168.4.1`.

## Important version and safety boundary

`dashboard_reference.ino` is included because the bridge extracts its embedded HTML and reads the matching V23 joint limits and clearance rule. **It is a simulator reference snapshot, not the final firmware archive and not a recommendation to flash this file.** The separately archived final working firmware is in the repository's `firmware/` directory. The V23 simulator snapshot uses different shoulder/elbow constraints from that firmware archive; do not mix configurations or connect robot mode until the deployed ESP32 firmware and the bridge have been reconciled.

The preview is a CAD visualization driven by FK/IK and command/encoder state, not a validated digital twin or collision checker. The simulator does not detect collisions. Servo movement in the model is animated from commanded setpoints at an assumed rate; actual servo joint angles are not measured. Rail position is taken from encoder status when homed, but the rail scale still requires physical calibration. The demo rail motion is synthetic. The Wi-Fi STOP command is not a hardwired emergency stop.

The browser code also contains a `?direct` mode that bypasses the approval preview. Do not use it for normal operation. Keep the robot supervised and stop immediately if the mechanism binds, stalls or behaves unexpectedly.