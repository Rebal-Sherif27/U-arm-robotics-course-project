# Photo gallery

This gallery separates the final physical prototype from earlier design references and development evidence. Reference images are not presented as photographs of the finished robot.

## Final physical prototype

These are the three committed photographs of the assembled T2 prototype.

![Full rail assembly](../media/physical-prototype/01_full_rail_assembly.jpg)

![Arm and four-bar linkage](../media/physical-prototype/02_arm_and_four_bar_detail.jpg)

![Rail-axis perspective](../media/physical-prototype/03_rail_axis_perspective.jpg)

## Initial concept and CAD references

The first image is an AI-generated concept illustration supplied during the project. It records the initial idea and is not an as-built drawing.

![AI-generated initial concept reference](../media/design-references/01_ai_concept_board.webp)

The following image is the supplied static CAD assembly reference. It was not supplied with relative-motion mates/constraints and should not be interpreted as a motion-ready or kinematically validated model. The physical arm geometry used in the build came from an existing GrabCAD model; the project work was assembly and integration rather than original mechanical design.

![Supplied static CAD assembly](../media/design-references/02_supplied_static_cad_assembly.webp)

## Development and assembly

This photograph records an early physical assembly stage, before the final presentation state shown above.

![Early physical assembly](../media/development/01_early_physical_assembly.webp)

## Electronics and wiring

The ESP32 pinout card was used as a physical wiring reference. The final firmware pin assignments documented in the build guide remain the source of truth.

![ESP32 pinout reference card](../media/electronics/01_esp32_pinout_reference_card.webp)

The enclosure photograph shows the control electronics gathered into the project box. It is build documentation, not a claim that every pictured subsystem was fully commissioned together in the final demonstration.

![Control enclosure layout](../media/electronics/02_control_enclosure.webp)

The perfboard close-up records the wiring and soldered interconnections during development.

![Perfboard wiring close-up](../media/electronics/03_perfboard_wiring_closeup.webp)

## Laptop-side simulator

The image below is a static CAD-visualisation export generated from the V23 simulator's decimated CAD mesh and transform calibration at an illustrative pose (base 95°, shoulder 145°, elbow 70°, rail coordinate 480 mm). It shows the software-side model, not a measured physical robot pose or a screenshot of live hardware operation.

![T2 V23 laptop-side CAD visualisation](../media/simulator/t2_v23_cad_visualisation.jpg)

The runnable laptop-side dashboard, Python bridge and CAD mesh are in [simulator/v23](../simulator/v23/README.md). Demo mode uses synthetic rail movement.

## Component reference

The limit-switch contact illustration is a generic wiring reference, not a photograph of the installed switch or proof of a separate far-end limit switch.

![Generic limit-switch contact reference](../media/component-references/01_limit_switch_contact_reference.webp)
