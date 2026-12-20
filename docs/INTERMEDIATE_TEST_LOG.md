# Intermediate development and bench-test log

This summary records the testing stage after the Phase 3 report (1 December 2026) and before final submission. The supplied handover contains detailed bench notes, but not a complete timestamped raw test log. Treat the values as recorded observations, not independent certification or a final acceptance test.

## Electrical power and controller checks

| Check | Recorded result | Evidence boundary |
|---|---|---|
| ESP32 3.3 V rail | 3.39 V | Measured board output. |
| Main supply | Mix Max S-120-12, measured 12.30 V | Measured operating condition. |
| Servo buck | XL4016E1 adjusted to 5.18 V; about 5.17 V under servo movement | No complete current-limit or thermal characterisation. |
| PCA9685 logic / servo rail | About 3.26–3.27 V on VCC and 5.18 V on V+ | Measured. |
| PCA9685 communication | I²C scan found 0x40 and 0x70; register reads/writes worked | Repeatable bench check. |
| PWM | Set to 50 Hz; limited output verified | Average-voltage readings do not prove exact servo pulse duration. |

The intermediate handover records limited bench testing of PCA9685 channels CH0, CH2 and CH4. The **final submitted firmware source** instead defines Base CH0, Elbow CH2 and Shoulder CH8. These are different snapshots; do not mix them.

## Servo checks and failures

The three MG995 servos were exercised individually and together over limited nominal pulse widths, including 1400–1600 µs. Movement was observed; slight buzzing was reported, while temperature was described as normal during that particular test. This does not establish the full mechanical range or continuous loaded performance.

Two MG995 servo motors burned during development. The exact electrical or mechanical root cause was not conclusively established. The auxiliary SG90 gripper servo was also found damaged and was excluded from final commissioning.

## Rail driver and direction tests

The early ZK-5AD H-bridge DC driver burned during testing after an early test-sketch attempt, according to the author's account. It was not the final motor driver. The first L298N unit was unreliable and close to unusable for the intended rail operation; it was replaced. The replacement L298N passed basic forward/reverse checks.

Final-source wiring uses the L298N B channel: IN3 = GPIO27, IN4 = GPIO14, OUT3/OUT4 to the motor, with the ENB jumper installed during the successful motor tests. Recorded directions were:

| Motion | IN3 / GPIO27 | IN4 / GPIO14 |
|---|---|---|
| Forward, away from home | LOW | HIGH or PWM |
| Backward, toward home | HIGH or PWM | LOW |
| Stop | LOW | LOW |

With ENB fitted, LOW/LOW provides electrical braking through the driver, but the carriage still has stopping distance. It is not an instantaneous mechanical stop.

## Encoder, homing and short-range positioning

- Encoder A/B acquisition was tested in both directions. Forward movement increased the signed count; reverse movement decreased it.
- The full observed encoder span was recorded as approximately 15,008 counts. This alone does not establish a millimetre scale or safe usable stroke.
- At full commanded power, 200 ms rail jogs moved approximately 55 mm in each direction in three repeated trials. 100 ms jogs moved approximately 27.5 mm. The resulting 275 mm/s value is a short-jog estimate, not a verified steady-state velocity.
- Reduced-power jogs and stopping behaviour were measured. The log records approximately 60 counts of post-command stopping travel in the tested condition.
- Short-range closed-loop positioning was demonstrated in both directions. The coarse/fine controller recorded a mean absolute error of 10.75 counts, maximum absolute error of 15 counts and 100% of recorded trials within a ±30-count tolerance. This applies only to the tested local range after a valid reference was established.

The home switch used GPIO22 with `INPUT_PULLUP`: released = HIGH, pressed = LOW. The final observed circuit was active-LOW. There is no confirmed independent far-end limit switch; the switch circuit is not fail-safe against an open/disconnected wire.

## Failed full-range attempt and lost reference

During or around upload of a later extended-range sketch, the motor unexpectedly moved toward the far end. The temporary 2,007-count reference was lost. The subsequent serial report showed raw count −31 and `REFERENCED: NO`; that value is not an absolute rail coordinate.

The cause was not established. The handover lists possible causes such as the ENB jumper keeping the bridge enabled, GPIO states during reset, floating/transient inputs, PWM initialisation, power sequencing and firmware startup behaviour. These remain hypotheses, not confirmed findings. A proposed GPIO23 ENB control and external pull-down were not confirmed as installed.

The final full-stroke scan/return sequence therefore remains unvalidated, despite successful component checks and short-range rail positioning. The final sweep did not reliably reach maximum rail extension. Do not treat the 2,007-count reference or the post-incident raw count as an absolute position.

## Interpretation

A bench-tested driver direction, a measured encoder span and a short-range closed-loop result are useful evidence. They do not prove that the complete arm can perform a repeatable full-stroke scan or autonomous pick-and-place task. Servo positions remain commanded setpoints without independent joint feedback. The Wi-Fi STOP is not a physical emergency stop.
