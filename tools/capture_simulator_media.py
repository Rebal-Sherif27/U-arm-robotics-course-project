#!/usr/bin/env python3
"""Capture reproducible visual evidence from the T2 V23 simulator in OFFLINE demo mode.

This script never connects to the ESP32. It launches t2_sim.py --demo, records the
browser UI, and saves screenshots plus a short WebM walkthrough under media/simulator.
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
    # The server's webbrowser.open() call is intentionally suppressed in headless capture.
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

            # The demo-only endpoint animates a synthetic rail position. This is
            # intentionally not a physical measurement or ESP32 command.
            page.evaluate("() => fetch('/motor?dir=away').then(response => response.status)")
            page.wait_for_timeout(3000)
            page.screenshot(
                path=str(OUTPUT_DIR / "02_v23_offline_rail_motion.png"),
                full_page=True,
            )

            # Return the offline demonstration to its initial rail position.
            page.evaluate("() => fetch('/motor?dir=home').then(response => response.status)")
            page.wait_for_timeout(3000)

            video = page.video
            context.close()
            if video is not None:
                video_source = Path(video.path())
            browser.close()

        if video_source and video_source.is_file():
            destination = OUTPUT_DIR / "t2_v23_simulator_walkthrough.webm"
            shutil.copy2(video_source, destination)
        else:
            raise RuntimeError("Playwright did not produce the simulator walkthrough video.")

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
