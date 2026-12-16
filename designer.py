"""Local browser editor and LEDEasy import bundle builder."""
import argparse
import csv
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from io import BytesIO, StringIO
import json
from ipaddress import IPv4Address
from pathlib import Path
import re
import socket
import subprocess
from threading import Lock, Thread, Event
from time import monotonic
from tempfile import NamedTemporaryFile, TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

from avi import video
from floodlight_programs import NAMES, program_slots

ROOT = Path(__file__).resolve().parent
STATIC = ROOT / 'designer'
DXF_REFERENCE = ROOT / 'library/LEDEasy-Suruchi-Trial/Suruchi-Design-B-32s-Import.dxf'
# Project-002's isolated DAT programs use sixteen mirrored rows at 20 fps.
ROW_BYTES, ROWS, FRAME_MS = 1536, 16, 50
SECOND_BANK_OFFSET = 512
CONTROLLER_ROWS = ROOT / 'controller-rows.json'
ARTNET_TARGET = ('192.168.1.80', 6454)
FILES = {'/': ('index.html', 'text/html'), '/app.js': ('app.js', 'text/javascript'),
         '/style.css': ('style.css', 'text/css')}


def layout_dxf(port_points, height):
    lines = DXF_REFERENCE.read_bytes().decode('latin1').splitlines()
    pairs = list(zip(lines[::2], lines[1::2]))
    start = next(i + 1 for i, pair in enumerate(pairs)
                 if pair[1] == 'ENTITIES' and pairs[i - 1][1] == 'SECTION')
    end = next(i for i in range(start, len(pairs)) if pairs[i][1] == 'ENDSEC')
    entities = []
    handle = 0xF0000

    def entity(kind, subclass, props):
        nonlocal handle
        entities.extend([(0, kind), (5, f'{handle:X}'), (330, '1F'),
                         (100, 'AcDbEntity'), (8, '0'), (100, subclass), *props])
        handle += 1

    def line(a, b):
        entity('LINE', 'AcDbLine', [(10, a[0]), (20, a[1]), (30, 0),
                                     (11, b[0]), (21, b[1]), (31, 0)])

    for slot, pixels in port_points:
        points = [(850 + (x - 1) * 10, 1600 + (height - 1 - y) * 10) for x, y in pixels]
        for x, y in points:
            entity('CIRCLE', 'AcDbCircle', [(10, x), (20, y), (30, 0), (40, 1.2)])
        for a, b in zip(points, points[1:]):
            line(a, b)
        x, y = points[0]
        lead = (x, y + 50)
        line(lead, (x, y))
        entity('MTEXT', 'AcDbMText', [(10, x - 1), (20, lead[1] + 2), (30, 0),
                                     (40, 2), (41, 20), (71, 1), (72, 5),
                                     (1, f'C1-P{slot}'), (73, 1), (44, 1.0)])
    result = []
    for code, value in pairs[:start] + entities + pairs[end:]:
        code = int(code)
        result.extend([f'{code:3d}', f'{int(value):6d}' if code in (71, 72, 73) else str(value)])
    return ('\r\n'.join(result) + '\r\n').encode('latin1')


def read_program(request):
    slots = request['slots']
    frame_count = request['frames']
    if type(frame_count) is not int or not 1 <= frame_count <= 500:
        raise ValueError('Choose 1 to 500 frames.')
    if not 1 <= len(slots) <= 8:
        raise ValueError('Configure 1 to 8 controller slots.')
    port_points = []
    seen = set()
    mapping = StringIO()
    writer = csv.writer(mapping)
    writer.writerow(['slot', 'light', 'light_pixel', 'slot_pixel', 'protocol',
                     'first_dmx_channel', 'last_dmx_channel', 'video_x', 'video_y'])
    locations = []
    for column, slot in enumerate(slots, 1):
        number, counts, mode = slot['number'], slot['counts'], slot['mode']
        if type(number) is not int or not 1 <= number <= 8 or number in seen:
            raise ValueError('Use unique slot numbers from 1 to 8.')
        seen.add(number)
        if not 1 <= len(counts) <= 64 or any(type(n) is not int or not 1 <= n <= 1024 for n in counts):
            raise ValueError(f'Check the light and pixel counts on slot {number}.')
        if sum(counts) > 1024:
            raise ValueError(f'Slot {number} exceeds the editor limit of 1,024 pixels.')
        if mode not in ('SPI', 'DMX RGB', 'DMX RGBW'):
            raise ValueError('Unknown pixel protocol.')
        channels = {'SPI': 0, 'DMX RGB': 3, 'DMX RGBW': 4}[mode]
        start = slot['start']
        if channels and (type(start) is not int or start < 1 or start - 1 + sum(counts) * channels > 512):
            raise ValueError(f'Slot {number} exceeds DMX channel 512.')
        points = []
        for light, count in enumerate(counts, 1):
            for pixel in range(1, count + 1):
                address = len(points) + 1
                first = start + (address - 1) * channels if channels else ''
                last = first + channels - 1 if channels else ''
                points.append((column, address))
                writer.writerow([number, light, pixel, address, mode, first, last, column, address])
        locations.extend(points)
        port_points.append((number, points))

    width = len(slots) + 1
    height = max(y for _, y in locations) + 1
    colors = bytes.fromhex(request['rgb'])
    if len(colors) != frame_count * len(locations) * 3:
        raise ValueError('The animation does not match the pixel map.')
    return frame_count, width, height, colors, port_points, locations, mapping.getvalue()


def dat_filename(name):
    if not isinstance(name, str):
        raise ValueError('Enter a DAT filename.')
    name = name.strip()
    if name.lower().endswith('.dat'):
        name = name[:-4].rstrip()
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9 _-]{0,79}', name):
        raise ValueError('Use 1–80 characters: letters, numbers, spaces, hyphens or underscores.')
    if re.fullmatch(r'CON|PRN|AUX|NUL|(?:COM|LPT)[1-9]', name, re.I):
        raise ValueError('Choose a filename Windows can save.')
    return name + '.dat'


def controller_rows():
    if not CONTROLLER_ROWS.exists():
        return {str(slot): slot for slot in range(1, 9)}, False
    try:
        rows = json.loads(CONTROLLER_ROWS.read_text(encoding='utf-8-sig'))
        validate_controller_rows(rows)
    except (ValueError, OSError) as error:
        raise ValueError('The controller profile needs a unique DAT row from 1 to 16 for each mapped slot.') from error
    return rows, True


def validate_controller_rows(rows):
    if not isinstance(rows, dict) or any(
        slot not in '12345678' or len(slot) != 1 or type(row) is not int or not 1 <= row <= ROWS
        for slot, row in rows.items()
    ) or len(set(rows.values())) != len(rows):
        raise ValueError('Use a different DAT row from 1 to 16 for each mapped slot.')


def save_controller_rows(rows):
    validate_controller_rows(rows)
    with NamedTemporaryFile(mode='w', encoding='utf-8', dir=CONTROLLER_ROWS.parent, delete=False) as stream:
        temporary = Path(stream.name)
        json.dump(rows, stream, indent=2, sort_keys=True)
        stream.write('\n')
    try:
        temporary.replace(CONTROLLER_ROWS)
    finally:
        temporary.unlink(missing_ok=True)


def slot_bytes(slot, fixture=None):
    mode = slot['mode']
    width = 4 if mode == 'DMX RGBW' else 3
    channel = slot['start'] - 1 if mode.startswith('DMX') else 0
    address = 0
    patches = []
    wiring = slot.get('wiring', {})
    if not isinstance(wiring, dict) or any(choice not in ('standard', 'reversed-rgbw', 'bgrw') for choice in wiring.values()):
        raise ValueError('Select a supported pixel order for each light.')
    for light, count in enumerate(slot['counts'], 1):
        order = (0, 1, 2)
        reverse = False
        fixture_width = width
        selected_wiring = wiring.get(str(light))
        if mode == 'DMX RGB' and selected_wiring in ('reversed-rgbw', 'bgrw'):
            raise ValueError(f'Slot {slot["number"]}, light {light} needs a four-channel or SPI setup for this DAT wiring.')
        if selected_wiring == 'reversed-rgbw':
            reverse = True
            fixture_width = 4
        elif selected_wiring == 'bgrw':
            order = (2, 1, 0)
            fixture_width = 4
        elif selected_wiring is None and slot['number'] == 2 and mode == 'DMX RGBW' and count == 30:
            # The 30-pixel strip on this output displayed the red payload as blue.
            order = (2, 1, 0)
        if selected_wiring is None and slot['number'] == 3 and (fixture or mode in ('SPI', 'DMX RGBW')):
            if fixture == 'rigid' or (not fixture and count == 4):
                reverse = True
                fixture_width = 4
            elif fixture == 'flexible' or (not fixture and count == 30):
                order = (2, 1, 0)
                fixture_width = 4
        for pixel in range(count):
            source = address + (count - 1 - pixel if reverse else pixel)
            patches.append((channel, source, order))
            channel += fixture_width
        address += count
    limit = 512 if mode.startswith('DMX') else ROW_BYTES
    if channel > limit:
        raise ValueError(f'Slot {slot["number"]} exceeds the DAT channel capacity.')
    return patches


def live_patch(request):
    _, _, _, _, _, locations, _ = read_program(request)
    offset = 0
    routes = {}
    for slot in request['slots']:
        number = slot['number']
        if slot['mode'] == 'SPI':
            raise ValueError(f'Slot {number} needs DMX RGB or DMX RGBW for the controller’s 250K live mode.')
        patch = slot_bytes(slot)
        full_row = slot.get('datLayout') == 'floodlight-group'
        if full_row:
            if slot['mode'] != 'DMX RGBW' or any(count != 1 for count in slot['counts']):
                raise ValueError('Floodlight group output requires single-pixel DMX RGBW fixtures.')
            _, source, order = patch[0]
            patch = [(channel, source, order) for channel in range(0, 512, 4)]
        routes[number - 1] = [(channel, 3 * (offset + source), order) for channel, source, order in patch]
        offset += sum(slot['counts'])
    return len(locations) * 3, routes


def controller_ip(value):
    if not isinstance(value, str) or not re.fullmatch(r'[0-9]{1,3}(?:\.[0-9]{1,3}){3}', value.strip()):
        raise ValueError('Enter a controller IPv4 address, such as 192.168.1.80.')
    address = IPv4Address('.'.join(str(int(part)) for part in value.strip().split('.')))
    if (address.is_loopback or address.is_multicast or address.is_unspecified
            or int(address) >> 24 in (0, 255) or int(address) & 255 in (0, 255)):
        raise ValueError('Enter a valid controller host address.')
    return str(address)


def connect_controller(value):
    address = controller_ip(value)
    try:
        result = subprocess.run(
            ['powershell.exe', '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File',
             str(ROOT / 'designer-connect.ps1'), address],
            capture_output=True, text=True, errors='replace', timeout=120,
            creationflags=subprocess.CREATE_NO_WINDOW,
        )
    except subprocess.TimeoutExpired as error:
        raise ValueError('Connection timed out. Check the Windows administrator prompt and retry.') from error
    message = result.stdout.strip()
    if result.returncode:
        raise ValueError(message or 'Windows could not check the LAN connection. Check the adapter and retry.')
    return address, message


class LiveOutput:
    def __init__(self, require_connection=False):
        self.target = None if require_connection else ARTNET_TARGET
        self.connecting = False
        self.lock = Lock()
        self.owner = None
        self.closed = Event()
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.worker = Thread(target=self.watch, daemon=True)
        self.worker.start()

    def connect(self, value):
        with self.lock:
            if self.owner is not None or self.connecting:
                raise ValueError('Stop live playback or wait for the current connection attempt.')
            self.connecting = True
            self.target = None
        try:
            address, message = connect_controller(value)
            with self.lock:
                self.target = (address, ARTNET_TARGET[1])
            return {'ip': address, 'message': message}
        finally:
            with self.lock:
                self.connecting = False

    def send(self, universe, channels):
        header = b'Art-Net\0\x00\x50\x00\x0e' + bytes((0, 0, universe, 0, 2, 0))
        self.socket.sendto(header + channels, self.target)

    def handle(self, request):
        owner = request['session']
        if not isinstance(owner, str) or not re.fullmatch(r'[a-f0-9-]{36}', owner):
            raise ValueError('Invalid live preview session.')
        action = request['action']
        if action not in ('start', 'frame', 'stop'):
            raise ValueError('Unknown live preview action.')
        patch = live_patch(request) if action == 'start' else None
        colors = bytes.fromhex(request['rgb']) if action != 'stop' else b''
        with self.lock:
            if self.closed.is_set():
                raise ValueError('The designer is shutting down.')
            if action == 'stop':
                if self.owner == owner:
                    self.blackout()
                return
            if action == 'start':
                if self.target is None or self.connecting:
                    raise ValueError('Connect to the controller before starting a LAN demo.')
                if self.owner is not None:
                    raise ValueError('Stop the current live demo before starting another.')
                self.width, self.routes = patch
            elif self.owner != owner:
                raise ValueError('Live demo ended. Press Play demo to restart it.')
            if len(colors) != self.width:
                raise ValueError('The live frame does not match the fixture layout.')
            self.deadline = monotonic() + 2
            self.owner = owner
            try:
                for universe, patch in self.routes.items():
                    frame = bytearray(512)
                    for channel, source, order in patch:
                        frame[channel:channel + 3] = bytes(colors[source + component] for component in order)
                    self.send(universe, frame)
            except OSError:
                self.blackout()
                raise

    def blackout(self):
        self.owner = None
        for universe in self.routes:
            try:
                self.send(universe, bytes(512))
            except OSError:
                pass

    def watch(self):
        while not self.closed.wait(.2):
            with self.lock:
                if self.owner is not None and monotonic() >= self.deadline:
                    self.blackout()

    def close(self):
        self.closed.set()
        self.worker.join()
        with self.lock:
            if self.owner is not None:
                self.blackout()
            self.socket.close()


def dat_data(request, rows=None):
    frame_count, _, _, colors, _, locations, _ = read_program(request)
    slots = request['slots']
    pixel_count = len(locations)

    def controller_patches(slot, first_pixel, profile=None):
        patch = slot_bytes(slot, profile)
        slot_number = slot['number']
        layout = slot.get('datLayout', 'addressed')
        if layout not in ('addressed', 'floodlight-group'):
            raise ValueError(f'Slot {slot_number} has an unsupported DAT layout.')
        full_row = layout == 'floodlight-group'
        if full_row and (slot['mode'] != 'DMX RGBW' or any(count != 1 for count in slot['counts'])):
            raise ValueError('Full-row floodlight output requires one-pixel DMX RGBW fixtures.')
        slot_two_floodlights = (slot_number == 2 and slot['mode'] == 'DMX RGBW'
                               and all(count == 1 for count in slot['counts']))
        shared = full_row or (slot['mode'] == 'DMX RGBW' and slot['start'] == 1 and (
            (slot_two_floodlights and len(patch) > 1) or slot['counts'] == [1, 1])
            and slot_number in (2, 4))
        if shared:
            first = patch[0]
            width = pixel_count * 3
            for frame in range(frame_count):
                start = frame * width
                rgb = start + (first_pixel + first[1]) * 3
                reference = bytes(colors[rgb + k] for k in first[2])
                for _, source, order in patch[1:]:
                    rgb = start + (first_pixel + source) * 3
                    if bytes(colors[rgb + k] for k in order) != reference:
                        raise ValueError(f'Slot {slot_number} needs the same color on every fixture for group output.')
            patch = [first]
        if full_row:
            _, source, order = patch[0]
            return [(channel, source, order) for channel in range(0, ROW_BYTES, 4)]
        if slot_number != 4 and not slot_two_floodlights:
            return patch
        if any(channel + SECOND_BANK_OFFSET + 3 > ROW_BYTES for channel, _, _ in patch):
            raise ValueError(f'Slot {slot_number} exceeds its available DAT channels.')
        return [(channel + SECOND_BANK_OFFSET, source, order) for channel, source, order in patch]

    if rows is None:
        slot = slots[0]
        fixture = request.get('fixture')
        if len(slots) != 1 or not (
            (slot['number'] == 1 and slot['mode'] == 'DMX RGBW' and fixture is None)
            or (slot['number'] == 3 and slot['mode'] in ('SPI', 'DMX RGBW') and slot['start'] == 1
                and (fixture, slot['counts']) in (('rigid', [4]), ('flexible', [30])))
            or (len(slots) == 1 and slot['number'] == 4 and fixture == 'slot4-check')
        ):
            raise ValueError('Use a supported isolated slot test.')
        patches = controller_patches(slot, 0, fixture)
    else:
        missing = [str(slot['number']) for slot in slots if str(slot['number']) not in rows]
        if missing:
            raise ValueError('The controller profile is missing DAT rows for slot(s) ' + ', '.join(missing) + '.')
        patches = []
        address = 0
        for slot in slots:
            row_offset = (rows[str(slot['number'])] - 1) * ROW_BYTES
            patches.extend((row_offset + channel, address + source, order)
                           for channel, source, order in controller_patches(slot, address))
            address += sum(slot['counts'])

    frames = bytearray()
    if frame_count * 40 % FRAME_MS:
        raise ValueError('The preview duration must align with the 20 fps controller playback.')
    for timestamp in range(0, frame_count * 40, FRAME_MS):
        frame = bytearray(ROW_BYTES if rows is None else ROW_BYTES * ROWS)
        start = (timestamp // 40) * pixel_count * 3
        for channel, address, order in patches:
            rgb = start + address * 3
            frame[channel:channel + 3] = bytes(colors[rgb + component] for component in order)
        frames.extend(frame * ROWS if rows is None else frame)
    return frames


def isolated_dat(request):
    return dat_data(request)


def dat_row_check():
    blank = bytes(ROW_BYTES)
    marker = bytes([24]) * ROW_BYTES
    data = bytearray((marker * ROWS * 40) + (blank * ROWS * 40))
    for row in range(ROWS):
        frame = blank * row + marker + blank * (ROWS - row - 1)
        data.extend(frame * 40)
        data.extend(blank * ROWS * 20)
    return data


def bundle(request):
    frame_count, width, height, colors, port_points, locations, mapping = read_program(request)

    class Frames:
        def __len__(self):
            return frame_count + 1  # LEDEasy end-frame import guard.

        def __iter__(self):
            stride = (width * 3 + 3) & ~3
            offsets = [(height - 1 - y) * stride + x * 3 for x, y in locations]
            for frame in range(frame_count):
                raw = bytearray(stride * height)
                cursor = frame * len(offsets) * 3
                for offset in offsets:
                    raw[offset:offset + 3] = colors[cursor:cursor + 3][::-1]
                    cursor += 3
                yield raw
            yield raw

    output = BytesIO()
    with TemporaryDirectory() as scratch:
        avi = Path(scratch) / 'Pattern.avi'
        video(avi, width, height, Frames())
        with ZipFile(output, 'w', ZIP_DEFLATED) as archive:
            archive.write(avi, 'Pattern.avi')
            archive.writestr('Layout.dxf', layout_dxf(port_points, height))
            archive.writestr('Pixel Map.csv', mapping)
            archive.writestr('Read me.txt', f"""LEDEasy import
1. Create a new Sculpt project with the actual controller model. Import Layout.dxf.
2. Check that the port numbers, pixel counts, and pixel order match Pixel Map.csv.
   The CSV also lists physical DMX addresses. Set these on the fixtures/controller as needed.
3. In Design > Video, import Pattern.avi into an empty timeline. Use {width} x {height}
   with full-frame stretch, nearest-pixel sampling and pixel filtering disabled.
   Import frames 1 through {frame_count}. The file has one extra guard frame.
4. Compare the native playback and address check against the browser preview.
   Save the editable YME, then use LEDEasy Output with the actual controller and IC settings.

The AVI carries RGB. The RGBW map reserves four addresses per pixel.
""")
    return output.getvalue()


class Handler(BaseHTTPRequestHandler):
    def send_data(self, status, mime, data, filename=None, dat_mapping=None):
        self.send_response(status)
        self.send_header('Content-Type', mime)
        self.send_header('Content-Length', str(len(data)))
        if filename:
            self.send_header('Content-Disposition', f'attachment; filename="{filename}"')
        if dat_mapping:
            self.send_header('X-DAT-Mapping', dat_mapping)
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == '/built-in-designs':
            designs = [{'name': name, 'slots': program_slots(name)} for name in NAMES]
            self.send_data(200, 'application/json', json.dumps(designs, separators=(',', ':')).encode())
            return
        if self.path == '/controller-profile':
            try:
                rows, configured = controller_rows()
                data = json.dumps({'rows': rows, 'configured': configured}).encode()
            except ValueError as error:
                self.send_data(400, 'text/plain; charset=utf-8', str(error).encode())
                return
            self.send_data(200, 'application/json', data)
            return
        if self.path == '/dat-row-check':
            self.send_data(200, 'application/octet-stream', dat_row_check(), '43.dat')
            return
        if self.path not in FILES:
            self.send_error(404)
            return
        filename, mime = FILES[self.path]
        self.send_data(200, f'{mime}; charset=utf-8', (STATIC / filename).read_bytes())

    def do_POST(self):
        if self.path not in ('/export', '/export-dat', '/export-controller', '/controller-profile', '/live', '/controller-connect'):
            self.send_error(404)
            return
        if self.headers.get('Content-Type') != 'application/json':
            self.send_error(415)
            return
        try:
            dat_mapping = None
            length = int(self.headers.get('Content-Length', '0'))
            if not 0 < length <= 25_000_000:
                raise ValueError('Invalid export request size.')
            request = json.loads(self.rfile.read(length))
            if self.path == '/controller-connect':
                data = json.dumps(self.server.live.connect(request['ip'])).encode()
                self.send_data(200, 'application/json', data)
                return
            if self.path == '/live':
                self.server.live.handle(request)
                self.send_data(204, 'text/plain', b'')
                return
            if self.path == '/controller-profile':
                rows = request['rows']
                save_controller_rows(rows)
                data = json.dumps({'rows': rows, 'configured': True}).encode()
                mime, filename = 'application/json', None
            elif self.path == '/export-dat':
                data = isolated_dat(request)
                mime = 'application/octet-stream'
                filename = '61.dat' if request.get('fixture') == 'slot4-check' else '42.dat'
            elif self.path == '/export-controller':
                filename = dat_filename(request['filename'])
                rows, verified = controller_rows()
                data = dat_data(request, rows)
                dat_mapping = 'profile' if verified else 'slot-order'
                mime = 'application/octet-stream'
            else:
                data = bundle(request)
                mime, filename = 'application/zip', 'LEDEasy-Import.zip'
        except (KeyError, ValueError, TypeError, OverflowError, OSError) as error:
            self.send_data(400, 'text/plain; charset=utf-8', str(error).encode())
            return
        self.send_data(200, mime, data, filename, dat_mapping)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=8765)
    args = parser.parse_args()
    with ThreadingHTTPServer(('127.0.0.1', args.port), Handler) as server:
        server.live = LiveOutput(require_connection=True)
        print(f'Facade Designer: http://127.0.0.1:{args.port}', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
        finally:
            server.live.close()
