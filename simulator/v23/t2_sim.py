"""T2 V23 laptop-hosted CAD simulator and ESP32 dashboard bridge.

Run `python t2_sim.py` with a compatible T2 ESP32 access point reachable at
192.168.4.1, or use `python t2_sim.py --demo` without connecting to hardware.

The compressed JavaScript, CAD preview mesh and sanitised dashboard reference
sketch are distributed beside this file. See README.md for version boundaries.
"""
import gzip
import json
import re
import sys
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit, parse_qs, urlencode
from urllib.request import urlopen
from urllib.error import HTTPError

HERE = Path(__file__).resolve().parent
REFERENCE_FIRMWARE = HERE / "dashboard_reference.ino.gz"
CAD_ARCHIVE = HERE / "cad_preview.json.gz"
ROBOT = "http://192.168.4.1"
DEMO = "--demo" in sys.argv
ROUTES = {"/status", "/fk", "/ik", "/pose", "/motor", "/goto", "/keepalive"}
ESP_LOCK = threading.Lock()
rail = {"mm": 55.0, "target": 55.0, "t": time.monotonic()}


def firmware_text():
    return gzip.decompress(REFERENCE_FIRMWARE.read_bytes()).decode("utf-8")


def demo_status():
    """Simulate rail motion at an arbitrary demo-only speed of 100 mm/s."""
    now = time.monotonic()
    step = 100 * (now - rail["t"])
    rail["t"] = now
    rail["mm"] += max(-step, min(step, rail["target"] - rail["mm"]))
    moving = rail["mm"] != rail["target"]
    return {
        "count": 0,
        "homed": True,
        "motorRunning": moving,
        "goToActive": moving,
        "homePressed": False,
        "railMm": round(rail["mm"], 2),
    }


def demo_command(path, query):
    demo_status()
    if path == "/goto":
        values = query.get("mm")
        if not values:
            raise ValueError("missing mm")
        target = float(values[0])
        if not (target == target and abs(target) != float("inf")):
            raise ValueError("invalid rail target")
        rail["target"] = max(0.0, min(905.0, target))
    elif path == "/motor":
        values = query.get("dir")
        direction = values[0] if values else "stop"
        rail["target"] = {"away": 905.0, "home": 55.0}.get(direction, rail["mm"])


def page():
    firmware = firmware_text()
    match = re.search(r'R"HTML\((.*?)\)HTML"', firmware, re.S)
    if not match:
        raise RuntimeError("Could not find the embedded dashboard HTML in dashboard_reference.ino")
    html = match.group(1)
    limits = {}
    for key, prefix in (("b", "BASE"), ("s", "SHOULDER"), ("e", "ELBOW")):
        lower = re.search(rf"\bconst\s+int\s+{prefix}_MIN\s*=\s*(-?\d+)", firmware)
        upper = re.search(rf"\bconst\s+int\s+{prefix}_MAX\s*=\s*(-?\d+)", firmware)
        if not lower or not upper:
            raise RuntimeError(f"Could not read {prefix} command limits from dashboard_reference.ino")
        limits[key] = [int(lower.group(1)), int(upper.group(1))]

    starts = {}
    for key, name in (("b", "BASE"), ("s", "SHOULDER"), ("e", "ELBOW")):
        start = re.search(rf"\bconst\s+double\s+REST_{name}_DEG\s*=\s*([\d.]+)", firmware)
        if not start:
            raise RuntimeError(f"Could not read REST_{name}_DEG from dashboard_reference.ino")
        starts[key] = float(start.group(1))

    clearance_match = re.search(
        r"shoulderDeg\s*>=\s*([\d.]+)\s*&&\s*elbowDeg\s*>\s*([\d.]+)", firmware
    )
    clearance = (
        {
            "shoulder_at_or_above": float(clearance_match.group(1)),
            "elbow_max": float(clearance_match.group(2)),
        }
        if clearance_match
        else None
    )
    config = (
        "<script>window.T2_LIMITS = " + json.dumps(limits) + ";\n"
        + "window.T2_START = " + json.dumps(starts) + ";\n"
        + "window.T2_CLEARANCE = " + json.dumps(clearance) + ";</script>\n"
    )
    return html.replace("</body>", config + '<script src="/sim.js"></script>\n</body>')


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, code, body, kind="text/plain", source="bridge"):
        data = body.encode() if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("X-T2-Source", source)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        url = urlsplit(self.path)
        if url.path == "/":
            try:
                return self.reply(200, page(), "text/html")
            except (OSError, RuntimeError, EOFError) as exc:
                return self.reply(500, f"Could not load simulator page: {exc}")
        if url.path == "/sim.js":
            try:
                return self.reply(200, gzip.decompress((HERE / "sim.js.gz").read_bytes()), "application/javascript")
            except (OSError, EOFError) as exc:
                return self.reply(500, f"Could not load simulator JavaScript: {exc}")
        if url.path == "/cad.json":
            try:
                cad = gzip.decompress(CAD_ARCHIVE.read_bytes())
            except (OSError, EOFError) as exc:
                return self.reply(500, f"Could not read compressed CAD mesh: {exc}")
            return self.reply(200, cad, "application/json")
        if url.path not in ROUTES:
            return self.reply(404, "Not found")

        if DEMO:
            try:
                demo_command(url.path, parse_qs(url.query))
                return self.reply(200, json.dumps(demo_status()), "application/json", source="demo")
            except (KeyError, ValueError, IndexError) as exc:
                return self.reply(400, f"Invalid demo request: {exc}")

        forward_path = self.path
        if url.path == "/pose":
            try:
                firmware = firmware_text()
                limits = {}
                query = parse_qs(url.query)
                for key, prefix in (("b", "BASE"), ("s", "SHOULDER"), ("e", "ELBOW")):
                    lower_match = re.search(rf"\bconst\s+int\s+{prefix}_MIN\s*=\s*(-?\d+)", firmware)
                    upper_match = re.search(rf"\bconst\s+int\s+{prefix}_MAX\s*=\s*(-?\d+)", firmware)
                    if not lower_match or not upper_match:
                        raise ValueError(f"missing {prefix} limit in reference sketch")
                    lower = int(lower_match.group(1))
                    upper = int(upper_match.group(1))
                    values = query.get(key)
                    if not values:
                        raise ValueError(f"missing {key}")
                    value = float(values[0])
                    if not (value == value and abs(value) != float("inf")):
                        raise ValueError(f"invalid {key}={values[0]}")
                    rounded = int(round(value))
                    if abs(value - rounded) > 1e-6 or value < lower or value > upper:
                        return self.reply(422, f"Joint {key}={value:g} outside V23 reference range {lower}..{upper}")
                    limits[key] = rounded

                clearance = re.search(
                    r"shoulderDeg\s*>=\s*([\d.]+)\s*&&\s*elbowDeg\s*>\s*([\d.]+)", firmware
                )
                if clearance and limits["s"] >= float(clearance.group(1)) and limits["e"] > float(clearance.group(2)):
                    return self.reply(
                        422,
                        f"Pose violates V23 reference clearance rule: shoulder >= {clearance.group(1)} requires elbow <= {clearance.group(2)}",
                    )
                forward_path = "/pose?" + urlencode(limits)
                print(f"POSE FORWARD {forward_path} (V23 reference limits + clearance validated)", flush=True)
            except (AttributeError, TypeError, ValueError) as exc:
                return self.reply(400, f"Invalid joint command: {exc}")

        quick = (url.path == "/keepalive") or (url.path == "/motor" and "dir=stop" in url.query)
        if not quick:
            ESP_LOCK.acquire()
        try:
            error = None
            for attempt in (1, 2):
                try:
                    with urlopen(ROBOT + forward_path, timeout=4) as response:
                        body = response.read()
                        code = response.status
                    break
                except HTTPError as exc:
                    code, body = exc.code, exc.read()
                    break
                except OSError as exc:
                    error = exc
                    time.sleep(0.2)
            else:
                code, body = 502, f"ESP32 not reachable: {error}".encode()
            if url.path != "/status":
                print(f"{forward_path} -> {code} {body[:120]!r}", flush=True)
            self.reply(code, body, source="bridge" if code == 502 and error else "esp32")
        finally:
            if not quick:
                ESP_LOCK.release()


if __name__ == "__main__":
    required = [REFERENCE_FIRMWARE, CAD_ARCHIVE, HERE / "sim.js.gz"]
    missing = [p.name for p in required if not p.is_file()]
    if missing:
        raise SystemExit("Missing simulator files: " + ", ".join(missing))
    server = ThreadingHTTPServer(("127.0.0.1", 8000), Handler)
    print("Open http://localhost:8000", "(DEMO, robot not used)" if DEMO else "")
    webbrowser.open("http://localhost:8000")
    server.serve_forever()
