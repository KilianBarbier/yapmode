"""Page de réglages de YapMode : serveur local, bibliothèque standard seulement.

Usage : python server.py [--config CHEMIN] [--no-open]
"""
import argparse
import json
import os
import secrets
import sys
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
TIMEOUT_S = 30 * 60
MAX_BODY = 256 * 1024
MAX_ITEMS = 200
MAX_ITEM_LEN = 80

LEVELS = {"familiarite": 75, "absurde": 75, "sarcasme": 30, "humour_noir": 20, "grossierete": 0}
DEFAULTS = {
    "version": 1,
    "frequency": 15,
    "levels": LEVELS,
    "target": "code",
    "banned_fields": [],
    "banned_words": [],
    "favorite_topics": [],
    "critical_guard": True,
}


def number(value, default, maximum):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return default
    try:
        return max(0, min(maximum, round(value)))
    except (ValueError, OverflowError):  # NaN, Infinity
        return default


def strings(value):
    result, seen = [], set()
    for item in value if isinstance(value, list) else []:
        if not isinstance(item, str):
            continue
        item = " ".join(item.split())[:MAX_ITEM_LEN]
        if item and item.casefold() not in seen:
            seen.add(item.casefold())
            result.append(item)
    return result[:MAX_ITEMS]


def clean(raw):
    """Ramène n'importe quelle entrée à une config valide."""
    raw = raw if isinstance(raw, dict) else {}
    levels = raw.get("levels") if isinstance(raw.get("levels"), dict) else {}
    guard = raw.get("critical_guard")
    return {
        "version": 1,
        "frequency": number(raw.get("frequency"), DEFAULTS["frequency"], 15),
        "levels": {k: number(levels.get(k), d, 100) for k, d in LEVELS.items()},
        "target": "user" if raw.get("target") == "user" else "code",
        "banned_fields": strings(raw.get("banned_fields")),
        "banned_words": strings(raw.get("banned_words")),
        "favorite_topics": strings(raw.get("favorite_topics")),
        "critical_guard": guard if isinstance(guard, bool) else True,
    }


def load(path):
    try:
        return clean(json.loads(path.read_text(encoding="utf-8-sig")))
    except (OSError, ValueError):
        return clean({})


def save(path, config):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def make_handler(config_path, token, finish):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def reply(self, status, body, kind="application/json"):
            data = body.encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", kind + "; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Frame-Options", "DENY")
            self.end_headers()
            self.wfile.write(data)

        def local(self):
            # Refuse un autre nom d'hôte pointé vers cette machine (DNS rebinding).
            return self.headers.get("Host") == f"127.0.0.1:{self.server.server_port}"

        def do_GET(self):
            if not self.local() or self.path != "/":
                return self.reply(404, "{}")
            state = {"token": token, "config": load(config_path), "defaults": DEFAULTS}
            blob = json.dumps(state, ensure_ascii=False).replace("<", "\\u003c")
            page = (HERE / "page.html").read_text(encoding="utf-8")
            self.reply(200, page.replace("__STATE__", blob), "text/html")

        def do_POST(self):
            sent = self.headers.get("X-Token", "")
            if not self.local() or not secrets.compare_digest(sent.encode(), token.encode()):
                return self.reply(403, '{"error": "accès refusé"}')
            if self.path == "/cancel":
                self.reply(200, "{}")
                return finish("cancelled")
            if self.path != "/save":
                return self.reply(404, "{}")
            try:
                size = int(self.headers.get("Content-Length", 0))
                if not 0 < size <= MAX_BODY:
                    raise ValueError("taille")
                raw = json.loads(self.rfile.read(size))
                if not isinstance(raw, dict):
                    raise ValueError("objet attendu")
            except ValueError:
                return self.reply(400, '{"error": "réglages illisibles"}')
            try:
                save(config_path, clean(raw))
            except OSError as error:
                return self.reply(500, json.dumps({"error": str(error)}))
            self.reply(200, "{}")
            finish("saved")

    return Handler


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=Path, default=Path.home() / ".claude" / "yapmode.json")
    parser.add_argument("--no-open", action="store_true")
    args = parser.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    done = threading.Event()
    result = ["timeout"]

    def finish(status):
        result[0] = status
        done.set()

    server = ThreadingHTTPServer(
        ("127.0.0.1", 0), make_handler(args.config, secrets.token_urlsafe(24), finish))
    server.daemon_threads = False  # laisse partir la dernière réponse avant de quitter
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{server.server_port}/"
    print(url, flush=True)
    if not args.no_open:
        webbrowser.open(url)
    try:
        done.wait(TIMEOUT_S)
    except KeyboardInterrupt:
        result[0] = "cancelled"
    server.shutdown()
    server.server_close()
    print(result[0], flush=True)


if __name__ == "__main__":
    main()
