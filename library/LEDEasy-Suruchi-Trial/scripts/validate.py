"""Independently inspect every AVI frame and its corresponding DXF sample list."""
import csv, hashlib, json, struct, zlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def chunks(data,start,end):
    while start+8<=end:
        tag=data[start:start+4];size=struct.unpack_from('<I',data,start+4)[0]
        assert start+8+size<=end,(tag,start,size,end)
        yield tag,start+8,size
        start+=8+size+(size%2)
    assert start==end
def png(path,width,height,rgb):
    def block(tag,b):return struct.pack('>I',len(b))+tag+b+struct.pack('>I',zlib.crc32(tag+b)&0xffffffff)
    scan=b''.join(b'\0'+rgb[y*width*3:(y+1)*width*3] for y in range(height))
    path.write_bytes(b'\x89PNG\r\n\x1a\n'+block(b'IHDR',struct.pack('>IIBBBBB',width,height,8,2,0,0,0))+
                     block(b'IDAT',zlib.compress(scan))+block(b'IEND',b''))
reports=[]
for name in ['Suruchi-Staggered-Cascade-4s','Suruchi-Design-B-32s']:
    audit=json.loads((ROOT/'evidence'/(name+'-source-audit.json')).read_text())
    data=(ROOT/(name+'.avi')).read_bytes();assert data[:4]==b'RIFF' and data[8:12]==b'AVI '
    assert struct.unpack_from('<I',data,4)[0]==len(data)-8
    top=list(chunks(data,12,len(data)))
    movi=next((p,n) for t,p,n in top if t==b'LIST' and data[p:p+4]==b'movi')
    stream=list(chunks(data,movi[0]+4,movi[0]+movi[1]))
    w,h=audit['video_width'],audit['video_height'];stride=(w*3+3)&~3
    assert len(stream)==audit['frames']
    mapping=list(csv.DictReader((ROOT/(name+'-Pixel-Map.csv')).open()))
    allowed={(h-1-int(q['video_y']))*stride+int(q['video_x'])*3 for q in mapping}
    assert len(allowed)==audit['samples']
    assert all(int(q['video_x'])==int(q['dxf_x'])+1 and int(q['dxf_y'])==h-1-int(q['video_y']) for q in mapping)
    for i,(tag,p,n) in enumerate(stream):
        assert tag==b'00db' and n==stride*h
        raw=data[p:p+n];assert hashlib.sha256(raw).hexdigest()==audit['audit'][i]['rgb_sha256']
        for y in range(h):
            for x in range(w):
                k=y*stride+x*3
                if k not in allowed:assert raw[k:k+3]==b'\0\0\0'
        if i in ([15,30,45,65] if audit['duration_s']==4 else [25,125,275,750]):
            scale=3;rgb=bytearray(w*h*3)
            for y in range(h):
                for x in range(w):
                    k=(h-1-y)*stride+x*3;j=(y*w+x)*3;rgb[j:j+3]=raw[k:k+3][::-1]
            enlarged=b''.join(b''.join(bytes(rgb[(y*w+x)*3:(y*w+x+1)*3])*scale for x in range(w))*scale for y in range(h))
            png(ROOT/'evidence'/f'{name}-frame-{i:03}.png',w*scale,h*scale,enlarged)
    dxf=(ROOT/(name+'.dxf')).read_text().splitlines();pairs=list(zip(dxf[::2],dxf[1::2]))
    assert sum(a=='0' and b=='CIRCLE' for a,b in pairs)==audit['samples']
    assert sum(a=='0' and b=='MTEXT' for a,b in pairs)==audit['virtual_ports']
    reports.append(dict(name=name,all_frames_checked=len(stream),only_mapped_cells_lit=True,
                        unique_samples=len(mapping),dxf_sample_count_matches=True,
                        avi_sha256=hashlib.sha256(data).hexdigest(),application_validation=False))
(ROOT/'evidence/independent-file-validation.json').write_text(json.dumps(reports,indent=2))
print(json.dumps(reports,indent=2))
