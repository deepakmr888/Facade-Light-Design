"""Prepare lossless RGB video atlases and matching DXF from recorded Suruchi data.

No native project files or physical output are modified.
"""
import bisect, csv, hashlib, json, struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'LEDEasy-Suruchi-Trial'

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

def dxf(path, mapping, width, height):
    out = []
    def add(*pairs):
        for code, value in pairs: out.extend([str(code), str(value)])
    add((0,'SECTION'), (2,'HEADER'), (9,'$ACADVER'), (1,'AC1015'), (0,'ENDSEC'),
        (0,'SECTION'), (2,'ENTITIES'))
    # A single virtual controller's four ports; <= 1024 practice samples/port.
    for port in range(1, 5):
        group = mapping[(port-1)*1024:port*1024]
        if not group: continue
        for q in group:
            x,y,z = q['matrix_xyz']
            add((0,'CIRCLE'),(100,'AcDbEntity'),(8,'0'),(100,'AcDbCircle'),
                (10,x),(20,height-1-y),(30,0),(40,.12))
        for a,b in zip(group,group[1:]):
            x,y,_=a['matrix_xyz']; xx,yy,_=b['matrix_xyz']
            add((0,'LINE'),(100,'AcDbEntity'),(8,'0'),(100,'AcDbLine'),
                (10,x),(20,height-1-y),(30,0),(11,xx),(21,height-1-yy),(31,0))
        x,y,_=group[0]['matrix_xyz']
        add((0,'MTEXT'),(100,'AcDbEntity'),(8,'0'),(100,'AcDbMText'),
            (10,x),(20,height-1-y+.25),(30,0),(40,.2),(41,2),
            (71,1),(72,5),(1,f'C1-P{port}'),(73,1),(44,1))
    add((0,'ENDSEC'),(0,'EOF'))
    path.write_text('\n'.join(out)+'\n', encoding='ascii')

def prepare(name, source, duration, selected=None):
    data=json.loads((ROOT/source).read_text())
    indexed=[(i,q) for i,q in enumerate(data['mapping'])
             if selected is None or q['zone'] in selected]
    indexed.sort(key=lambda item: tuple(item[1]['matrix_xyz']))
    mapping=[q for i,q in indexed]
    assignments=[];port=1;count=0
    for x in sorted({q['matrix_xyz'][0] for q in mapping}):
        column=[q for q in mapping if q['matrix_xyz'][0]==x]
        if count+len(column)>1000:port+=1;count=0
        for q in column:count+=1;assignments.append((port,count))
    assert len({tuple(q['matrix_xyz']) for q in mapping})==len(mapping)
    width=max(q['matrix_xyz'][0] for q in mapping)+2
    height=max(q['matrix_xyz'][1] for q in mapping)+2
    stride=(width*3+3)&~3
    frames=sorted(data['frames'], key=lambda f:f['recording_elapsed_ms'])
    if duration == 32:
        previous=next((f for f in reversed(frames) if f['recording_elapsed_ms']<0),None)
        frames=[f for f in frames if 0<=f['recording_elapsed_ms']<32000 and
                not (f['recording_elapsed_ms']<200 and previous and f['sha256']==previous['sha256'])]
    stamps=[f['recording_elapsed_ms'] for f in frames]
    raws=[bytes.fromhex(f['hex_rgbw']) for f in frames]
    audits=[]; video_frames=[]; white_sums=[]
    for k in range(duration*25):
        ms=k*40
        fi=max(0,bisect.bisect_right(stamps,ms)-1)
        src=raws[fi]; raw=bytearray(stride*height); wsum=0
        for i,q in indexed:
            r,g,b,w=src[i*4:i*4+4];wsum+=w
            # Explicit display mix only; this does not retain independent W.
            rgb=[min(255,round(c+w*t/255)) for c,t in zip((r,g,b),(240,250,255))]
            x,y,z=q['matrix_xyz'];offset=(height-2-y)*stride+(x+1)*3
            raw[offset:offset+3]=bytes(rgb[::-1])
        video_frames.append(bytes(raw));white_sums.append(wsum)
        audits.append(dict(frame=k,output_ms=ms,source_sequence=frames[fi]['sequence'],
                           source_elapsed_ms=stamps[fi],rgb_sha256=hashlib.sha256(raw).hexdigest()))
    video(OUT/(name+'.avi'),width,height,video_frames)
    dxf(OUT/(name+'.dxf'),mapping,width-1,height-1)
    with (OUT/(name+'-Pixel-Map.csv')).open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['virtual_port','port_index','source_fixture_id','zone',
                                    'video_x','video_y','dxf_x','dxf_y','source_image_x','source_image_y'])
        for n,q in enumerate(mapping):
            x,y,z=q['matrix_xyz'];w.writerow([*assignments[n],q['virtual_fixture_id'],
                q['zone'],x+1,y+1,x,height-2-y,*q['source_image_xy']])
    report=dict(name=name,source=source,source_sha256=hashlib.sha256((ROOT/source).read_bytes()).hexdigest(),
        samples=len(mapping),video_width=width,video_height=height,frames=len(audits),fps=25,
        duration_s=duration,source_timing='Latest observed complete snapshot, no temporal interpolation; first retained snapshot held backwards to zero if needed',
        display_conversion='R/G/B + W * [240,250,255]/255, rounded and clamped; independent W lost',
        max_source_white_sum=max(white_sums),virtual_ports=port,
        application_import_validated=False,audit=audits)
    (OUT/'evidence'/(name+'-source-audit.json')).write_text(json.dumps(report,indent=2))
    return {k:v for k,v in report.items() if k!='audit'}

spec=json.loads((ROOT/'COMPLETE-SURUCHI-DESIGN/design-spec.json').read_text())
selected=set(next(d for d in spec['designs'] if d['id']=='B')['selected_ids'])
reports=[prepare('Suruchi-Staggered-Cascade-4s','Suruchi-Cascade-AB/capture/B-recorded-data.json',4),
         prepare('Suruchi-Design-B-32s','COMPLETE-SURUCHI-DESIGN/capture/B-recorded-data.json',32,selected)]
(OUT/'evidence/preparation.json').write_text(json.dumps(reports,indent=2))
print(json.dumps(reports,indent=2))
