"""Source recipes for the 37 three-slot floodlight programs."""
from colorsys import hsv_to_rgb
from math import cos, pi

COLORS = {
    'WT': 'FFFFFF', 'RD': 'FF0000', 'BL': '0000FF', 'WW': 'FFB060',
    'GR': '00FF00', 'SA': 'FF671F', 'YW': 'FFFF00', 'PK': 'FF3090',
}
MIXES = {
    'TRI': ('FF671F', 'FFFFFF', '046A38'),
    'CH': ('FF0000', 'FF0000', '00552B'),
    'CHG': ('F4A6B8', 'F4A6B8', 'FFD700'),
}
RAINBOWS = ('RB1', 'RB2', 'RB3', 'RB4')
NAMES = [f'{name}{suffix}' for suffix in ('', '2', '3') for name in COLORS]
NAMES += list(RAINBOWS)
NAMES += ['TRI' if name == 'TRI' and effect == 1 else f'{name}{effect}'
          for name in MIXES for effect in (1, 2, 3)]


def ease(progress):
    return (1 - cos(pi * min(1, max(0, progress)))) / 2


def dim(color, brightness):
    return bytes(round(channel * brightness) for channel in color)


def rainbow(hue):
    return bytes(round(channel * 255) for channel in hsv_to_rgb(hue % 1, 1, 1))


def program_slots(name):
    if name not in NAMES:
        raise ValueError(f'Unknown floodlight program {name}.')
    base = name.rstrip('123') if name not in RAINBOWS else name
    colors = tuple(map(bytes.fromhex, MIXES[base] if base in MIXES else
                       (COLORS[base],) * 3 if base in COLORS else ()))
    count = 300 if name.endswith('3') or name == 'RB4' else 200

    def color_at(slot, phase):
        if name == 'RB1':
            return rainbow(phase)
        if name == 'RB2':
            return rainbow(phase - slot / 3)
        if name == 'RB3':
            return rainbow((int(phase * 6) + slot) / 6)
        if name == 'RB4':
            brightness = 0.25 + 0.75 * (1 + cos(2 * pi * (phase + slot / 3))) / 2
            return dim(rainbow(phase + slot / 6), brightness)
        if name.endswith('2'):
            return dim(colors[slot], 1 - 0.8 * ease(1 - abs(2 * phase - 1)))
        if name.endswith('3'):
            step = phase * 6
            return dim(colors[slot], 1 - 0.8 * (ease(step - slot) - ease(step - slot - 3)))
        return colors[slot]

    slots = []
    for slot in range(3):
        frames = [color_at(slot, frame / count).hex() for frame in range(count)]
        slots.append({
            'number': slot + 1, 'counts': [1], 'mode': 'DMX RGBW', 'start': 1,
            'datLayout': 'floodlight-group', 'custom': True, 'effect': 'program',
            'pattern': 'rainbow', 'colors': {'1.1': '#' + frames[0].upper()},
            'programFrames': frames,
        })
    return slots


def program_request(name):
    slots = program_slots(name)
    tracks = [slot['programFrames'] for slot in slots]
    return {'slots': slots, 'frames': len(tracks[0]),
            'rgb': ''.join(''.join(frame) for frame in zip(*tracks))}


if __name__ == '__main__':
    import argparse
    from pathlib import Path

    from designer import ROOT, dat_data

    parser = argparse.ArgumentParser(description='Generate the 37 floodlight DAT files offline.')
    parser.add_argument('--output', type=Path, default=ROOT / 'outputs/Three-Slot-Floodlight-Programs')
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    # The original programs use this controller's verified mapping.
    rows = {'1': 5, '2': 6, '3': 7}
    for name in NAMES:
        path = args.output / f'{name}.DAT'
        data = dat_data(program_request(name), rows)
        if path.exists():
            if path.read_bytes() != data:
                parser.error(f'{path} differs from this recipe. Choose an empty output folder.')
            continue
        with path.open('xb') as output:
            output.write(data)
    print(f'{len(NAMES)} DAT programs ready in {args.output.resolve()}')
