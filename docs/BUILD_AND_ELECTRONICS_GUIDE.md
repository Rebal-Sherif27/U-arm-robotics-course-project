# Build and electronics guide

This is a practical build retrospective, not a certified wiring diagram or a step-by-step assembly manual. Confirm every pin, voltage and driver terminal against the exact board revision before connecting power.

## Components recorded during development

| Component | Recorded use or context |
|---|---|
| ESP32-WROOM development board | Main controller and Wi-Fi interface. |
| PCA9685 PWM servo controller — **Option A** | Used by final `yarab.ino`; SDA GPIO 2, SCL GPIO 32; channels: base 0, elbow 2, shoulder 8. |
| MG995 servos | Base, shoulder and elbow actuation. |
| SG90 servo | Gripper actuator in the Phase 2 report. |
| L298N motor driver | Rail motor control in the final firmware source, GPIO 27/14. |
| ZK-5AD DC motor driver | Separate driver module in the parts notes; treat as an alternative/trial component, not confirmed final wiring. |
| DC-DC adjustable 15 A buck converter, DC106 | Power converter in the parts notes. Historical purchase note: **350 EGP**, not a current price or independent rating verification. |
| XL4016 regulator module | Mentioned in the earlier Phase 2 power setup; not assumed to be the same unit as DC106. |
| DC geared motor, encoder and home switch | Rail drive and feedback components. |

## Do not mix historical pin maps

The 10 November 2026 Phase 2 report describes direct ESP32 PWM: base/shoulder/elbow signals GPIO 5/2/4, encoder GPIO 32/33 and home switch GPIO 19. Its shoulder command range was 0–100°. It also says the earlier PCA9685 approach had been abandoned during initial testing because I²C communication could not be established reliably.

The later final `yarab.ino` source uses a PCA9685: SDA/SCL GPIO 2/32, servo channels 0/2/8, encoder GPIO 33/25 and home switch GPIO 22. Do not combine the Phase 2 wiring with the final source.

## Practical lessons

- Print a clearly oriented pinout for the exact ESP32 board and maintain a GPIO-to-wire table. A board viewed from the rear can make left/right pin counting easy to reverse.
- Disconnect all power before soldering or changing jumpers. Verify polarity, continuity and shorts before repowering.
- Keep motor and servo load current out of ESP32 pins and breadboard traces. Use an appropriate external supply and the required common 0 V reference.
- Do not confuse DC negative with protective earth or chassis.
- Practise soldering on spare headers/perfboard first. Use a stable iron stand, suitable tip, fume extraction and ventilation. Avoid repeatedly heating the same pad.
- Never short GPIO pins or PCA9685 channels as a test method.
- Test one subsystem at a time. Stop a servo if it binds, buzzes continuously, stalls or becomes unusually hot.
- Test the rail with short supervised jogs first. Confirm homing direction, encoder sign and usable travel before long movements.

The author reports that two ESP32 boards were lost after wiring mistakes. This is a project-specific recollection; the exact cause of each failure was not independently established.
