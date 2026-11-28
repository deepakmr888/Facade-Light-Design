"""Use shipped DXF sections and experimentally verified LEDEasy entity formatting."""
import csv
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
lines=(ROOT/'baseline/Shipped-ST4K.dxf').read_bytes().decode('latin1').splitlines()
pairs=list(zip(lines[::2],lines[1::2]))
start=next(i for i in range(len(pairs)-1) if pairs[i][0].strip()=='0' and pairs[i][1]=='SECTION' and pairs[i+1][1]=='ENTITIES')
end=next(i for i in range(start+2,len(pairs)) if pairs[i][0].strip()=='0' and pairs[i][1]=='ENDSEC')
for name in ['Suruchi-Staggered-Cascade-4s','Suruchi-Design-B-32s']:
    rows=list(csv.DictReader((ROOT/(name+'-Pixel-Map.csv')).open()))
    entities=[];handle=0xF0000
    def entity(kind,subclass,props):
        global handle
        entities.extend([(0,kind),(5,format(handle,'X')),(330,'1F'),(100,'AcDbEntity'),(8,'0'),(100,subclass),*props]);handle+=1
    def xy(q):return float(q['dxf_x'])*10+850,float(q['dxf_y'])*10+1600
    def line(a,b):entity('LINE','AcDbLine',[(10,a[0]),(20,a[1]),(30,0),(11,b[0]),(21,b[1]),(31,0)])
    for port in sorted(set(q['virtual_port'] for q in rows)):
        group=[q for q in rows if q['virtual_port']==port]
        for q in group:
            x,y=xy(q);entity('CIRCLE','AcDbCircle',[(10,x),(20,y),(30,0),(40,1.2)])
        for a,b in zip(group,group[1:]):line(xy(a),xy(b))
        x,y=xy(group[0]);lead=(x-10,y+10);line(lead,(x,y))
        entity('MTEXT','AcDbMText',[(10,lead[0]-1),(20,lead[1]+2),(30,0),(40,2),(41,20),(71,1),(72,5),(1,f'C1-P{port}'),(73,1),(44,1.0)])
    result=pairs[:start+2]+entities+pairs[end:]
    out=[]
    for a,b in result:
        code=int(str(a).strip());out.extend([f'{code:3d}',f'{int(b):6d}' if code in [71,72,73] else str(b)])
    (ROOT/(name+'-Import.dxf')).write_bytes(('\r\n'.join(out)+'\r\n').encode('latin1'))
    print(name,len(rows))
