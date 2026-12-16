"""Local LAN playback for the three-slot DAT programs."""
from http.server import ThreadingHTTPServer
import json

from designer import FRAME_MS, Handler, LiveOutput, ROOT
from floodlight_programs import NAMES, program_request


def load_frames(name):
    request = program_request(name)
    rgb = request['rgb']
    width = 6 * len(request['slots'])
    indices = ((timestamp // 40) * width for timestamp in range(0, request['frames'] * 40, FRAME_MS))
    return [rgb[index:index + width] for index in indices]


class PlayerHandler(Handler):
    def do_GET(self):
        if self.path == '/':
            page = ROOT / 'designer/three-slot-player.html'
            self.send_data(200, 'text/html; charset=utf-8', page.read_bytes())
        elif self.path == '/programs':
            self.send_data(200, 'application/json', self.server.programs)
        else:
            super().do_GET()


if __name__ == '__main__':
    programs = [{'name': name, 'frames': load_frames(name)} for name in NAMES]
    with ThreadingHTTPServer(('127.0.0.1', 8766), PlayerHandler) as server:
        server.programs = json.dumps(programs).encode()
        server.live = LiveOutput()
        print('Three-slot LAN test: http://127.0.0.1:8766', flush=True)
        try:
            server.serve_forever()
        finally:
            server.live.close()
