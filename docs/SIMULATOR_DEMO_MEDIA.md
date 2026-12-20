# Simulator visual evidence

The repository includes a laptop-hosted V23 CAD simulator. The screenshots and short
walkthrough linked from the README are generated from the checked-in simulator code,
not reconstructed artwork.

## Capture the media locally

From the repository root:

```bash
python -m pip install playwright
python -m playwright install chromium
python tools/capture_simulator_media.py
```

The script launches `simulation/laptop-v23/t2_sim.py --demo`, opens the local browser
interface, captures two screenshots, and records a short WebM walkthrough. Output is
written to `media/simulator/`.

The GitHub Actions workflow also runs this capture on updates to the simulator package
or capture script and commits the generated files to its working branch.

## Important interpretation

The capture script uses **offline demo mode**. The synthetic rail movement is generated
by the local Python demo server at an arbitrary demonstration speed. It does not contact
the ESP32, command the physical robot, measure motor performance, prove full-stroke
travel, or validate collision safety.

Use the screenshots and video to demonstrate the **software interface and preview
workflow**. Use the physical-prototype photographs separately when presenting hardware
evidence. Do not label the offline demo as a recording of physical robot motion.
