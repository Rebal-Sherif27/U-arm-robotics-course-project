# Simulator visual evidence

This guide explains how to regenerate the V23 screenshots and walkthrough from the checked-in laptop simulator. The capture uses Playwright and the simulator's local offline mode; it does not connect to or command the physical ESP32.

## Capture the media locally

From the repository root:

```bash
python -m pip install playwright
python -m playwright install chromium
python tools/capture_simulator_media.py
```

The script starts `simulation/laptop-v23/t2_sim.py --demo`, opens the application in a headless Chromium browser and writes media into `media/simulator/`.

## Required evidence set

| Output | Purpose |
|---|---|
| `01_v23_dashboard_overview.png` | Establishes the overall app layout and CAD view. |
| `02_v23_pending_pose_preview.png` | Shows a candidate pose before approval and movement ghost/shadow. |
| `03_v23_confirmation_controls.png` | Shows the pending decision state, including Approve and Cancel controls. |
| `t2_v23_simulator_walkthrough.webm` | Shows the interaction sequence, avoiding repeated static frames. |

The capture script should verify that the pending pose and confirmation controls are visible before saving those screenshots. It should fail with a clear diagnostic if the confirmation UI cannot be reached; it must not quietly substitute an unrelated rail-motion screenshot.

## Automated workflow

The GitHub Actions workflow `.github/workflows/capture-simulator-demo.yml` should be manually runnable with `workflow_dispatch` and run when the capture script, documentation or V23 simulator package changes. It installs Playwright/Chromium, captures the images/video and uploads them as a workflow artifact. Generated media should be visually reviewed before being committed to the repository.

## Interpretation limits

Offline demo mode is a UI demonstration. Any rail movement is synthetic (the demo server uses a locally simulated rail position at an arbitrary 100 mm/s). It does not contact the ESP32, command the physical robot, measure motor performance, prove full-stroke travel, establish rail calibration or validate collision safety.

Use these captures to demonstrate the laptop interface and operator preview sequence. Use physical prototype photos separately for hardware evidence. Do not label the offline rail animation as a recording of physical robot motion.
