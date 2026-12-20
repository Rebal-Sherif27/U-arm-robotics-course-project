# Photo gallery

The gallery is organised by evidence type. Each physical or reference asset appears once here; the README uses only a small selection. Reference material is labelled separately from photographs of the actual build.

## Final physical prototype

| Image | What it documents |
|---|---|
| ![Complete rail-mounted prototype](../media/physical-prototype/01_full_rail_assembly.jpg) | Complete assembled rail-mounted robot. |
| ![Arm and four-bar linkage](../media/physical-prototype/02_arm_and_four_bar_detail.jpg) | Arm joints and coupled four-bar elbow mechanism. |
| ![Rail-axis perspective](../media/physical-prototype/03_rail_axis_perspective.jpg) | Perspective of the rail axis and carriage. |

## Initial design references

![AI-generated concept board](../media/design-references/01_ai_concept_board.webp)

*AI-generated concept illustration supplied during early concept development; not an as-built design.*

![Supplied CAD assembly reference](../media/design-references/02_supplied_static_cad_assembly.webp)

*Static sourced CAD assembly reference. It was not supplied with motion mates/constraints and is not a validated articulated simulation.*

## Development and assembly

![Early physical assembly](../media/development/01_early_physical_assembly.webp)

*Early assembly stage, before the final presentation configuration shown above.*

## Electronics and wiring

![ESP32 pinout reference](../media/electronics/01_esp32_pinout_reference_card.webp)

*Pinout reference card used during wiring; final firmware source and build guide take precedence.*

![Control enclosure](../media/electronics/02_control_enclosure.webp)

*Control electronics gathered into the project enclosure during development; not proof that every pictured subsystem was commissioned together.*

![Perfboard wiring](../media/electronics/03_perfboard_wiring_closeup.webp)

*Close-up of the perfboard wiring and soldered interconnections.*

## Component reference

![Generic limit-switch contact reference](../media/component-references/01_limit_switch_contact_reference.webp)

*Generic COM/NO/NC contact-state illustration, not a photograph of the installed switch or evidence of a second end switch.*

## Laptop-side simulator — separate interaction states

The three screenshots below are intended to show **different moments** in the interface rather than repeating the same dashboard view:

1. **Dashboard overview:** application layout, robot visualization and status area.
2. **Pending pose preview:** candidate movement is displayed before the command is sent; the ghost/shadow overlay distinguishes the proposed configuration from the current pose.
3. **Confirmation controls:** the operator can approve the pending pose or cancel it before command submission.

![V23 dashboard overview](../media/simulator/01_v23_dashboard_overview.png)

![V23 pending pose preview with movement ghost](../media/simulator/02_v23_pending_pose_preview.png)

![V23 approve/cancel confirmation state](../media/simulator/03_v23_confirmation_controls.png)

[Watch the complete simulator walkthrough](../media/simulator/t2_v23_simulator_walkthrough.webm)

**Evidence boundary:** screenshots and video are captured in offline `--demo` mode. The demo does not connect to the ESP32 or move the physical robot. These images establish the software UI and its preview/confirmation workflow only. For the capture procedure and technical notes, see [Simulator visual evidence](SIMULATOR_DEMO_MEDIA.md).
