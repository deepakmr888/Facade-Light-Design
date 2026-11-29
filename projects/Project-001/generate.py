"""Render the RSAOMI presentation in a local Chromium browser."""

import argparse
import csv
import io
import json
import secrets
import subprocess
import time
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from struct import unpack_from
from urllib.parse import parse_qs, urlencode, urlsplit


PROJECT = Path(__file__).resolve().parent
ARTIFACTS = {
    "/save-video": "RSAOMI Tricolour Orbit - Single Row.mp4",
    "/save-map": "Washer Cue Map.json",
    "/save-cues": "RGBW Cue Frames.csv",
}
STATIC_FILES = {"/Tricolour Preview.html", "/Tricolour Scene.js"}
FIXTURE_COUNT = 166
FRAME_ROWS = 1121


def boxes(data, start, end):
    """Yield the names and payload ranges of MP4 boxes."""
    while start + 8 <= end:
        size, name = unpack_from(">I4s", data, start)
        header = 8
        if size == 1:
            if start + 16 > end:
                raise ValueError("Truncated MP4 box header")
            size = unpack_from(">Q", data, start + 8)[0]
            header = 16
        elif size == 0:
            size = end - start
        if size < header or start + size > end:
            raise ValueError("Invalid MP4 box size")
        yield name, start + header, start + size
        start += size


def validate(files):
    video = files["/save-video"]
    frames = 0
    if video[4:8] != b"ftyp":
        raise ValueError("Browser did not return an MP4 recording")
    for name, start, end in boxes(video, 0, len(video)):
        if name == b"moof":
            for group, a, b in boxes(video, start, end):
                if group == b"traf":
                    for tag, c, d in boxes(video, a, b):
                        if tag == b"trun" and d - c >= 8:
                            frames += unpack_from(">I", video, c + 4)[0]
    if frames < 1400:
        raise ValueError(
            f"Only {frames} MP4 frames were captured. Keep Chrome or Edge visible "
            "and try again with WebGL and hardware acceleration enabled."
        )
    mapping = json.loads(files["/save-map"])
    fixtures = mapping["fixtures"]
    ids = [fixture["id"] for fixture in fixtures]
    if len(ids) != FIXTURE_COUNT or len(set(ids)) != FIXTURE_COUNT:
        raise ValueError("Unexpected washer mapping")
    reader = csv.reader(io.StringIO(files["/save-cues"].decode("ascii")))
    expected = ["TimeSeconds"] + [f"{name}_{ch}" for name in ids for ch in "RGBW"]
    if next(reader, None) != expected:
        raise ValueError("RGBW columns do not match the washer map")
    rows = 0
    for rows, line in enumerate(reader, 1):
        if len(line) != len(expected) or line[0] != f"{(rows - 1) / 20:.2f}":
            raise ValueError(f"Invalid cue frame at row {rows}")
        if not all(0 <= int(value) <= 255 for value in line[1:]):
            raise ValueError(f"RGBW value out of range at row {rows}")
    if rows != FRAME_ROWS:
        raise ValueError(f"Expected {FRAME_ROWS} cue frames, got {rows}")
    return frames


def render(args):
    output = args.output.resolve()
    conflicts = [name for name in ARTIFACTS.values() if (output / name).exists()]
    if conflicts:
        raise ValueError("Output already exists. Use --output for a new folder.")
    token = secrets.token_urlsafe(24)
    files = {}
    errors = []

    class Handler(SimpleHTTPRequestHandler):
        def __init__(self, *request, **kwargs):
            super().__init__(*request, directory=str(PROJECT), **kwargs)

        def do_GET(self):
            path = urlsplit(self.path).path.replace("%20", " ")
            if path not in STATIC_FILES:
                self.send_error(404)
                return
            super().do_GET()

        def do_POST(self):
            url = urlsplit(self.path)
            if parse_qs(url.query).get("token") != [token]:
                self.send_error(403)
                return
            if url.path not in ARTIFACTS and url.path != "/render-error":
                self.send_error(404)
                return
            try:
                size = int(self.headers.get("Content-Length", "0"))
            except ValueError:
                self.send_error(400)
                return
            if not 0 < size < 100_000_000:
                self.send_error(400)
                return
            data = self.rfile.read(size)
            if len(data) != size:
                self.send_error(400)
                return
            if url.path == "/render-error":
                errors.append(data.decode("utf-8", errors="replace"))
            else:
                files[url.path] = data
            self.send_response(200)
            self.end_headers()

        def log_message(self, *_):
            pass

    with ThreadingHTTPServer(("127.0.0.1", args.port), Handler) as server:
        server.timeout = 0.25
        query = urlencode({"render": token})
        url = f"http://127.0.0.1:{server.server_port}/Tricolour%20Preview.html?{query}"
        print(f"Render URL: {url}", flush=True)
        print("Keep the render tab visible until the MP4 has been saved.", flush=True)
        if args.browser:
            subprocess.Popen([str(args.browser), url])
        elif not args.no_browser and not webbrowser.open(url):
            print("Open the render URL above in Chrome or Edge.", flush=True)
        deadline = time.monotonic() + 200
        while len(files) != len(ARTIFACTS) and not errors:
            if time.monotonic() >= deadline:
                raise ValueError("Browser render timed out. Check the browser tab and retry.")
            server.handle_request()
    if errors:
        raise ValueError(errors[0])
    frames = validate(files)
    output.mkdir(parents=True, exist_ok=True)
    for endpoint, name in ARTIFACTS.items():
        with (output / name).open("xb") as target:
            target.write(files[endpoint])
    print(f"Saved {frames} MP4 frames and {FRAME_ROWS} RGBW cue frames to {output}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    browser = parser.add_mutually_exclusive_group()
    browser.add_argument("--browser", type=Path, help="Path to a Chrome or Edge executable")
    browser.add_argument("--no-browser", action="store_true", help="Print the render URL only")
    parser.add_argument("--output", type=Path, default=PROJECT / "output")
    parser.add_argument("--port", type=int, default=0, help="Fixed loopback port, if needed")
    args = parser.parse_args()
    try:
        render(args)
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(1, f"Render failed: {exc}\n")


if __name__ == "__main__":
    main()
