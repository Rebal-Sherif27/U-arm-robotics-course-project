# Build and electronics guide

This is a project build retrospective, not a certified wiring diagram or step-by-step assembly manual. Confirm every pin, voltage, driver terminal and connector against the exact board and supply revision before connecting power.

## Mechanical materials and fabrication

The course teaching assistant supplied the initial cut files used as fabrication inputs. Rebal developed the CAD assembly and mechanical layout around those files, then carried out the fitment, adjustments and physical integration independently. The resulting assembly has similarities to a publicly available GrabCAD model, but is not the same model and is not an unchanged download.

The project compared acrylic sheet parts with 3D-printed parts. **For this arm's structural links, brackets and moving joints, avoid acrylic and prefer properly designed 3D-printed PLA parts.** In this build, acrylic was difficult to rework or refinish with a soldering tip or sandpaper, screw fits and joint clearances were troublesome, the material cracked during handling/assembly, and it did not hold up as well under the loads and repeated adjustment expected of the mechanism.

![Full rail assembly](../media/physical-prototype/01_full_rail_assembly.jpg)

Use print orientation, wall thickness, infill and fastener geometry appropriate to the load. PLA is the project's preferred practical material here, not a universal guarantee of strength or heat resistance.

## Gripper prototype iteration

The gripper was an auxiliary end-effector prototype, not a validated subsystem. Two printed iterations were produced: one in TPU and one in PLA. The gear tooth geometry was not correctly matched to the small servo's output gear/tooth profile. During repeated testing the printed gear teeth progressively wore/stripped, so the mechanism could no longer open and close reliably and remained jammed closed. A replacement gear/end-effector was not completed before submission.

This failure is useful design evidence: the servo interface and gear module/tooth geometry must be designed as a matched pair, then checked for backlash, engagement depth, material strength and mechanical end stops before repeated actuation. Do not present the gripper as a working feature or claim a completed pick-and-place demonstration.

## Rail and mechanical assembly

The **850 mm dimension is the permitted robot/carriage movement along the rail**, not the overall physical rail length. The total rail assembly length also includes the diameter/footprint of the robot base; that diameter is not recorded here.

The [physical photo gallery](PHOTO_GALLERY.md) shows the assembled arm, rail carriage and linkage, as well as an earlier assembly-stage photograph.

### Assembly recordings

These two videos were shared as assembly references. They show arm-to-carriage and carriage-to-rail assembly context; they are not recordings of the final T2 demonstration.

- [Assembly video 1 — mounting the arm onto the carriage](https://youtu.be/tHn-gffborc)
- [Assembly video 2 — fitting the carriage onto the aluminium rail](https://youtu.be/-DBmbtBd6bg)

Build notes recorded M4/M5 fastener mismatches, missing nuts, a 3 mm spacer adjustment and the need to check the GT2 pulley bore and belt width before assembly.

## Components recorded during development

| Component | Project history |
|---|---|
| ESP32-WROOM / ESP32 development boards | Two standard ESP32 boards and one ESP32-U board were part of the development hardware. One board was damaged after a suspected power/ground wiring mistake near the 3.3 V connection. A separate board powered from laptop USB continued operating; the laptop was not damaged. |
| PCA9685 PWM servo controller | Used by the final `yarab.ino` firmware. Final-source channels are Base CH0, Elbow CH2 and Shoulder CH8. |
| MG995 servos | Three primary arm actuators. **Two MG995 servo motors burned out during development**; the exact root cause was not conclusively established. |
| SG90 servo | Auxiliary gripper servo; it was found damaged and was excluded from final commissioning. |
| ZK-5AD H-bridge DC motor driver | An early rail-driver trial unit. It burned during testing after an early test-sketch attempt. It was not the final driver. |
| L298N H-bridge DC motor driver | The first unit was unreliable and close to unusable for the intended rail operation. It was replaced; the replacement later passed basic forward/reverse tests. Final source uses GPIO27/14 and the B channel. |
| DC-DC adjustable 15 A buck converter, DC106 | Listed in the parts notes; historical purchase note: 350 EGP, not a current price or independent rating verification. |
| XL4016 regulator module | Used in the earlier servo-power setup; do not assume it is the same module as DC106. |
| 25GA370 DC geared motor, encoder and home switch | Rail drive and incremental feedback components. |

The driver history matters: **the ZK-5AD failure and the early L298N's poor performance are different incidents.** The ZK-5AD was not the final driver.

## Ground reference and power distribution

The ESP32 ground must return to the **DC output negative (V−)** of the power supply used by the control system. The build required careful troubleshooting of the ground/reference wiring and power-return distribution. The final arrangement should be checked against the actual PSU terminals and continuity with a meter; do not infer the connection from wire colour or a nearby label.

![Control enclosure layout](../media/electronics/02_control_enclosure.webp)

The enclosure photograph records the arrangement of the ESP32, driver and power modules during development. It is illustrative evidence of the packaging/wiring stage, not a verified final wiring schematic.

The ESP32 pinout card below was used as a physical reference during wiring. Use the final firmware mapping stated in this guide—not the reference card alone—to verify the actual connections.

![ESP32 pinout reference card](../media/electronics/01_esp32_pinout_reference_card.webp)

The close-up below records the perfboard wiring and soldered connections during development.

![Perfboard wiring close-up](../media/electronics/03_perfboard_wiring_closeup.webp)

For the final installation, verify the actual PSU terminal markings and continuity with a meter. The ESP32, PCA9685 logic, encoder and motor-driver logic need the appropriate common reference. Do not confuse DC output negative with protective earth or chassis. Never work on exposed mains wiring while energised.

The final source records PCA9685 address `0x40`, SDA GPIO2, SCL GPIO32, Base CH0, Elbow CH2 and Shoulder CH8. The L298N uses IN3/IN4 on GPIO27/14; encoder A/B use GPIO33/25; the home switch uses GPIO22. Historical report and bench-test configurations differ; use the exact final firmware source rather than combining pin maps.

## Servo protection lessons

Two MG995 servos burned during development. The exact failure cause was not established. Practical lessons from the four-bar mechanism:

1. Check a complete shoulder/elbow pose through kinematics and joint limits before driving the servos. The elbow actuator moves a coupled four-bar linkage; an arbitrary single-servo command can drive the linkage against a mechanical constraint.
2. Start with narrow, verified command limits and widen only after observing real physical clearance. Include coupled shoulder/elbow rules where required; independent per-joint limits alone may not describe the mechanism's safe envelope.
3. Watch for continuous buzzing, binding, stalling or unusual heating. Stop the command and remove power if a joint jams; do not repeatedly resend the same target.
4. Treat command angles as setpoints, not measured joint angles. The final setup has no independent servo-position feedback.

## Soldering, tip care and workshop practice

- Disconnect power before changing wiring, soldering or moving jumpers. Verify the circuit is de-energised before touching it.
- Use a stable soldering-iron stand on a heat-resistant, non-combustible work surface. Never place the hot tip directly on the bench, acrylic, plastic or wiring.
- Keep paper, cardboard, solvents and other combustible materials away from the hot iron. Do not leave an energised iron unattended; turn it off when stepping away.
- Use ventilation or local fume extraction and keep your face out of the smoke path. Hold small parts with tweezers or pliers rather than fingers.
- Clean the tip with brass wool or a suitable damp sponge, and re-tin the tip with a small amount of solder before switching the iron off. Do not scrape the plated tip with abrasive tools.
- Do not repeatedly heat the same perfboard pad; allow joints to cool and inspect for solder bridges, lifted pads and loose headers.
- Do not solder one male header directly onto a female header as a substitute for a secure connector. Use the correct connector or a properly supported mechanical retention method.

### Electrical-fire reminder

The fire-safety reminder recorded for this build is to isolate electrical power first when it is safe to do so. **Do not use water or foam on energised electrical equipment.** The cited EGAS HSE guidance identifies CO2 or dry-chemical powder extinguishers for electrical-equipment fires. Keep a suitable, accessible extinguisher and follow local Civil Protection instructions; evacuate and call emergency services rather than attempting to fight a fire beyond your training or safe capability.

Sources: [EGAS HSE electrical-work and fire guidance](https://www.egas.com.eg/sites/default/files/2022-07/Annex%20-5%20EGAS%20HSE%20guidelines-Updated.June_.%202022%20%281%29.pdf) · [Weller soldering-tool safety instructions](https://www.weller-tools.com/sites/default/files/products/documents/WEL_WLIR30_WLIR60_WLIR80_EN_Leaflet.pdf).

## Limit-switch notes

The final handover records a home switch connected COM-to-GND with GPIO22 set to `INPUT_PULLUP`: released = HIGH, pressed = LOW. There is no confirmed independent far-end limit switch. A normally-open switch also cannot detect a broken/disconnected wire as a separate fault.

![Generic limit-switch contact reference](../media/component-references/01_limit_switch_contact_reference.webp)

This is a generic contact-state illustration for understanding COM/NO/NC behaviour. It is not a photograph of the installed switch, a project-specific wiring diagram or evidence of a second end switch.