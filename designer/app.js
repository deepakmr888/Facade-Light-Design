'use strict';

const $ = id => document.getElementById(id);
const effects = { chase: 'Running chase', fade: 'Fade in and out', blink: 'Random blink', solid: 'Static' };
const patterns = { rainbow: 'Rainbow flow', tricolor: 'Tricolor chase', ...effects };
const wires = ['#72dce5', '#ffc178', '#a6a1ff', '#7de0aa', '#f097c5', '#93bbff', '#ded880', '#e99681'];
const storageKey = 'facade-designer-v1';
const libraryKey = 'facade-designer-library-v1';
const builtinPrefix = 'builtin:';
let builtInDesigns = [];
const currentDesignKey = 'facade-designer-current-v1';
const newSlot = number => ({ number, counts: [1], mode: 'SPI', start: 1, pattern: 'rainbow', effect: 'solid', custom: false, colors: {} });
let slots = [];
let designs = [];
let currentDesign = '';
try {
  slots = JSON.parse(localStorage.getItem(storageKey) || '[]');
  designs = JSON.parse(localStorage.getItem(libraryKey) || '[]');
  currentDesign = localStorage.getItem(currentDesignKey) || '';
} catch {
  // The editor remains usable when browser storage is disabled.
}
let active = slots[0]?.number ?? 1;
let playing = false;
let startTime = 0;
let pendingFrame = 0;
let pixels = [];
let controllerProfile;
const selected = new Set();
const find = number => slots.find(slot => slot.number === number);
const total = slot => slot.counts.reduce((sum, n) => sum + n, 0);
const channels = slot => ({ SPI: 0, 'DMX RGB': 3, 'DMX RGBW': 4 })[slot.mode];
const addressKey = (light, pixel) => light + '.' + pixel;
const selectionKey = pixel => pixel.slot.number + ':' + pixel.key;
const supportsFloodlightGroup = slot => slot.mode === 'DMX RGBW' && slot.counts.every(count => count === 1);
const sharedFixtureAddress = slot => supportsFloodlightGroup(slot) && (slot.datLayout === 'floodlight-group' || (slot.start === 1 &&
  slot.counts.length > 1 &&
  (slot.number === 2 || (slot.number === 4 && slot.counts.length === 2))));
const issues = slot => {
  if (total(slot) > 1024) return 'This slot exceeds 1,024 pixels.';
  if (channels(slot) && slot.start - 1 + total(slot) * channels(slot) > 512) return 'This slot exceeds DMX channel 512.';
  return '';
};

function save() {
  try {
    localStorage.setItem(storageKey, JSON.stringify(slots));
    localStorage.setItem(currentDesignKey, currentDesign);
  } catch {
    $('status').textContent = 'Browser storage is unavailable. Keep this tab open while editing.';
  }
}

function renderDesignList() {
  const list = $('saved-design');
  list.replaceChildren(new Option('Select a design', ''));
  for (const design of designs) list.add(new Option(design.name, design.name));
  if (builtInDesigns.length) {
    const group = document.createElement('optgroup');
    group.label = 'Built-in floodlight programs';
    for (const design of builtInDesigns) group.append(new Option(design.name, builtinPrefix + design.name));
    list.append(group);
  }
  list.value = currentDesign;
  $('open-saved').disabled = !list.value;
}

function findDesign(key) {
  if (key.startsWith(builtinPrefix)) return builtInDesigns.find(item => item.name === key.slice(builtinPrefix.length));
  return designs.find(item => item.name === key);
}

function confirmLeavingDraft(message) {
  const saved = findDesign(currentDesign);
  const dirty = JSON.stringify(slots) !== JSON.stringify(saved?.slots ?? []);
  return !dirty || window.confirm(message + ' Save your draft first to keep those changes.');
}

$('new-program').onclick = () => {
  if (!confirmLeavingDraft('Start a new program and discard changes to the current draft?')) return;
  slots = [];
  currentDesign = '';
  active = 1;
  selected.clear();
  if (playing) togglePlayback();
  $('design-name').value = '';
  $('dat-filename').value = '';
  $('controller-export-status').textContent = '';
  $('status').textContent = '';
  update();
  renderDesignList();
  $('design-status').textContent = 'New program ready. Configure a slot to begin.';
};

$('saved-design').onchange = event => { $('open-saved').disabled = !event.target.value; };
$('design-name').value = currentDesign.startsWith(builtinPrefix) ? '' : currentDesign;
$('save-design').onsubmit = event => {
  event.preventDefault();
  const name = $('design-name').value.trim();
  if (!name) {
    $('design-status').textContent = 'Enter a design name.';
    return;
  }
  if (name.startsWith(builtinPrefix)) {
    $('design-status').textContent = 'Choose a name that does not begin with "builtin:".';
    return;
  }
  const existing = designs.find(design => design.name === name);
  if (existing && name !== currentDesign && !window.confirm('Replace the saved design "' + name + '"?')) return;
  const updated = designs.filter(design => design.name !== name);
  updated.push({ name, slots: structuredClone(slots) });
  updated.sort((a, b) => a.name.localeCompare(b.name));
  try {
    localStorage.setItem(libraryKey, JSON.stringify(updated));
  } catch {
    $('design-status').textContent = 'Could not save the design. Browser storage may be full or unavailable.';
    return;
  }
  designs = updated;
  currentDesign = name;
  $('design-name').value = name;
  save();
  renderDesignList();
  $('design-status').textContent = 'Saved "' + name + '".';
};

$('open-design').onsubmit = event => {
  event.preventDefault();
  const key = $('saved-design').value;
  const design = findDesign(key);
  if (!design) return;
  if (!confirmLeavingDraft('Open "' + design.name + '" and discard changes to the current draft?')) return;
  slots = structuredClone(design.slots);
  currentDesign = key;
  active = slots[0]?.number ?? 1;
  selected.clear();
  if (playing) togglePlayback();
  $('design-name').value = key.startsWith(builtinPrefix) ? '' : design.name;
  $('dat-filename').value = design.name;
  update();
  renderDesignList();
  $('design-status').textContent = 'Opened "' + design.name + '".';
};

function element(tag, text, className) {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  if (className) node.className = className;
  return node;
}

function button(text, handler, className) {
  const node = element('button', text, className);
  node.type = 'button';
  node.onclick = handler;
  return node;
}

function field(text, control, className) {
  const label = element('label', text, className);
  label.append(control);
  return label;
}

function numberField(text, value, max, commit) {
  const input = element('input');
  Object.assign(input, { type: 'number', min: 1, max, value, required: true });
  input.onchange = () => {
    if (!input.checkValidity()) {
      input.reportValidity();
      input.value = value;
      return;
    }
    commit(input.valueAsNumber);
  };
  return field(text, input);
}

function selectField(text, value, options, commit) {
  const select = element('select');
  for (const [key, label] of Object.entries(options)) select.add(new Option(label, key));
  select.value = value;
  select.onchange = () => commit(select.value);
  return field(text, select, 'wide');
}

function update() {
  for (const slot of slots) {
    if (slot.datLayout === 'floodlight-group' && !supportsFloodlightGroup(slot)) delete slot.datLayout;
  }
  save();
  render();
}

function removeOutsideCounts(slot) {
  for (const key of Object.keys(slot.colors)) {
    const [light, pixel] = key.split('.').map(Number);
    if (pixel > (slot.counts[light - 1] || 0)) delete slot.colors[key];
  }
  for (const light of Object.keys(slot.wiring ?? {})) {
    if (Number(light) > slot.counts.length) delete slot.wiring[light];
  }
}

function renderSettings() {
  const settings = $('settings');
  const slot = find(active);
  $('config-title').textContent = 'Slot ' + active + ' setup';
  settings.replaceChildren();
  if (!slot) {
    settings.append(element('p', 'This slot is unused.'), button('Configure slot ' + active, () => {
      slots.push(newSlot(active));
      slots.sort((a, b) => a.number - b.number);
      update();
    }, 'primary'));
    return;
  }

  const fields = element('div', undefined, 'fields');
  fields.append(numberField('Number of lights', slot.counts.length, 64, count => {
    slot.counts = Array.from({ length: count }, (_, index) => slot.counts[index] || 1);
    removeOutsideCounts(slot);
    update();
  }), selectField('Pixel protocol', slot.mode, { SPI: 'SPI', 'DMX RGB': 'DMX RGB', 'DMX RGBW': 'DMX RGBW' }, mode => {
    slot.mode = mode;
    update();
  }));
  if (channels(slot)) fields.append(numberField('First DMX channel', slot.start, 512, start => {
    slot.start = start;
    update();
  }));
  const counts = element('div', undefined, 'light-counts');
  slot.counts.forEach((count, index) => {
    const light = index + 1;
    counts.append(numberField('Light ' + light + ' pixels', count, 1024, value => {
      slot.counts[index] = value;
      removeOutsideCounts(slot);
      update();
    }));
    counts.append(selectField('Light ' + light + ' DAT wiring', slot.wiring?.[light] ?? 'default', {
      default: 'Use controller defaults',
      standard: 'Standard pixel order',
      'reversed-rgbw': 'Rigid washer (reversed RGBW)',
      bgrw: 'Flexible washer (BGRW)'
    }, wiring => {
      slot.wiring ??= {};
      if (wiring === 'default') delete slot.wiring[light];
      else slot.wiring[light] = wiring;
      save();
    }));
  });
  settings.append(fields, counts);
  if (issues(slot)) settings.append(element('p', issues(slot), 'error'));
  if (supportsFloodlightGroup(slot)) {
    settings.append(selectField('DAT output', slot.datLayout ?? 'addressed', {
      addressed: 'Controller address mapping',
      'floodlight-group': 'Floodlight group (full row)'
    }, layout => {
      slot.datLayout = layout;
      update();
    }));
  }
  if (slot.datLayout === 'floodlight-group') {
    settings.append(element('small', 'Apply the same color to every light on this slot. The DAT repeats that color across the entire row.'));
  } else if (sharedFixtureAddress(slot)) {
    settings.append(element('small', 'These fixtures share one address. They can display a group effect together.'));
  }
  settings.append(selectField('Color mode', slot.custom ? 'custom' : 'pattern', { pattern: 'Preset pattern', custom: 'Custom pixel colors' }, mode => {
    slot.custom = mode === 'custom';
    update();
  }));
  if (slot.custom) {
    const availableEffects = slot.programFrames ? { program: 'Saved program animation', ...effects } : effects;
    settings.append(selectField('Custom color effect', slot.effect, availableEffects, effect => {
      slot.effect = effect;
      update();
    }));
    if (slot.effect === 'program') {
      settings.append(element('small', 'Applying or removing a pixel color switches this slot to Static.'));
    }
  } else {
    settings.append(selectField('Preset pattern', slot.pattern, patterns, pattern => {
      slot.pattern = pattern;
      update();
    }));
  }
  const sources = slots.filter(other => other !== slot);
  if (sources.length) {
    const source = element('select');
    source.add(new Option('Select source slot', ''));
    for (const other of sources) source.add(new Option('Slot ' + other.number, other.number));
    const copy = button('Copy pattern', () => {
      const origin = find(Number(source.value));
      Object.assign(slot, { custom: origin.custom, pattern: origin.pattern, effect: origin.effect });
      if (origin.programFrames) slot.programFrames = [...origin.programFrames];
      else delete slot.programFrames;
      if (origin.custom) {
        // Transfer custom colors by slot address, keeping the destination wiring.
        const colors = [];
        origin.counts.forEach((count, light) => {
          for (let pixel = 1; pixel <= count; pixel++) colors.push(origin.colors[addressKey(light + 1, pixel)]);
        });
        let index = 0;
        slot.colors = {};
        slot.counts.forEach((count, light) => {
          for (let pixel = 1; pixel <= count; pixel++) {
            const color = colors[index++];
            if (color) slot.colors[addressKey(light + 1, pixel)] = color;
          }
        });
      }
      update();
      $('status').textContent = 'Copied the pattern from slot ' + origin.number + ' to slot ' + slot.number + '.';
    });
    copy.disabled = true;
    source.onchange = () => { copy.disabled = !source.value; };
    settings.append(field('Copy from another slot', source), copy);
  }
  const remove = button('Remove slot', () => {
    if (!window.confirm('Remove slot ' + slot.number + ' and its light, pattern, and pixel color settings?')) return;
    slots = slots.filter(other => other !== slot);
    update();
  });
  settings.append(remove);

  const atWasherStart = slot.number === 3 && slot.start === 1 && ['SPI', 'DMX RGBW'].includes(slot.mode);
  const fixture = atWasherStart && slot.counts.length === 1 ? { 4: 'rigid', 30: 'flexible' }[slot.counts[0]] : undefined;
  if (!issues(slot) && ((slot.number === 1 && slot.mode === 'DMX RGBW') || fixture)) {
    settings.append(
      button('Download slot ' + slot.number + ' DAT', () => exportProgram(slot, fixture), 'primary'),
      element('small', 'Isolated playback at 20 fps. Connect only this slot and keep the existing card CFG and driver settings.')
    );
  }
  if (slot.number === 4 && !issues(slot)) {
    settings.append(
      button('Download slot 4 test', () => exportProgram(slot, 'slot4-check')),
      element('small', 'The two installed slot 4 lights share an address. For this setup, give both the same pattern. The isolated test sends the pattern on every DAT row.')
    );
  }
}

function togglePixels(group) {
  const allSelected = group.every(pixel => selected.has(selectionKey(pixel)));
  for (const pixel of group) {
    const key = selectionKey(pixel);
    if (allSelected) selected.delete(key);
    else selected.add(key);
  }
  renderSelection();
}

function togglePixel(pixel) {
  const wasSelected = selected.has(selectionKey(pixel));
  togglePixels([pixel]);
  if (wasSelected) return;
  const color = pixel.slot.custom ? pixel.slot.colors[pixel.key] : '';
  $('hex').value = color || '';
  $('picker').value = color || '#000000';
  $('hex').setCustomValidity('');
}

function renderDiagram() {
  const diagram = $('diagram');
  diagram.replaceChildren();
  pixels = [];
  if (!slots.length) diagram.append(element('p', 'Configure a controller slot to draw its wiring and pixels.'));
  for (const slot of slots) {
    const chain = element('div', undefined, 'chain');
    chain.style.setProperty('--wire', wires[slot.number - 1]);
    const port = element('div', undefined, 'port');
    port.append(element('h3', 'Slot ' + slot.number), element('small', slot.mode + ' · ' + total(slot) + ' px'));
    chain.append(port);
    if (issues(slot)) {
      chain.append(element('p', issues(slot), 'error'));
      diagram.append(chain);
      continue;
    }
    const slotPixels = [];
    slot.counts.forEach((count, light) => {
      const card = element('article', undefined, 'light');
      const title = element('div', undefined, 'light-title');
      const start = slotPixels.length + 1;
      const end = start + count - 1;
      const group = [];
      const leds = element('div', undefined, 'pixels');
      for (let local = 1; local <= count; local++) {
        const address = start + local - 1;
        const first = slot.start + (address - 1) * channels(slot);
        const channelText = channels(slot) ? ', DMX ' + first + '–' + (first + channels(slot) - 1) : '';
        const pixel = { slot, address, key: addressKey(light + 1, local) };
        pixel.node = button(local, () => togglePixel(pixel), 'pixel');
        const description = 'Slot ' + slot.number + ', light ' + (light + 1) + ', pixel ' + local + ', slot address ' + address + channelText;
        pixel.node.title = description;
        pixel.node.setAttribute('aria-label', description);
        leds.append(pixel.node);
        group.push(pixel);
        slotPixels.push(pixel);
      }
      const selectLight = button('Select light', () => togglePixels(group), 'select-light');
      selectLight.setAttribute('aria-label', 'Toggle all pixels of slot ' + slot.number + ', light ' + (light + 1));
      title.append(element('h3', 'Light ' + (light + 1)), selectLight);
      card.append(title, element('small', 'Slot pixels ' + start + '–' + end), leds);
      chain.append(card);
    });
    const lit = slotPixels.filter(pixel => pixel.slot.colors[pixel.key] && pixel.slot.colors[pixel.key] !== '#000000');
    const palette = [...new Set(lit.map(pixel => slot.colors[pixel.key]))];
    lit.forEach((pixel, index) => { pixel.customIndex = index; });
    const sharedEffect = sharedFixtureAddress(slot) && (!slot.custom ||
      slotPixels.every(pixel => slot.colors[pixel.key] === slot.colors[slotPixels[0].key]));
    for (const pixel of slotPixels) Object.assign(pixel, { palette, litCount: lit.length, count: slotPixels.length, sharedEffect });
    pixels.push(...slotPixels);
    diagram.append(chain);
  }
  const keys = new Set(pixels.map(selectionKey));
  for (const key of selected) if (!keys.has(key)) selected.delete(key);
}

function renderSelection() {
  for (const pixel of pixels) pixel.node.setAttribute('aria-pressed', selected.has(selectionKey(pixel)));
  $('selection').textContent = selected.size
    ? selected.size + ' pixels selected. Applying a color switches their slots to custom colors.'
    : 'Select pixel dots across any lights, or select an entire light.';
  for (const id of ['apply', 'remove', 'clear']) $(id).disabled = !selected.size;
}

function render() {
  if (liveSession) togglePlayback();
  $('slots').replaceChildren();
  for (let number = 1; number <= 8; number++) {
    const control = button('Slot ' + number + (find(number) ? ' •' : ''), () => {
      active = number;
      render();
    }, active === number ? 'active' : '');
    control.setAttribute('aria-pressed', active === number);
    control.setAttribute('aria-label', 'Slot ' + number + (find(number) ? ', configured' : ', unused'));
    $('slots').append(control);
  }
  renderSettings();
  renderDiagram();
  renderSelection();
  paint(0);
  $('export').disabled = !slots.length || slots.some(issues);
  renderControllerExport();
  $('play').disabled = !pixels.length;
  if (!pixels.length && playing) togglePlayback();
}

function colorHex(text) {
  const value = text.trim().replace(/^#/, '');
  return /^[0-9a-f]{6}$/i.test(value) ? '#' + value.toUpperCase() : '';
}

function rgb(color) {
  const number = Number.parseInt(color.slice(1), 16);
  return [number >> 16, (number >> 8) & 255, number & 255];
}

function hueColor(phase) {
  const hue = (phase % 1) * 6;
  return [5, 3, 1].map(offset => {
    const k = (hue + offset) % 6;
    return Math.round(255 * (1 - Math.max(0, Math.min(k, 4 - k, 1))));
  });
}

const black = [0, 0, 0];
const defaultCycleFrames = 200;
const programCycle = () => Math.max(defaultCycleFrames, ...slots.map(slot =>
  slot.custom && slot.effect === 'program' ? (slot.programFrames?.length ?? 0) : 0));
const channelHex = Array.from({ length: 256 }, (_, n) => n.toString(16).padStart(2, '0'));
let liveSession = null;
let livePending = null;
let lastLiveFrame = 0;
let connectedIP = null;
const connectionDialog = $('connection-dialog');
const connectionIP = $('connection-ip');
const connectionStatus = $('connection-status');
const connectionProceed = $('connection-proceed');
const connectionClose = $('connection-close');

$('connect-controller').onclick = () => {
  connectionIP.value = connectedIP || localStorage.getItem('last-controller-ip') || '192.168.1.80';
  connectionStatus.textContent = connectedIP ? `Connected to ${connectedIP}.` : '';
  connectionProceed.textContent = 'Proceed';
  connectionDialog.showModal();
};
connectionClose.onclick = () => connectionDialog.close();
connectionDialog.addEventListener('cancel', event => {
  if (connectionClose.disabled) event.preventDefault();
});

$('connection-form').onsubmit = async event => {
  event.preventDefault();
  connectionIP.disabled = connectionProceed.disabled = connectionClose.disabled = true;
  connectionStatus.textContent = 'Checking LAN connection. Approve the Windows administrator prompt if it appears.';
  connectedIP = null;
  $('live-status').textContent = '';
  try {
    const response = await fetch('/controller-connect', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ ip: connectionIP.value })
    });
    if (!response.ok) throw new Error(await response.text());
    const result = await response.json();
    connectedIP = result.ip;
    localStorage.setItem('last-controller-ip', connectedIP);
    connectionIP.value = connectedIP;
    connectionStatus.textContent = `${result.message} Connection successful. Close this window to test the lights.`;
    $('live-status').textContent = `Connected to ${connectedIP}.`;
    connectionProceed.textContent = 'Proceed';
  } catch (error) {
    connectionStatus.textContent = error.message;
    connectionProceed.textContent = 'Retry';
  } finally {
    connectionIP.disabled = connectionProceed.disabled = connectionClose.disabled = false;
    if (connectedIP) connectionClose.focus();
  }
};


function frameHex(list, frame) {
  return list.map(pixel => frameColor(pixel, frame).map(value => channelHex[value]).join('')).join('');
}

async function sendLive(action, session, payload = {}) {
  const response = await fetch('/live', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ action, session, ...payload }),
    keepalive: action === 'stop'
  });
  if (!response.ok) throw new Error(await response.text());
}

function queueLive(action, payload) {
  const session = liveSession;
  livePending = sendLive(action, session, payload)
    .catch(error => {
      if (liveSession === session) {
        togglePlayback();
        $('live-status').textContent = error.message;
      }
    })
    .finally(() => { livePending = null; });
}
function frameColor(pixel, frame) {
  const { slot, address, count, key, palette, customIndex, litCount } = pixel;
  const effect = slot.custom ? slot.effect : slot.pattern;
  const shared = pixel.sharedEffect;
  const position = shared ? 0 : slot.custom ? customIndex : address - 1;
  const length = shared ? 1 : slot.custom ? litCount : count;
  if (effect === 'program' && slot.programFrames?.length) {
    return rgb('#' + slot.programFrames[frame % slot.programFrames.length]);
  }
  const phase = (frame % defaultCycleFrames) / defaultCycleFrames;
  const color = slot.custom ? slot.colors[key] : '#58DBE5';
  if (!color || color === '#000000') return black;
  if (effect === 'rainbow') return hueColor(position / count + phase);
  if (effect === 'tricolor') return rgb(['#FF922D', '#FFFFFF', '#24C465'][Math.floor((position / count + phase) * 3) % 3]);
  if (effect === 'chase') {
    const head = Math.floor(phase * length);
    const width = Math.ceil(length / defaultCycleFrames);
    if ((position - head + length) % length >= width) return black;
  }
  if (effect === 'blink') {
    const step = Math.floor(frame / 5);
    const random = Math.imul((step + 1) * 131 + (shared ? 1 : address) * 97, 0x45d9f3b);
    const hash = (random ^ (random >>> 16)) >>> 0;
    if (hash % 5 < 2) return black;
    return rgb(slot.custom ? palette[(hash >>> 8) % palette.length] : color);
  }
  const level = effect === 'fade' ? (1 + Math.cos(phase * Math.PI * 4)) / 2 : 1;
  return rgb(color).map(component => Math.round(component * level));
}

function paint(frame) {
  for (const pixel of pixels) {
    const color = frameColor(pixel, frame);
    pixel.node.style.backgroundColor = color.some(Boolean) ? 'rgb(' + color.join(',') + ')' : '';
  }
}

function animate(now) {
  const frame = Math.floor((now - startTime) / 40) % programCycle();
  if (animate.previous !== frame) paint(frame);
  if (liveSession && !livePending && now - lastLiveFrame >= 50) {
    lastLiveFrame = now;
    queueLive('frame', { rgb: frameHex(pixels, frame) });
  }
  animate.previous = frame;
  pendingFrame = requestAnimationFrame(animate);
}

function togglePlayback() {
  if (!playing && (!pixels.length || $('play').disabled)) return;
  if (!playing && $('live-output').checked && !connectedIP) {
    $('connect-controller').click();
    return;
  }
  playing = !playing;
  $('play').textContent = playing ? 'Stop demo' : 'Play demo';
  $('play').setAttribute('aria-pressed', playing);
  if (playing) {
    animate.previous = -1;
    startTime = performance.now();
    if ($('live-output').checked) {
      liveSession = crypto.randomUUID();
      $('live-output').disabled = $('connect-controller').disabled = true;
      $('live-status').textContent = `Sending Art-Net to ${connectedIP}.`;
      lastLiveFrame = startTime;
      queueLive('start', { slots, frames: 1, rgb: frameHex(pixels, 0) });
    }
    pendingFrame = requestAnimationFrame(animate);
  } else {
    cancelAnimationFrame(pendingFrame);
    paint(0);
    if (liveSession) {
      const session = liveSession;
      liveSession = null;
      $('play').disabled = true;
      Promise.resolve(livePending).then(() => sendLive('stop', session))
        .catch(() => {})
        .finally(() => {
          $('live-output').disabled = $('connect-controller').disabled = false;
          $('play').disabled = false;
        });
      $('live-status').textContent = 'Live demo stopped.';
    }
  }
}

$('play').onclick = togglePlayback;
window.addEventListener('pagehide', () => { if (liveSession) togglePlayback(); });
document.addEventListener('visibilitychange', () => {
  if (document.hidden && liveSession) togglePlayback();
});
$('picker').oninput = event => {
  $('hex').value = event.target.value.toUpperCase();
  $('hex').setCustomValidity('');
};
$('hex').oninput = () => {
  const color = colorHex($('hex').value);
  $('hex').setCustomValidity(color ? '' : 'Enter six RGB hex digits, such as #FFB85C.');
  if (color) $('picker').value = color;
};
$('apply').onclick = () => {
  const color = colorHex($('hex').value);
  if (!color) {
    $('hex').setCustomValidity('Enter six RGB hex digits or use the color picker.');
    $('hex').reportValidity();
    return;
  }
  for (const pixel of pixels) {
    if (!selected.has(selectionKey(pixel))) continue;
    pixel.slot.colors[pixel.key] = color;
    pixel.slot.custom = true;
    if (pixel.slot.effect === 'program') pixel.slot.effect = 'solid';
  }
  selected.clear();
  update();
};
$('remove').onclick = () => {
  for (const pixel of pixels) {
    if (!selected.has(selectionKey(pixel))) continue;
    delete pixel.slot.colors[pixel.key];
    if (pixel.slot.effect === 'program') pixel.slot.effect = 'solid';
  }
  update();
};
$('clear').onclick = () => {
  selected.clear();
  renderSelection();
};

document.addEventListener('click', event => {
  if (!selected.size || event.target.closest('.pixel, .select-light, .tools')) return;
  selected.clear();
  renderSelection();
}, { capture: true });

let exporting = false;
function renderControllerExport() {
  const mapped = controllerProfile?.rows;
  const missing = controllerProfile?.configured ? slots.filter(slot => !Object.hasOwn(mapped, slot.number)) : [];
  const available = slots.filter(slot => !missing.includes(slot));
  $('export-controller').disabled = exporting || !slots.length || slots.some(issues) || !!missing.length;
  $('export-mapped').hidden = !missing.length || !available.length;
  $('export-mapped').disabled = exporting || available.some(issues);
  $('controller-profile-status').textContent = missing.length
    ? 'Controller rows are unconfirmed for slot(s) ' + missing.map(slot => slot.number).join(', ') + '.'
    : controllerProfile?.configured ? 'Using the saved controller mapping.' : 'Without a saved profile, DAT rows follow slot numbers.';
}

function renderControllerRows() {
  const fields = $('controller-rows');
  fields.replaceChildren();
  for (let slot = 1; slot <= 8; slot++) {
    const input = element('input');
    Object.assign(input, {
      type: 'number', min: 1, max: 16, name: String(slot),
      value: controllerProfile.configured ? controllerProfile.rows[slot] ?? '' : ''
    });
    fields.append(field('Slot ' + slot + ' DAT row', input));
  }
}

$('save-controller-profile').onsubmit = async event => {
  event.preventDefault();
  const status = $('controller-profile-edit-status');
  const rows = {};
  for (const [slot, value] of new FormData(event.currentTarget)) {
    if (value !== '') rows[slot] = Number(value);
  }
  const submit = event.submitter;
  submit.disabled = true;
  try {
    const response = await fetch('/controller-profile', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ rows })
    });
    if (!response.ok) throw new Error(await response.text());
    controllerProfile = await response.json();
    renderControllerRows();
    renderControllerExport();
    status.textContent = 'Saved the controller mapping for future designs.';
  } catch (error) {
    status.textContent = error.message;
  } finally {
    submit.disabled = false;
  }
};

$('export').onclick = () => exportProgram();
$('controller-export').onsubmit = event => {
  event.preventDefault();
  const onlyMapped = event.submitter === $('export-mapped');
  exportProgram(null, undefined, $('dat-filename').value, onlyMapped);
};

async function exportProgram(slot, fixture, filename, onlyMapped = false) {
  if (exporting) return;
  exporting = true;
  const controller = filename !== undefined;
  const isDat = controller || slot;
  const status = $(controller ? 'controller-export-status' : 'status');
  $('export').disabled = true;
  renderControllerExport();
  status.textContent = isDat ? 'Preparing the controller DAT…' : 'Preparing the LEDEasy import bundle…';
  try {
    const exportSlots = slot ? [slot]
      : onlyMapped ? slots.filter(item => Object.hasOwn(controllerProfile.rows, item.number)) : slots;
    const exportPixels = pixels.filter(pixel => exportSlots.includes(pixel.slot));
    const frames = [];
    const cycleFrames = programCycle();
    for (let frame = 0; frame < cycleFrames; frame++) {
      frames.push(frameHex(exportPixels, frame));
    }
    const response = await fetch(controller ? '/export-controller' : slot ? '/export-dat' : '/export', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ slots: exportSlots, frames: cycleFrames, rgb: frames.join(''), fixture, filename })
    });
    if (!response.ok) throw new Error(await response.text());
    const url = URL.createObjectURL(await response.blob());
    const link = element('a');
    link.href = url;
    link.download = response.headers.get('Content-Disposition')?.match(/filename="([^"]+)"/)?.[1] ?? 'LEDEasy-Import.zip';
    link.click();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
    const mappingNote = response.headers.get('X-DAT-Mapping') === 'slot-order'
      ? ' This file assumes slot 1 uses DAT row 1, slot 2 uses row 2, and so on. Check the order on the controller.'
      : '';
    status.textContent = controller
      ? 'Downloaded ' + link.download + ' for slot(s) ' + exportSlots.map(item => item.number).join(', ') + '.' + mappingNote
      : slot ? 'Downloaded ' + link.download + ' for isolated slot ' + slot.number + ' playback.'
      : 'Downloaded the DXF layout, pixel map and AVI.';
  } catch (error) {
    status.textContent = 'Export failed. ' + error.message;
  } finally {
    exporting = false;
    $('export').disabled = !slots.length || slots.some(issues);
    renderControllerExport();
  }
}

renderDesignList();
render();
fetch('/controller-profile', { cache: 'no-store' })
  .then(response => {
    if (!response.ok) throw new Error('Controller mapping could not be loaded.');
    return response.json();
  })
  .then(profile => {
    controllerProfile = profile;
    renderControllerRows();
    renderControllerExport();
  })
  .catch(error => { $('controller-profile-status').textContent = error.message; });

fetch('/built-in-designs')
  .then(response => {
    if (!response.ok) throw new Error('Built-in programs could not be loaded.');
    return response.json();
  })
  .then(presets => {
    builtInDesigns = presets;
    renderDesignList();
  })
  .catch(error => { $('design-status').textContent = error.message; });
