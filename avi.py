import struct

def chunk(tag, data):
    return tag + struct.pack('<I', len(data)) + data + b'\0' * (len(data) % 2)

def listing(tag, data):
    return chunk(b'LIST', tag + data)

def video(path, width, height, frames):
    """Write standard bottom-up BI_RGB 24-bit AVI, one stream, 25 fps."""
    n = len(frames)
    stride = (width * 3 + 3) & ~3
    frame_size = stride * height
    avih = struct.pack('<14I', 40000, frame_size * 25, 0, 0x10, n, 0, 1,
                       frame_size, width, height, 0, 0, 0, 0)
    strh = struct.pack('<4s4sIHH8I4h', b'vids', b'DIB ', 0, 0, 0, 0, 1, 25,
                       0, n, frame_size, 0xFFFFFFFF, 0, 0, 0, width, height)
    strf = struct.pack('<IiiHHIIiiII', 40, width, height, 1, 24, 0, frame_size,
                       0, 0, 0, 0)
    hdrl = listing(b'hdrl', chunk(b'avih', avih) + listing(b'strl',
                   chunk(b'strh', strh) + chunk(b'strf', strf)))
    indexes = []
    with path.open('wb') as f:
        f.write(b'RIFF\0\0\0\0AVI ' + hdrl)
        movi_start = f.tell()
        f.write(b'LIST\0\0\0\0movi')
        for raw in frames:
            offset = f.tell() - movi_start - 8
            assert len(raw) == frame_size
            f.write(chunk(b'00db', raw))
            indexes.append(struct.pack('<4sIII', b'00db', 0x10, offset, len(raw)))
        movi_end = f.tell()
        f.seek(movi_start + 4)
        f.write(struct.pack('<I', movi_end - movi_start - 8))
        f.seek(movi_end)
        f.write(chunk(b'idx1', b''.join(indexes)))
        end = f.tell()
        f.seek(4)
        f.write(struct.pack('<I', end - 8))
