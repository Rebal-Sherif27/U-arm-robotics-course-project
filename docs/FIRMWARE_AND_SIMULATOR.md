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

## V14–V23 simulator revisions

The numbered V14–V23 iterations were mainly simulator, browser-preview and Python-bridge development around the known-working controller. They addressed visual base orientation, rest pose, CAD alignment, UI constraints, request handling and rail keep-alive/sweep behaviour. They should not be read as a sequence of physical firmware rewrites or reflashes.

Some simulator bundles carried a local `yarab.ino` reference copy so the Python bridge could extract embedded dashboard HTML and read joint constraints. A simulator reference sketch is not automatically the firmware to flash to the ESP32.

## Software safeguards and limits

The later Python bridge checked pose parameters and configured limits before forwarding requests. These are source-level safeguards, not proof of reliable full-stroke movement. A valid IK solution is not proof that the carriage reached its requested physical endpoint.

The browser preview is a visualisation, not measured feedback. The servos receive commanded setpoints; the archived firmware does not measure their actual joint angles.
