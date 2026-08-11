#!/usr/bin/env python3
"""Check the 0.2 mm padding rule between track copper and footprint courtyards.

DRC does not test this: it checks copper-to-copper and courtyard-to-courtyard, never
track-to-courtyard.  A track is exempt against the courtyard of the footprint it actually
lands on - it has to enter to reach the pad - so only foreign courtyards are counted.
"""
import sys, math
sys.path.insert(0,'/usr/lib/python3/dist-packages')
import pcbnew
PAD=float(sys.argv[2]) if len(sys.argv)>2 else 0.2
b=pcbnew.LoadBoard(sys.argv[1])
def seg_rect(x1,y1,x2,y2,L,R,T,B):
    best=1e9
    for t in [i/40 for i in range(41)]:
        px,py=x1+(x2-x1)*t, y1+(y2-y1)*t
        dx=max(L-px,0,px-R); dy=max(T-py,0,py-B)
        best=min(best,math.hypot(dx,dy))
    return best
cy=[]
for fp in b.GetFootprints():
    for lay in (pcbnew.F_CrtYd,pcbnew.B_CrtYd):
        try: bb=fp.GetCourtyard(lay).BBox()
        except Exception: continue
        if bb.GetWidth()==0: continue
        cy.append((fp.GetReference(),{p.GetNetname() for p in fp.Pads()},
                   bb.GetLeft()/1e6,bb.GetRight()/1e6,bb.GetTop()/1e6,bb.GetBottom()/1e6))
bad=[]
for t in b.GetTracks():
    if t.GetClass()!='PCB_TRACK': continue
    s,e=t.GetStart(),t.GetEnd(); hw=t.GetWidth()/2e6
    x1,y1,x2,y2=s.x/1e6,s.y/1e6,e.x/1e6,e.y/1e6
    for ref,nets,L,R,T,B in cy:
        if t.GetNetname() in nets: continue          # its own footprint - must enter
        if max(x1,x2)+hw<L-PAD or min(x1,x2)-hw>R+PAD: continue
        if max(y1,y2)+hw<T-PAD or min(y1,y2)-hw>B+PAD: continue
        d=seg_rect(x1,y1,x2,y2,L,R,T,B)-hw
        if d<PAD-1e-6:
            bad.append((round(d,3),ref,t.GetNetname().replace('/Connectors/',''),
                        f"({x1:.2f},{y1:.2f})->({x2:.2f},{y2:.2f})"))
bad.sort()
from collections import Counter
print(f"tracks closer than {PAD} mm to a foreign courtyard: {len(bad)}")
print("worst 20:")
for d,ref,n,g in bad[:20]: print(f"   {d:+.3f}  {ref:5s} vs {n:14s} {g}")
print("\nby footprint:", dict(Counter(r for _,r,_,_ in bad).most_common(12)))
