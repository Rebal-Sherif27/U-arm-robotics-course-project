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
| Rail constants | 7,537 counts over 850 mm = 8.8671 counts/mm |

The **850 mm value represents permitted robot/carriage movement along the rail**, not the overall physical rail assembly length. To describe the full rail length, add the robot base diameter to the permitted movement allowance; the base diameter is not specified in this archive. The 55 mm term is a world-coordinate offset, not extra carriage travel.

## Laptop-hosted V23 CAD simulator

The final project archive also includes a separate laptop-side simulator package at [`simulation/laptop-v23/`](../simulation/laptop-v23/), with run instructions in the [laptop simulator guide](LAPTOP_SIMULATOR_GUIDE.md).

The package contains:
- `t2_sim.py`: Python localhost server and optional HTTP bridge to the ESP32 web API.
- `sim.js.gz`: browser-side WebGL CAD renderer, animated pose preview and approve/cancel interaction.
- `cad_preview.json.gz`: compressed, lightweight decimation of the supplied CAD assembly mesh, served locally as `/cad.json`.
- `dashboard_reference.ino.gz`: the V23 dashboard/constraint reference used by the Python bridge to extract the embedded dashboard HTML, startup pose, joint limits and clearance rule.

Run `python t2_sim.py --demo` for offline interface testing without a robot. Run `python t2_sim.py` only when the laptop can reach a compatible ESP32 web API at `192.168.4.1`. The local server binds to `127.0.0.1`.

**The V23 `dashboard_reference.ino.gz` is not the separately archived final working firmware.** It uses different shoulder/elbow constraints from the final firmware archive and is included because the V23 bridge reads its embedded HTML and configuration. Do not flash it as a replacement or mix the two configurations without reconciling the deployed firmware and API.

## Simulation-to-hardware calibration

The simulator was not simply rotated by 90 degrees and considered complete. Multiple geometric, coordinate-frame and pose-alignment details had to be calibrated/reconciled between the digital simulation and the physical robot. The 90-degree base-orientation correction was one part of a broader iterative alignment process.

## Earlier bench-test channel mapping

The intermediate bench-test handover records servo tests on PCA9685 CH0, CH2 and CH4. The final `yarab.ino` archive maps Base to CH0, Elbow to CH2 and Shoulder to CH8. These are different snapshots: use the final source mapping when reviewing the final firmware, and do not silently rewrite the bench-test notes to match it.

## V14–V23 simulator revisions

The numbered V14–V23 iterations were predominantly simulator, browser-dashboard and Python-bridge development around the physical firmware baseline. They addressed visual base orientation, rest pose, CAD alignment, UI constraints, FK/IK requests, request handling, rail keep-alive/sweep behaviour and later coupled shoulder/elbow command restrictions. They should not be read as a sequence of physical firmware reflashes.

## Software safeguards and limits

The V23 bridge extracts the configured joint limits and a coupled shoulder/elbow clearance rule from its local reference sketch, checks pose commands before forwarding them, serializes ordinary ESP32 requests, and gives STOP/keepalive requests a faster path. These are software-side safeguards, not proof of reliable full permitted rail movement or collision-free operation.

The CAD preview is an operator visualization, not a validated digital twin or collision checker. It does not detect collisions. Servo movement in the model is animated from commanded setpoints at an assumed rate; actual servo joint angles are not measured. Rail position follows encoder status when homed, and the firmware conversion represents the permitted 850 mm robot movement. The offline demo uses synthetic rail motion and is not physical test evidence.
