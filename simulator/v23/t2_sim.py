"""T2 V23 laptop-hosted CAD simulator and ESP32 dashboard bridge.

Run `python t2_sim.py` with a compatible T2 ESP32 access point reachable at
192.168.4.1, or use `python t2_sim.py --demo` without connecting to hardware.

This distribution includes the browser dashboard HTML and V23 limits as
standalone data files; it does not include an Arduino sketch to flash.
"""
import gzip
import json
import math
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
DASHBOARD_ARCHIVE = HERE / "dashboard.html.gz"
CONFIG_FILE = HERE / "sim_config.json"
CAD_ARCHIVE = HERE / "cad_preview.json.gz"
SIM_JS_ARCHIVE = HERE / "sim.js.gz"
ROBOT = "http://192.168.4.1"
DEMO = "--demo" in sys.argv
ROUTES = {"/status", "/fk", "/ik", "/pose", "/motor", "/goto", "/keepalive"}
ESP_LOCK = threading.Lock()
rail = {"mm": 55.0, "target": 55.0, "t": time.monotonic()}


def load_config():
    try:
        config = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise RuntimeError(f"Could not load simulator settings: {exc}") from exc
    if not all(k in config for k in ("limits", "start", "clearance")):
        raise RuntimeError("sim_config.json is missing required settings")
    return config


CONFIG = load_config()


def demo_status():
    """Simulate rail motion at an arbitrary demo-only speed of 100 mm/s."""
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
        html = gzip.decompress(DASHBOARD_ARCHIVE.read_bytes()).decode("utf-8")
    except (OSError, EOFError, UnicodeDecodeError) as exc:
        raise RuntimeError(f"Could not read compressed dashboard HTML: {exc}") from exc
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
                js = gzip.decompress(SIM_JS_ARCHIVE.read_bytes())
            except (OSError, EOFError) as exc:
                return self.reply(500, f"Could not load simulator JavaScript: {exc}")
            return self.reply(200, js, "application/javascript")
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
    required = [DASHBOARD_ARCHIVE, CONFIG_FILE, CAD_ARCHIVE, SIM_JS_ARCHIVE]
    missing = [path.name for path in required if not path.is_file()]
    if missing:
        raise SystemExit("Missing simulator files: " + ", ".join(missing))
    server = ThreadingHTTPServer(("127.0.0.1", 8000), Handler)
    print("Open http://localhost:8000", "(DEMO, robot not used)" if DEMO else "")
    webbrowser.open("http://localhost:8000")
    server.serve_forever()
