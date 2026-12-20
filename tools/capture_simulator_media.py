#!/usr/bin/env python3
"""Capture the T2 V23 simulator in OFFLINE demo mode.

The script never connects to the ESP32. It captures the overview and attempts
to reach the application's native pending-pose / confirmation state. It fails
rather than writing a generic motion screenshot under a misleading filename.
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
SIM_DIR = ROOT / "simulation" / "laptop-v23"
OUTPUT_DIR = ROOT / "media" / "simulator"
BASE_URL = "http://127.0.0.1:8000"


def wait_for_server(process: subprocess.Popen, timeout: float = 30.0) -> None:
    deadline = time.time() + timeout
    last_error: Exception | None = None
    while time.time() < deadline:
        if process.poll() is not None:
            raise RuntimeError(
                "The V23 demo server exited before becoming ready. "
                "Check that the files in simulation/laptop-v23 are present."
            )
        try:
            with urlopen(BASE_URL + "/status", timeout=2) as response:
                if response.status == 200:
                    return
        except (URLError, TimeoutError, OSError) as exc:
            last_error = exc
            time.sleep(0.25)
    raise TimeoutError(f"V23 demo server did not start: {last_error}")


def main() -> int:
    required = [
        SIM_DIR / "t2_sim.py",
        SIM_DIR / "sim.js.gz",
        SIM_DIR / "cad_preview.json.gz",
        SIM_DIR / "dashboard_reference.ino.gz",
    ]
    missing = [str(path.relative_to(ROOT)) for path in required if not path.is_file()]
    if missing:
        print("Missing V23 simulator files:")
        print("\n".join(f"  - {item}" for item in missing))
        return 2

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Playwright is required. Install it with:")
        print("  python -m pip install playwright")
        print("  python -m playwright install chromium")
        return 2

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env["BROWSER"] = "true"
    server = subprocess.Popen(
        [sys.executable, str(SIM_DIR / "t2_sim.py"), "--demo"],
        cwd=SIM_DIR,
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.STDOUT,
    )

    temporary_video_dir = Path(tempfile.mkdtemp(prefix="t2-v23-video-"))
    video_source: Path | None = None
    try:
        wait_for_server(server)

        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(
                headless=True,
                args=[
                    "--use-gl=angle",
                    "--use-angle=swiftshader",
                    "--enable-webgl",
                    "--ignore-gpu-blocklist",
                    "--disable-dev-shm-usage",
                ],
            )
            context = browser.new_context(
                viewport={"width": 1440, "height": 900},
                record_video_dir=str(temporary_video_dir),
                record_video_size={"width": 1440, "height": 900},
            )
            page = context.new_page()
            page.goto(BASE_URL, wait_until="domcontentloaded", timeout=30000)
            page.wait_for_selector("canvas", timeout=30000)
            page.wait_for_timeout(1800)

            page.screenshot(
                path=str(OUTPUT_DIR / "01_v23_dashboard_overview.png"),
                full_page=True,
            )

            # Inspect the visible controls and accessible labels. This avoids
            # inventing selectors for controls that may not exist in a build.
            visible_labels = page.locator("button:visible").all_text_contents()
            visible_labels = [label.strip() for label in visible_labels if label.strip()]
            print("Visible buttons:", visible_labels)

            # The preview flow is driven by the simulator's own dashboard.
            # Do not issue direct /pose requests here: doing so would bypass the
            # very approval step that these screenshots are meant to document.
            approve = page.get_by_role("button", name="Approve", exact=False)
            cancel = page.get_by_role("button", name="Cancel", exact=False)
            try:
                approve.wait_for(state="visible", timeout=5000)
                cancel.wait_for(state="visible", timeout=5000)
            except Exception as exc:
                raise RuntimeError(
                    "Could not reach the native pending-pose confirmation state. "
                    "The dashboard may require a user input/IK action to create a "
                    "candidate pose. Update this capture script with the verified "
                    "dashboard interaction and selectors; no substitute screenshot "
                    "was saved."
                ) from exc

            page.screenshot(
                path=str(OUTPUT_DIR / "02_v23_pending_pose_preview.png"),
                full_page=True,
            )
            page.screenshot(
                path=str(OUTPUT_DIR / "03_v23_confirmation_controls.png"),
                full_page=True,
            )

            # The operator has already been shown the pending candidate. Capture
            # it in the walkthrough; do not approve it or command robot motion.
            video = page.video
            context.close()
            if video is not None:
                video_source = Path(video.path())
            browser.close()

        if video_source and video_source.is_file():
            shutil.copy2(video_source, OUTPUT_DIR / "t2_v23_simulator_walkthrough.webm")
        else:
            raise RuntimeError("Playwright did not produce the simulator walkthrough.")

        print("Simulator media captured in:")
        for path in sorted(OUTPUT_DIR.iterdir()):
            if path.is_file():
                print(f"  {path.relative_to(ROOT)} ({path.stat().st_size:,} bytes)")
        print("Capture mode: OFFLINE DEMO — no physical robot was commanded.")
        return 0

    finally:
        server.terminate()
        try:
            server.wait(timeout=5)
        except subprocess.TimeoutExpired:
            server.kill()
            server.wait(timeout=5)
        shutil.rmtree(temporary_video_dir, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
