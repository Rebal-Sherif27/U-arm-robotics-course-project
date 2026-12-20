# Firmware and simulator

## Final working firmware baseline

The author identifies [`firmware/Yarab_firmware_source.zip`](../firmware/Yarab_firmware_source.zip) as the final working controller baseline. It was operating one day before submission, and the author deliberately kept it stable after that point.

The archive contains `firmware/yarab/yarab.ino`. Its Wi-Fi password is replaced with `SET_A_PRIVATE_PASSWORD`; set a private value locally before compiling.

| Setting | Final source snapshot |
|---|---|
| Servo driver | PCA9685 at I²C address `0x40` |
| I²C pins | SDA 2, SCL 32 |
| Servo channels | Base 0, elbow 2, shoulder 8 |
| Rail driver | L298N inputs GPIO 27/14 |
| Encoder / home switch | GPIO 33/25; home GPIO 22 |
| Command ranges | Base 35–180°, shoulder 0–180°, elbow 0–125° |
| Rail constants | 7,537 counts over assumed 850 mm = 8.8671 counts/mm |

The rail scale is reconstructed from source constants and still requires physical measurement. The 55 mm term is a world-coordinate offset, not extra carriage travel.

## Earlier bench-test channel mapping

The intermediate bench-test handover records servo tests on PCA9685 CH0, CH2 and CH4. The final `yarab.ino` archive maps Base to CH0, Elbow to CH2 and Shoulder to CH8. These are different snapshots: use the final source mapping when reviewing the final firmware, and do not silently rewrite the bench-test notes to match it.

## V23 laptop-side simulator package

The runnable V23 laptop-side simulator and dashboard source is included in [`simulator/v23`](../simulator/v23/README.md). It contains the Python localhost bridge, browser-side WebGL CAD renderer, decimated CAD mesh and a sanitised dashboard-reference sketch.

Run without connecting to the robot:

```bash
python simulator/v23/t2_sim.py --demo
```

Then open `http://localhost:8000` if the browser does not open automatically. Demo mode simulates rail movement in software at an arbitrary 100 mm/s; that rate is synthetic, not a measured motor speed.

**Version boundary:** `dashboard_reference.ino.gz` is a V23 simulator reference used to extract the embedded dashboard HTML and its joint-limit/clearance settings. It is not the final firmware archive and is not a recommendation to flash it. The V23 shoulder/elbow command limits differ from the final working firmware snapshot in `firmware/Yarab_firmware_source.zip`. Do not connect robot mode or mix the two configurations until the deployed ESP32 firmware and the simulator bridge have been explicitly reconciled. The Wi-Fi password in the reference sketch is replaced with a placeholder.

The V23 renderer uses the CAD mesh to visualise the commanded arm pose and encoder-reported rail position. Servo motion is animated at an assumed rate; actual servo shaft positions are not measured. The preview is not a physics engine or collision checker. Demo rail motion is synthetic. The browser code includes a `?direct` mode that bypasses the approval preview; do not use it for normal operation.

## V14–V23 simulator revisions

The numbered V14–V23 iterations were predominantly laptop simulator, browser-dashboard and Python-bridge development around the working physical firmware baseline. They addressed visual base orientation, rest pose, CAD alignment, UI constraints, request handling and rail keep-alive/sweep behaviour. They are not a sequence of physical firmware rewrites or reflashes.

## Software safeguards and limits

The later Python bridge checked pose parameters and configured limits before forwarding requests. These are source-level safeguards, not proof of reliable full-stroke movement. A valid IK solution is not proof that the carriage reached its requested physical endpoint.
