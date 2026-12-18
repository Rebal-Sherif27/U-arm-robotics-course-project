# Final Project Status and Archive Roadmap

## Project closure

T2 was completed and submitted. The physical prototype is treated as frozen for this project version; the remaining work is documentation, source archiving, and portfolio presentation rather than further hardware modification.

The project combined mechanical design and assembly, embedded control, four-bar kinematics, rail encoder integration, numerical motion analysis, and a CAD-based digital twin. Completion of the course project does not mean every planned capability passed physical validation.

## Final status

| Workstream | Supported result | Remaining evidence boundary |
|---|---|---|
| Mechanical arm and rail | Physical prototype assembled and submitted; photographs document the build | Complete as-built dimensions and final revision drawing are not in the repository |
| Servo control | Firmware source contains base, shoulder, elbow, and gripper actuation | Exact deployed sketch and measured joint positions are unknown |
| Rail motor and encoder | Encoder acquisition, homing logic, and later target-count `/goto` source are documented | Rail scales differ between source variants; full-stroke completion remained inconsistent |
| Four-bar FK/IK | Analytical implementation and software round-trip checks reported | Physical endpoint accuracy is not established |
| Jacobian and singularity analysis | 3×4 translational Jacobian and numerical analysis reported | No physical differential-motion validation |
| Workspace | 28,000-sample software workspace survey reported | Not a measured physical reach envelope |
| MoveJ / MoveL | Quintic offline trajectory generation and analysis documented | Physical trajectory tracking is not established |
| CAD digital twin | CAD assembly rendering and browser preview code are represented in the project files | Preview calibration uses assumptions and has no collision checking |
| Integrated pick-and-place | Intended system application | A repeatable, end-to-end hardware-validated cycle is not established |

## Principal observed limitation

The final project record identifies inconsistent completion of the intended rail extension during the scan/return sequence. The inverse-kinematics workflow was assessed as generally functional, but a mathematically valid rail/joint target did not guarantee that the carriage reached the requested physical position.

The available records do not establish an instrumented root cause. The limitation is therefore described as observed behaviour, not assigned an unverified diagnosis.

## Documentation and release work

The following work can improve the archive without changing the submitted hardware:

1. Preserve the exact firmware sketch and compiled upload record used for the submitted ESP32.
2. Publish the matching `t2_sim.py`, `sim.js`, `cad.json`, and local configuration as one versioned release.
3. Make the preview, bridge, and firmware use one joint-limit, rest-pose, and clearance configuration.
4. Resolve the 7,131-versus-7,537 encoder-span discrepancy using the deployed source and existing measured records; do not select a value by convenience.
5. Add the final wiring diagram, power distribution, BOM, and as-built dimensions if they are available.
6. Add raw logs, measured test tables, and a demonstration video only when those records exist and can be labelled accurately.

These are archive/reproducibility improvements, not claims that the submitted robot is being reopened for further physical development.

## Validation record standard

Quantitative performance claims should point to a test record that identifies the hardware revision, firmware/software version, test date, initial reference, command, measured response, acceptance tolerance, and result. Photos of the assembled mechanism establish the build; they do not establish accuracy, repeatability, collision safety, or autonomous task completion.

See [Validation Matrix](VALIDATION_MATRIX.md) for the current claim-by-claim assessment and [Software and Firmware Compatibility](SOFTWARE_COMPATIBILITY.md) for the later bridge/preview mismatch.
