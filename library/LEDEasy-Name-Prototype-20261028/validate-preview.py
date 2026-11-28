"""Read actual UI screenshot PNGs using only the Python standard library."""
import struct,zlib,json
from pathlib import Path
ROOT=Path(__file__).parent
def png(path):
    data=path.read_bytes(); off=8; compressed=b''
    while off<len(data):
        n=struct.unpack_from('>I',data,off)[0];typ=data[off+4:off+8];part=data[off+8:off+8+n];off+=n+12
        if typ==b'IHDR': w,h,depth,color,*_=struct.unpack('>IIBBBBB',part)
        if typ==b'IDAT': compressed+=part
    assert depth==8 and color in (2,6),(depth,color)
    bpp=3 if color==2 else 4;stride=w*bpp; raw=zlib.decompress(compressed);rows=[];prev=bytearray(stride);i=0
    for y in range(h):
        ft=raw[i];i+=1;row=bytearray(raw[i:i+stride]);i+=stride
        for x in range(stride):
            a=row[x-bpp] if x>=bpp else 0;b=prev[x];c=prev[x-bpp] if x>=bpp else 0
            if ft==1: q=a
            elif ft==2:q=b
            elif ft==3:q=(a+b)//2
            elif ft==4:
                p=a+b-c; ds=[abs(p-a),abs(p-b),abs(p-c)];q=(a,b,c)[ds.index(min(ds))]
            else: assert ft==0; q=0
            row[x]=(row[x]+q)&255
        rows.append(row);prev=row
    return w,h,lambda x,y: tuple(rows[y][x*bpp:x*bpp+3])
def grid(path):
    w,h,p=png(path); assert(w,h)==(480,80)
    return [[int((lambda c:c[0]>200 and c[1]<80 and c[2]<80)(p(2+5*x,2+5*y))) for x in range(96)] for y in range(16)]
if __name__=='__main__':
    frames=[grid(ROOT/'evidence/scroll-frames'/f'{i:03}.png') for i in range(219)]
    # A native scroll step must translate every retained cell exactly one column left.
    bad=[]
    for i in range(218):
        if any(frames[i][y][x+1]!=frames[i+1][y][x] for y in range(16) for x in range(95)):bad.append(i)
    ys=sorted({y for f in frames for y in range(16) if any(f[y])})
    # Recover the long text raster from each column as it passes the right edge.
    ribbon=[[frames[i][y][95] for i in range(219)] for y in range(16)]
    out={'native_frame_samples':len(frames),'translation_failure_pairs':bad,'lit_rows_zero_based':ys,'first_frame_lit':sum(map(sum,frames[0])),'last_accepted_seek_lit':sum(map(sum,frames[-1])),'unique_frames':len({str(f) for f in frames}),'excluded_seek_attempts':[219,220],'exclusion_reason':'The numeric seek field rejected these values: requested 219 visibly became 21 (native219.png). Raw attempts retained. This is not evidence of corrupt native frames.','method':'Actual LEDEasy Design screenshots, sample centres of 96x16 grid; no YME decoding.'}
    (ROOT/'evidence/scroll-validation.json').write_text(json.dumps(out,indent=2))
    # Enlarged verification strip, reconstructed solely from observed screen cells.
    svg='<svg xmlns="http://www.w3.org/2000/svg" width="1326" height="96" viewBox="0 0 221 16"><rect width="221" height="16" fill="black"/>'
    svg+=''.join(f'<rect x="{x}" y="{y}" width="1" height="1" fill="red"/>' for y,row in enumerate(ribbon) for x,v in enumerate(row) if v)
    (ROOT/'evidence/observed-text-strip.svg').write_text(svg+'</svg>')
    fixed=[grid(ROOT/'evidence/fixed-frames'/f'{i:03}.png') for i in range(99)]
    pts=[(x,y) for y,row in enumerate(fixed[0]) for x,v in enumerate(row) if v]
    stat={'accepted_seek_samples':99,'unique_pixel_patterns':len({str(f) for f in fixed}),'lit_pixels':sum(map(sum,fixed[0])),'bounds_zero_based':[min(x for x,y in pts),min(y for x,y in pts),max(x for x,y in pts),max(y for x,y in pts)],'limits':'Samples 0..98 of native timeline labelled 100 frames, plus actual playback across loop. Not proprietary container decoding.'}
    (ROOT/'evidence/fixed-validation.json').write_text(json.dumps(stat,indent=2))
    assert not bad and stat['unique_pixel_patterns']==1 and sum(map(sum,fixed[0]))>0
    print(json.dumps(out,indent=2))
    print(json.dumps(stat,indent=2))
