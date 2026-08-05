#!/usr/bin/env python3
"""Layout-discipline checks that KiCad's DRC cannot express.

Usage:  python3 tools/check_layout.py [board.kicad_pcb] [--quiet]
Exit code 1 if any check fails, so it works as a pre-commit hook.
"""
import sys, os, math, json, re
from collections import defaultdict

GRID   = 0.1      # mm, the anchor grid for placed points
NOISE  = 0.0005   # mm, "within half a micron of a grid line but not on it"
ANG_TOL= 0.05     # degrees

def tokenize(s):
    out=[];i=0;n=len(s)
    while i<n:
        c=s[i]
        if c in '()': out.append(c); i+=1
        elif c=='"':
            j=i+1;b=[]
            while s[j]!='"' or s[j-1]=='\\': b.append(s[j]);j+=1
            out.append(('s',''.join(b)));i=j+1
        elif c.isspace(): i+=1
        else:
            j=i
            while j<n and not s[j].isspace() and s[j] not in '()"': j+=1
            out.append(('a',s[i:j]));i=j
    return out

def parse(ts):
    st=[[]]
    for t in ts:
        if t=='(': st.append([])
        elif t==')': v=st.pop(); st[-1].append(v)
        else: st[-1].append(t[1])
    return st[0][0]

def kids(n,k): return [c for c in n if isinstance(c,list) and c and c[0]==k]
def kid(n,k):
    x=kids(n,k); return x[0] if x else None
def val(n,k,i=1):
    x=kid(n,k); return x[i] if (x and len(x)>i) else None

def load(path):
    tree=parse(tokenize(open(path).read()))
    pads=set()
    for fp in kids(tree,'footprint'):
        at=kid(fp,'at'); ox,oy=float(at[1]),float(at[2])
        oa=float(at[3]) if len(at)>3 else 0.0
        r=math.radians(-oa)
        for pd in kids(fp,'pad'):
            a=kid(pd,'at'); px,py=float(a[1]),float(a[2])
            dx=px*math.cos(r)-py*math.sin(r); dy=px*math.sin(r)+py*math.cos(r)
            pads.add((round(ox+dx,6),round(oy+dy,6)))
    segs=[]
    for s in kids(tree,'segment'):
        a=kid(s,'start'); b=kid(s,'end')
        segs.append(dict(a=(float(a[1]),float(a[2])), b=(float(b[1]),float(b[2])),
                         w=float(val(s,'width')), layer=val(s,'layer'), net=val(s,'net')))
    vias=[]
    for v in kids(tree,'via'):
        a=kid(v,'at')
        vias.append(dict(p=(float(a[1]),float(a[2])), size=float(val(v,'size')),
                         drill=float(val(v,'drill')), net=val(v,'net')))
    return segs, vias, pads

def ang(p,q): return math.degrees(math.atan2(q[1]-p[1], q[0]-p[0])) % 360
def is_diag(a): return abs((a % 90) - 45) < ANG_TOL
def on45(a):    return min(a % 45, 45 - (a % 45)) < ANG_TOL
def T(p):       return (round(p[0],4), round(p[1],4))

def check(path):
    segs, vias, pads = load(path)
    idx=defaultdict(list)
    for i,s in enumerate(segs):
        idx[T(s['a'])].append((i,'a')); idx[T(s['b'])].append((i,'b'))
    F=[]                                   # (rule, location, detail)

    # --- legs attached to each via -------------------------------------
    for v in vias:
        P=T(v['p']); legs=[]
        for i,e in idx.get(P,[]):
            s=segs[i]; o=T(s['b'] if e=='a' else s['a'])
            if o==P: continue
            legs.append((s['layer'], ang(P,o)))
        # a via is "mid-run" if any two legs are collinear-opposite
        for i in range(len(legs)):
            for j in range(i+1,len(legs)):
                d=abs(legs[i][1]-legs[j][1])%360; d=min(d,360-d)
                if abs(d-180)<ANG_TOL and is_diag(legs[i][1]):
                    same = legs[i][0]==legs[j][0]
                    F.append(('via-mid-diagonal', P,
                              f"net {v['net']}, {'same-layer '+legs[i][0] if same else 'cross-layer'} "
                              f"run at {legs[i][1]:.0f} deg"))
                    break
            else: continue
            break
        # via centre: which grid family does it land on?
        fam=None
        for g in (0.1,0.05,0.025,0.0125):
            if all(abs(c-round(c/g)*g) < 1e-7 for c in v['p']): fam=g; break
        if fam is None:
            F.append(('via-off-any-grid', P, f"net {v['net']}, lands on no grid down to 0.0125 mm"))
        elif fam != GRID:
            F.append(('via-off-anchor-grid', P, f"net {v['net']}, on the {fam} mm sub-grid, "
                      f"not the {GRID} mm anchor grid"))

    # --- segment angles --------------------------------------------------
    for s in segs:
        if s['a']==s['b']: continue
        a=ang(s['a'],s['b'])
        if not on45(a):
            F.append(('segment-off-45', T(s['a']),
                      f"net {s['net']}, {a:.3f} deg, len {math.dist(s['a'],s['b']):.3f} mm"))

    # --- acute corners (same layer, included angle < 90) ------------------
    for pt,lst in idx.items():
        by=defaultdict(list)
        for i,e in lst:
            s=segs[i]; o=T(s['b'] if e=='a' else s['a'])
            if o==pt: continue
            by[s['layer']].append((ang(pt,o), s['net']))
        for lay,ds in by.items():
            if len(ds)!=2: continue
            d=abs(ds[0][0]-ds[1][0])%360; d=min(d,360-d)
            if d < 90-ANG_TOL:
                F.append(('acute-corner', pt, f"net {ds[0][1]}, {lay}, included {d:.1f} deg"))

    # --- sub-micron grid contamination -----------------------------------
    noisy=0
    for s in segs:
        for p in (s['a'],s['b']):
            if (round(p[0],6),round(p[1],6)) in pads: continue   # follows a pad, not the grid
            for c in p:
                for g in (0.1,0.05,0.025,0.0125):
                    r=abs(c-round(c/g)*g)
                    if 1e-9 < r < NOISE: noisy+=1; break
                    if r < 1e-9: break
    if noisy:
        F.append(('grid-noise', None, f"{noisy} free track-endpoint coordinates sit within "
                  f"{NOISE*1000:.1f} um of a grid line without being on it "
                  f"(pad-centre endpoints excluded - those follow the land pattern)"))
    return F

def fingerprint(F):
    """Stable identity per finding. Aggregate rules keep a count instead."""
    fp=defaultdict(int); loc=set()
    for rule,l,det in F:
        if l is None:
            m=re.match(r'(\d+)',det); fp[rule]=int(m.group(1)) if m else fp[rule]+1
        else: loc.add(f"{rule}|{l[0]:.4f},{l[1]:.4f}")
    return {'located':sorted(loc),'counted':dict(fp)}

def main():
    args=[a for a in sys.argv[1:] if not a.startswith('--')]
    path=args[0] if args else next(f for f in os.listdir('.') if f.endswith('.kicad_pcb'))
    quiet='--quiet' in sys.argv
    bl=None; label=None
    for a in sys.argv[1:]:
        if a.startswith('--baseline='): bl=a.split('=',1)[1]
        if a.startswith('--as='): label=a.split('=',1)[1]
    F=check(path)
    if '--update-baseline' in sys.argv:
        out=bl or 'tools/layout-baseline.json'
        json.dump(fingerprint(F),open(out,'w'),indent=1)
        print(f"baseline written: {out}  ({len(F)} finding(s) accepted)")
        return 0
    if bl:
        cur=fingerprint(F)
        try: base=json.load(open(bl))
        except FileNotFoundError:
            print(f"no baseline at {bl} - run with --update-baseline first"); return 1
        new=[x for x in cur['located'] if x not in set(base['located'])]
        grew=[(k,v,base['counted'].get(k,0)) for k,v in cur['counted'].items()
              if v > base['counted'].get(k,0)]
        if not new and not grew:
            fixed=len(set(base['located']))-len(set(cur['located']))
            print(f"layout check: no new findings"
                  + (f" ({fixed} fewer than baseline - consider --update-baseline)" if fixed>0 else ""))
            return 0
        print("layout check: NEW findings not in the baseline\n")
        for x in new:
            rule,loc=x.split('|'); print(f"    {rule:22s} at ({loc})")
        for k,v,b in grew:
            print(f"    {k:22s} count rose {b} -> {v}")
        print("\n  fix them, or accept with:")
        print(f"      python3 tools/check_layout.py {label or path} --baseline={bl} --update-baseline")
        return 1
    by=defaultdict(list)
    for rule,loc,det in F: by[rule].append((loc,det))
    order=['via-mid-diagonal','via-off-any-grid','segment-off-45','acute-corner',
           'via-off-anchor-grid','grid-noise']
    for rule in order:
        if rule not in by: continue
        print(f"\n{rule}  ({len(by[rule])})")
        for loc,det in by[rule][:40 if not quiet else 5]:
            print(f"    {str(loc) if loc else '':22s} {det}")
        if len(by[rule])>(40 if not quiet else 5):
            print(f"    ... {len(by[rule])-(40 if not quiet else 5)} more")
    print(f"\n{len(F)} finding(s) across {len(by)} rule(s)" if F else "\nclean")
    return 1 if F else 0

if __name__=='__main__':
    sys.exit(main())
