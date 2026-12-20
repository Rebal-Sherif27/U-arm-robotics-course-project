"""T2 V23 laptop-hosted CAD simulator and ESP32 dashboard bridge.

Run `python t2_sim.py --demo` to preview the laptop-side interface without
connecting to the robot. Demo rail movement is synthetic.

The browser dashboard, V23 configuration and decimated CAD mesh are packaged
in v23_web_assets.zip beside this script. No Arduino sketch is included here.
"""
import gzip
import json
import math
import sys
import threading
import time
import webbrowser
import zipfile
from functools import lru_cache
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit, parse_qs, urlencode
from urllib.request import urlopen
from urllib.error import HTTPError

HERE = Path(__file__).resolve().parent
ASSET_BUNDLE = HERE / "v23_web_assets.zip"
ROBOT = "http://192.168.4.1"
DEMO = "--demo" in sys.argv
ROUTES = {"/status", "/fk", "/ik", "/pose", "/motor", "/goto", "/keepalive"}
ESP_LOCK = threading.Lock()
rail = {"mm": 55.0, "target": 55.0, "t": time.monotonic()}


@lru_cache(maxsize=8)
def asset_bytes(name):
    """Read a named asset from the packaged ZIP without extracting files."""
    try:
        with zipfile.ZipFile(ASSET_BUNDLE) as archive:
            return archive.read(name)
    except (OSError, KeyError, zipfile.BadZipFile) as exc:
        raise RuntimeError(f"Could not read {name!r} from {ASSET_BUNDLE.name}: {exc}") from exc


CONFIG = json.loads(asset_bytes("sim_config.json").decode("utf-8"))


def demo_status():
    """Simulate rail movement at an arbitrary demo-only speed of 100 mm/s."""
    now = time.monotonic()
    step = 100 * (now - rail["t"])
    rail["t"] = now
    rail["mm"] += max(-step, min(step, rail["target"] - rail["mm"]))
    moving = abs(rail["mm"] - rail["target"]) > 1e-3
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
        if not math.isfinite(target):
            raise ValueError("invalid rail target")
        rail["target"] = max(0.0, min(905.0, target))
    elif path == "/motor":
        values = query.get("dir")
        direction = values[0] if values else "stop"
        rail["target"] = {"away": 905.0, "home": 55.0}.get(direction, rail["mm"])


def page():
    try:
        html = gzip.decompress(asset_bytes("dashboard.html.gz")).decode("utf-8")
    except (RuntimeError, EOFError, UnicodeDecodeError) as exc:
        raise RuntimeError(f"Could not load dashboard HTML: {exc}") from exc
    settings = (
        "<script>window.T2_LIMITS = " + json.dumps(CONFIG["limits"]) + ";\n"
        + "window.T2_START = " + json.dumps(CONFIG["start"]) + ";\n"
        + "window.T2_CLEARANCE = " + json.dumps(CONFIG["clearance"]) + ";</script>\n"
    )
    return html.replace("</body>", settings + '<script src="/sim.js"></script>\n</body>')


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
            except RuntimeError as exc:
                return self.reply(500, str(exc))
        if url.path == "/sim.js":
            try:
                js = gzip.decompress(asset_bytes("sim.js.gz"))
            except (RuntimeError, EOFError) as exc:
                return self.reply(500, f"Could not load simulator JavaScript: {exc}")
            return self.reply(200, js, "application/javascript")
        if url.path == "/cad.json":
            try:
                cad = gzip.decompress(asset_bytes("cad_preview.json.gz"))
            except (RuntimeError, EOFError) as exc:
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
                query = parse_qs(url.query)
                values = {}
                for key in ("b", "s", "e"):
                    raw = query.get(key)
                    if not raw:
                        raise ValueError(f"missing {key}")
                    value = float(raw[0])
                    if not math.isfinite(value):
                        raise ValueError(f"invalid {key}={raw[0]}")
                    rounded = int(round(value))
                    lower, upper = CONFIG["limits"][key]
                    if abs(value - rounded) > 1e-6 or not lower <= value <= upper:
                        return self.reply(422, f"Joint {key}={value:g} outside V23 reference range {lower}..{upper}")
                    values[key] = rounded
                clearance = CONFIG.get("clearance")
                if clearance and values["s"] >= clearance["shoulder_at_or_above"] and values["e"] > clearance["elbow_max"]:
                    return self.reply(
                        422,
                        "Pose violates V23 reference clearance rule: "
                        f"shoulder >= {clearance['shoulder_at_or_above']} requires elbow <= {clearance['elbow_max']}",
                    )
                forward_path = "/pose?" + urlencode(values)
            except (TypeError, ValueError, KeyError) as exc:
                return self.reply(400, f"Invalid joint command: {exc}")

        # The ESP32 web server handles one request at a time. Keep STOP and
        # watchdog keepalive requests out of the ordinary request queue.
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
    if not ASSET_BUNDLE.is_file():
        raise SystemExit(f"Missing simulator asset bundle: {ASSET_BUNDLE.name}")
    try:
        for name in ("dashboard.html.gz", "sim.js.gz", "cad_preview.json.gz", "sim_config.json"):
            asset_bytes(name)
    except RuntimeError as exc:
        raise SystemExit(str(exc)) from exc
    server = ThreadingHTTPServer(("127.0.0.1", 8000), Handler)
    print("Open http://localhost:8000", "(DEMO, robot not used)" if DEMO else "")
    webbrowser.open("http://localhost:8000")
    server.serve_forever()
