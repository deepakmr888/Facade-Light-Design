from analyse_current import *
for k,v in sorted(d.items()):
 if k.startswith('foreground-edit-frame'):
  orig=p(d[k.replace('foreground-edit','ocean')]);a=p(v);bg=[i for i in range(1536) if i not in mask];print(k,'background exact',all(a[i]==orig[i] for i in bg),'cyan changed',sum(a[i]=='DCF5FF' for i in mask),'white retained',sum(a[i]=='F5F5FF' for i in mask))
for fr in [95,96,97]:
 a=p(d[f'scroll-background-frame-{fr}.png']);print('scroll',fr,'text pixels',sum(c=='00EBFF' for c in a),'dark background',sum(c!='00EBFF' and c!='000000' for c in a))
a=p(d['scroll-background-frame-95.png']);b=p(d['scroll-background-frame-96.png']);c=p(d['scroll-background-frame-97.png']);print('scroll left mask shift',all((b[y*96+x]=='00EBFF')==(a[y*96+x+1]=='00EBFF') and (c[y*96+x]=='00EBFF')==(b[y*96+x+1]=='00EBFF') for y in range(16) for x in range(95)))
