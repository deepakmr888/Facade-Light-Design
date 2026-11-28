"""Prepare an RGB facade pattern and optionally author a native LEDEasy project."""
import argparse
from datetime import datetime
from hashlib import file_digest
import re
import json
from pathlib import Path
from shutil import copy2
import sys
import time

from avi import video

ROOT = Path(__file__).resolve().parent
SURUCHI = ROOT / 'library' / 'Suruchi-Reference-Correction-20261029-191134'
EXAMPLES = {
    'vertical': (SURUCHI / '01-Suruchi-Vertical-R2.yme', 202, 183),
    'balcony': (SURUCHI / '02-Suruchi-Balcony-Final.yme', 241, 168),
}


def color(value):
    rgb = bytes.fromhex(value.removeprefix('#'))
    if len(rgb) != 3:
        raise ValueError('Use a six-digit RGB color such as FFC050.')
    return rgb[::-1]


class Frames:
    def __init__(self, width, height, steps):
        self.width = width
        self.height = height
        self.steps = steps
        self.padding = bytes((-width * 3) % 4)

    def __len__(self):
        return sum(step[0] for step in self.steps) + 1

    def __iter__(self):
        raw = b''
        for count, first, second, direction in self.steps:
            for index in range(count):
                if direction == 'fill':
                    raw = (first * self.width + self.padding) * self.height
                else:
                    size = self.width if direction in ('right', 'left') else self.height
                    edge = (index + 1) * size // count
                    strip = first * edge + second * (size - edge)
                    if direction in ('left', 'down'):
                        strip = second * (size - edge) + first * edge
                    if direction in ('right', 'left'):
                        raw = (strip + self.padding) * self.height
                    else:
                        raw = b''.join(pixel * self.width + self.padding
                                       for pixel in map(bytes, zip(*[iter(strip)] * 3)))
                yield raw
        yield raw  # Trailing import guard used by the existing LEDEasy bridge.


def load_steps(path):
    data = json.loads(path.read_text(encoding='utf-8-sig'))
    steps = []
    for step in data['steps']:
        count = step['frames']
        direction = step.get('direction', 'fill')
        if type(count) is not int or count < 1:
            raise ValueError('Each step needs a positive integer frame count.')
        if direction not in ('fill', 'right', 'left', 'up', 'down'):
            raise ValueError(f'Unknown direction {direction!r}.')
        steps.append((count, color(step['color']), color(step.get('background', '000000')), direction))
    if not steps:
        raise ValueError('Add at least one pattern step.')
    return steps


def author(job, width, height, count):
    sys.path.insert(0, str(ROOT / 'bridge'))
    import native_ui as ui
    from session import attach, stopped_open
    from ui_extra import index_control, stop

    ui.ROOT = job
    attach()
    ui.save_as('Session-Before-Generation.yme')
    stopped_open(job / 'Layout.yme')
    ui.clear_area()
    def frame_count(allow_empty=False):
        matches = [re.fullmatch(r'frames\s+(\d+)', ui.title(window).strip(), re.I)
                   for window in ui.wins(ui.MAIN)]
        counts = {int(match.group(1)) for match in matches if match}
        if not counts and allow_empty and ui.title(index_control()).strip() == '0':
            return 0
        if len(counts) != 1:
            raise RuntimeError('Could not read the LEDEasy frame count.')
        return counts.pop()

    expected_grid = f'W:{width} H: {height}'
    if expected_grid not in {ui.title(window).strip() for window in ui.wins(ui.MAIN)}:
        raise RuntimeError(f'Opened layout does not report {expected_grid}.')
    previous = frame_count(allow_empty=True)
    if previous:
        ui.delete_frames(1)
        time.sleep(0.5)
    if frame_count(allow_empty=True):
        raise RuntimeError('Could not clear the timeline in the working copy.')
    ui.click(211, 75)
    ui.file_dialog('Open', job / 'Pattern.avi')
    deadline = time.monotonic() + 8
    dialog = None
    while time.monotonic() < deadline and dialog is None:
        for window in ui.wins():
            name = ui.c.create_unicode_buffer(100)
            ui.u.GetClassNameW(window, name, 100)
            if name.value == 'TMovieFrm':
                dialog = window
                break
        time.sleep(0.1)
    if dialog is None:
        raise RuntimeError('LEDEasy video import dialog did not open.')
    ui.click(940, 655, dialog)
    ui.click(1104, 632, dialog)
    ui.checked(dialog, 800, 541, False)
    for x, y, value in ((1175, 482, width), (1175, 522, height),
                        (1030, 435, 1), (1195, 436, count)):
        ui.edit(dialog, x, y, value)
    ui.click(1213, 574, dialog)
    deadline = time.monotonic() + max(60, count / 5)
    while ui.u.IsWindowVisible(dialog):
        if time.monotonic() >= deadline:
            raise RuntimeError('LEDEasy import did not finish before the timeout.')
        time.sleep(0.15)
    stop()
    if frame_count() != count - 1:
        raise RuntimeError(f'Expected {count - 1} pattern frames, found {frame_count()} after import.')
    ui.edit(ui.MAIN, 1300, 1017, 25)
    ui.key(9)
    ui.save_as('Design.yme')
    stopped_open(job / 'Design.yme')
    if frame_count() != count - 1:
        raise RuntimeError('Reopened timeline has an unexpected frame count.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('pattern', type=Path, help='JSON pattern recipe')
    layouts = parser.add_mutually_exclusive_group(required=True)
    layouts.add_argument('--example', choices=EXAMPLES)
    layouts.add_argument('--layout', type=Path, help='Existing LEDEasy mapping in a YME file')
    parser.add_argument('--size', type=int, nargs=2, metavar=('WIDTH', 'HEIGHT'))
    parser.add_argument('--prepare-only', action='store_true', help='Create a job for manual import')
    parser.add_argument('--output', type=Path, default=ROOT / 'outputs')
    args = parser.parse_args()
    if args.example:
        layout, width, height = EXAMPLES[args.example]
    elif args.size:
        layout = args.layout
        width, height = args.size
    else:
        parser.error('--layout requires --size WIDTH HEIGHT.')
    if args.example and args.size:
        parser.error('--size is only used with --layout.')
    if layout.suffix.lower() != '.yme' or not layout.is_file():
        parser.error('Choose an existing .yme layout.')
    if not (1 <= width <= 32767 and 1 <= height <= 32767):
        parser.error('Width and height must be between 1 and 32767.')
    frames = Frames(width, height, load_steps(args.pattern))
    if len(frames) * (height * ((width * 3 + 3) & ~3) + 24) > 1_000_000_000:
        parser.error('Reduce the resolution or frame count to keep the AVI under 1 GB.')
    job = (args.output / datetime.now().strftime('%Y%m%d-%H%M%S-%f')).resolve()
    job.mkdir(parents=True)
    copy2(layout, job / 'Layout.yme')
    copy2(args.pattern, job / 'Pattern.json')
    video(job / 'Pattern.avi', width, height, frames)
    print(job, flush=True)
    if not args.prepare_only:
        author(job, width, height, len(frames))
        with (job / 'Design.yme').open('rb') as result:
            print('Native design saved and reopened. SHA256', file_digest(result, 'sha256').hexdigest())
        print('Review the mapped animation in LEDEasy Output before exporting.')
    else:
        print(f'Import Pattern.avi into Layout.yme at {width} x {height}, frames 1-{len(frames)}, 25 fps.')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, RuntimeError, AssertionError, KeyError, TypeError) as error:
        raise SystemExit(f'Generation stopped: {error}')



