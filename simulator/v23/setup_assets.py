"""Rebuild the V23 simulator ZIP from the GitHub-safe Base64 segments.

Run once from this directory:
    python setup_assets.py

The original binary bundle is reconstructed locally and validated before use.
"""
import base64
import binascii
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSET_DIR = HERE / "assets"
OUTPUT = HERE / "v23_web_assets.zip"
PARTS = sorted(ASSET_DIR.glob("v23_web_assets.zip.b64.part*"))
REQUIRED = {
    "dashboard.html.gz",
    "sim.js.gz",
    "cad_preview.json.gz",
    "sim_config.json",
}


def main() -> None:
    if not PARTS:
        raise SystemExit("No .b64.part files found in simulator/v23/assets/")
    encoded = "".join(path.read_text(encoding="ascii").strip() for path in PARTS)
    try:
        payload = base64.b64decode(encoded, validate=True)
    except (binascii.Error, ValueError) as exc:
        raise SystemExit(f"Invalid Base64 asset segments: {exc}") from exc

    OUTPUT.write_bytes(payload)
    try:
        with zipfile.ZipFile(OUTPUT) as archive:
            bad_member = archive.testzip()
            members = set(archive.namelist())
    except zipfile.BadZipFile as exc:
        OUTPUT.unlink(missing_ok=True)
        raise SystemExit(f"Reconstructed file is not a valid ZIP: {exc}") from exc

    if bad_member:
        OUTPUT.unlink(missing_ok=True)
        raise SystemExit(f"ZIP integrity check failed for: {bad_member}")
    missing = REQUIRED - members
    if missing:
        OUTPUT.unlink(missing_ok=True)
        raise SystemExit("ZIP is missing required assets: " + ", ".join(sorted(missing)))
    print(f"Rebuilt and validated {OUTPUT.name} ({len(payload):,} bytes).")
    print("Next: python t2_sim.py --demo")


if __name__ == "__main__":
    main()
