#!/usr/bin/env python3
"""Layout-discipline checks that KiCad's DRC cannot express.

Usage:  python3 tools/check_layout.py [board.kicad_pcb] [--quiet] [--drc]
Exit code 1 if any check fails, so it works as a pre-commit hook.
"""
import sys, os, math, json, re
from collections import defaultdict

GRID   = 0.1      # mm, the anchor grid for placed points
GRIDS_OK=(0.1,0.05)  # mm, grid families accepted for placement. 0.05 admitted 2026-08-05:
                  # fine-pitch escapes cannot always land on 0.1 and the snap pass targets 0.05.
NOISE  = 0.0005   # mm, "within half a micron of a grid line but not on it"
ANG_TOL= 0.05     # degrees
RUNT   = min(GRIDS_OK)  # mm, shortest *deliberate* segment == one step of the FINEST accepted
                  # grid. Anything shorter proves an endpoint is off every accepted grid, so it
                  # was not placed by hand - it is a reroute leftover. This is derived, not
                  # tuned: widening GRIDS_OK necessarily loosens the runt net by the same factor.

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
    pads=set(); padgeo=[]
    for fp in kids(tree,'footprint'):
        at=kid(fp,'at'); ox,oy=float(at[1]),float(at[2])
        oa=float(at[3]) if len(at)>3 else 0.0
        r=math.radians(-oa)
        ref=next((p[2] for p in kids(fp,'property') if len(p)>2 and p[1]=='Reference'),'?')
        for pd in kids(fp,'pad'):
            a=kid(pd,'at'); px,py=float(a[1]),float(a[2])
            dx=px*math.cos(r)-py*math.sin(r); dy=px*math.sin(r)+py*math.cos(r)
            pads.add((round(ox+dx,6),round(oy+dy,6)))
            # Pad ANGLES are absolute in this file - the footprint rotation is already
            # folded in (HISTORY.md 2026-08-01). Pad POSITIONS are relative and rotate.
            # Adding oa here is the known-wrong model that once claimed 88 phantom shorts.
            sz=kid(pd,'size'); lay=kid(pd,'layers') or []; rr=val(pd,'roundrect_rratio')
            padgeo.append(dict(c=(ox+dx,oy+dy), a=float(a[3]) if len(a)>3 else 0.0,
                               shape=pd[3], type=pd[2], w=float(sz[1]), h=float(sz[2]),
                               rr=float(rr) if rr else 0.25, layers=set(lay[1:]),
                               net=val(pd,'net') or '', ref=ref, num=pd[1]))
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
    return segs, vias, pads, padgeo

def in_pad(p,pd):
    """point inside pad copper. All shapes on this board are convex, so a segment with
    both endpoints inside is wholly inside."""
    qx,qy=p[0]-pd['c'][0], p[1]-pd['c'][1]; ra=math.radians(pd['a'])
    u=qx*math.cos(ra)-qy*math.sin(ra); v=qx*math.sin(ra)+qy*math.cos(ra)
    hw,hh=pd['w']/2,pd['h']/2; s=pd['shape']
    if s=='circle': return math.hypot(u,v)<=hw+1e-9
    if s=='rect':   return abs(u)<=hw+1e-9 and abs(v)<=hh+1e-9
    if s in ('roundrect','oval'):
        r=pd['rr']*min(pd['w'],pd['h']) if s=='roundrect' else min(hw,hh)
        if abs(u)>hw+1e-9 or abs(v)>hh+1e-9: return False
        du=max(abs(u)-(hw-r),0.0); dv=max(abs(v)-(hh-r),0.0)
        return du*du+dv*dv<=r*r+1e-9
    return False

def wedge_apex(pt,h1,w1,h2,w2):
    """Apex of the NON-COPPER wedge between two tracks leaving pt at headings h1/h2.

    The vertex itself is never the apex: each track contributes half its width, so the
    two inner edges only meet some distance out along the bisector. For equal widths
    that distance is (w/2)/sin(theta/2) - 0.392 mm for two 0.3 mm tracks at 45 deg.
    Returns None if the edges are parallel (no apex).
    """
    u1=(math.cos(math.radians(h1)), math.sin(math.radians(h1)))
    u2=(math.cos(math.radians(h2)), math.sin(math.radians(h2)))
    bx,by=u1[0]+u2[0], u1[1]+u2[1]          # bisector, points INTO the wedge
    bl=math.hypot(bx,by)
    if bl<1e-9: return None                  # anti-parallel: no wedge
    bx,by=bx/bl,by/bl
    def inward_normal(u):
        d=bx*u[0]+by*u[1]                    # strip the along-track component
        nx,ny=bx-d*u[0], by-d*u[1]
        n=math.hypot(nx,ny)
        return (nx/n,ny/n) if n>1e-9 else None
    n1,n2=inward_normal(u1),inward_normal(u2)
    if n1 is None or n2 is None: return None
    p1=(pt[0]+n1[0]*w1/2, pt[1]+n1[1]*w1/2)  # inner edge of track 1
    p2=(pt[0]+n2[0]*w2/2, pt[1]+n2[1]*w2/2)
    det=-(u1[0]*u2[1]-u1[1]*u2[0])
    if abs(det)<1e-9: return None
    dx,dy=p2[0]-p1[0], p2[1]-p1[1]
    t=(-dx*u2[1]+u2[0]*dy)/det
    return (p1[0]+t*u1[0], p1[1]+t*u1[1])

def wedge_buried(pt,h1,w1,h2,w2,lay,net,padgeo):
    """True if a same-net pad at this vertex fills the wedge, so no notch ever forms.

    Two tracks fanning out of a pad look acute measured centreline-to-centreline, but
    the pad body occupies the apex and the gap only opens - widening - at the pad edge.
    That is ordinary routing, not an acid trap (2026-08-05: all 6 findings were this).
    Uses in_pad(), so roundrect corner radii are honoured rather than approximated.
    """
    a=wedge_apex(pt,h1,w1,h2,w2)
    if a is None: return False
    for pd in padgeo:
        if pd['net']!=net: continue
        if not (lay in pd['layers'] or '*.Cu' in pd['layers']): continue
        if T(pd['c'])!=T(pt): continue
        if in_pad(a,pd): return True
    return False

def pad_support(pd,dx,dy):
    """pad half-extent along a unit direction, in the pad's own frame"""
    ra=math.radians(pd['a'])
    u=dx*math.cos(ra)-dy*math.sin(ra); v=dx*math.sin(ra)+dy*math.cos(ra)
    if pd['shape']=='circle': return pd['w']/2
    return abs(u)*pd['w']/2+abs(v)*pd['h']/2

def pad_swallows(s,padgeo):
    """(pad, spilt) if this segment's centreline lies in a same-net pad. spilt = the swept
    copper escapes the pad edge, which DOES alter the fabricated pad outline."""
    for pd in padgeo:
        if pd['net']!=s['net']: continue
        if not (s['layer'] in pd['layers'] or '*.Cu' in pd['layers']): continue
        if not (in_pad(s['a'],pd) and in_pad(s['b'],pd)): continue
        vx,vy=s['b'][0]-s['a'][0], s['b'][1]-s['a'][1]; L=math.hypot(vx,vy)
        nx,ny=(-vy/L,vx/L) if L>1e-12 else (1.0,0.0)
        spilt=[c for c in [(q[0]+g*nx*s['w']/2, q[1]+g*ny*s['w']/2)
                           for q in (s['a'],s['b']) for g in (1,-1)] if not in_pad(c,pd)]
        return pd,spilt
    return None,None

def ang(p,q): return math.degrees(math.atan2(q[1]-p[1], q[0]-p[0])) % 360
def sep(a,b):
    """included angle between two headings leaving a shared point, 0..180"""
    d=abs(a-b)%360; return min(d,360-d)
def is_diag(a): return abs((a % 90) - 45) < ANG_TOL
def on45(a):    return min(a % 45, 45 - (a % 45)) < ANG_TOL
def T(p):       return (round(p[0],4), round(p[1],4))

def seg_x(a,b,c,d):
    """Intersection of segments ab and cd: (point, u) with u the parameter along cd,
    or (None, None). Parallel/collinear pairs return None - a trace running ALONG a
    gate line is entering pads, which the caller's in_pad test already exempts."""
    r=(b[0]-a[0], b[1]-a[1]); s=(d[0]-c[0], d[1]-c[1])
    den=r[0]*s[1]-r[1]*s[0]
    if abs(den)<1e-12: return None,None
    t=((c[0]-a[0])*s[1]-(c[1]-a[1])*s[0])/den
    u=((c[0]-a[0])*r[1]-(c[1]-a[1])*r[0])/den
    if -1e-9<=t<=1+1e-9 and -1e-9<=u<=1+1e-9:
        return (a[0]+t*r[0], a[1]+t*r[1]), u
    return None,None

def pt_seg(p,a,b):
    """distance from point p to segment ab"""
    vx,vy=b[0]-a[0],b[1]-a[1]; ll=vx*vx+vy*vy
    if ll==0: return math.dist(p,a)
    u=max(0.0,min(1.0,((p[0]-a[0])*vx+(p[1]-a[1])*vy)/ll))
    return math.hypot(p[0]-(a[0]+u*vx), p[1]-(a[1]+u*vy))

def edge_gap(s,t):
    """copper edge-to-edge gap between two track segments (centreline dist - half-widths).
    Endpoint-based, so it under-reports only for crossing segments - which DRC catches."""
    d=min(pt_seg(s['a'],t['a'],t['b']), pt_seg(s['b'],t['a'],t['b']),
          pt_seg(t['a'],s['a'],s['b']), pt_seg(t['b'],s['a'],s['b']))
    return d-(s['w']+t['w'])/2

def check(path):
    segs, vias, pads, padgeo = load(path)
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
        elif fam not in GRIDS_OK:
            F.append(('via-off-anchor-grid', P, f"net {v['net']}, on the {fam} mm sub-grid, "
                      f"finer than the accepted {'/'.join(str(g) for g in GRIDS_OK)} mm grid(s)"))

    # --- segment angles --------------------------------------------------
    for s in segs:
        if s['a']==s['b']: continue
        a=ang(s['a'],s['b'])
        if not on45(a):
            F.append(('segment-off-45', T(s['a']),
                      f"net {s['net']}, {a:.3f} deg, len {math.dist(s['a'],s['b']):.3f} mm"))

    # --- runt segments: reroute leftovers ---------------------------------
    # These are NOT dangling stubs - they are wired at both ends, sitting mid-run
    # at a corner, which is what makes them render as a "bump". KiCad's own
    # Cleanup Tracks & Vias will not remove them: it only deletes dangling ends
    # and merges *collinear* pairs, and a runt at a corner is neither.
    swallowed=0
    for s in segs:
        ln=math.dist(s['a'],s['b'])
        if ln>=RUNT-1e-6: continue   # eps: a clean one-step segment must not trip on float error
        # A runt wholly inside its own pad's copper is invisible in the artwork - gerber is a
        # union, so it contributes nothing. Rerouting it would move the pad entry point (a real
        # change to exit angle and escape clearance) to fix a no-op. Counted, not listed.
        # Spilling past the pad edge is the opposite: it reshapes the pad, and DRC is relaxed
        # to 0.13-0.15 mm at exactly the fine-pitch escapes where that bites (scratch-001.kicad_dru).
        pd,spilt=pad_swallows(s,padgeo)
        if pd is not None:
            if spilt:
                F.append(('track-runt-spill', T(s['a']),
                          f"net {s['net']}, {s['layer']}, len {ln*1000:.1f} um inside pad "
                          f"{pd['ref']}.{pd['num']} but {len(spilt)}/4 copper corners escape it"))
            else: swallowed+=1
            continue
        gap=min((edge_gap(s,t) for t in segs
                 if t['layer']==s['layer'] and t['net']!=s['net']), default=float('inf'))
        # is it collinear with a neighbour (an invisible split) or a real kink?
        kink=False
        for e in ('a','b'):
            p=T(s[e]); q=T(s['b'] if e=='a' else s['a'])
            if p==q: continue
            out=ang(p,q)
            for i,e2 in idx.get(p,[]):
                t=segs[i]
                if t is s or t['layer']!=s['layer']: continue
                o=T(t['b'] if e2=='a' else t['a'])
                if o==p: continue
                d=abs(ang(p,o)-out)%360; d=min(d,360-d)
                if abs(d-180)>=ANG_TOL: kink=True
        F.append(('track-runt', T(s['a']),
                  f"net {s['net']}, {s['layer']}, len {ln*1000:.1f} um "
                  f"(< one {RUNT} mm grid step), w {s['w']:.3f}, "
                  f"{'kinks the run' if kink else 'collinear split'}, "
                  f"nearest foreign track {gap:.3f} mm"))

    # --- trace enters a pad off-centre far enough to hang over its edge ----
    # Only meaningful when the trace WOULD fit inside the pad if centred. A 0.3 mm track into
    # U1's 0.2799 mm pad must overhang - that is the netclass against the land pattern, not a
    # routing error, and flagging it would bury the real case in 50+ inevitabilities.
    for s in segs:
        L=math.dist(s['a'],s['b'])
        if L<1e-9: continue
        nx,ny=-(s['b'][1]-s['a'][1])/L, (s['b'][0]-s['a'][0])/L
        for pd in padgeo:
            if pd['net']!=s['net']: continue
            if not (s['layer'] in pd['layers'] or '*.Cu' in pd['layers']): continue
            ins=[e for e in ('a','b') if in_pad(s[e],pd)]
            if len(ins)!=1: continue
            p=s[ins[0]]
            room=pad_support(pd,nx,ny)
            if s['w']/2 > room-1e-6: continue          # cannot fit even centred
            over=abs((p[0]-pd['c'][0])*nx+(p[1]-pd['c'][1])*ny) + s['w']/2 - room
            if over>0.005:
                F.append(('pad-entry-offset', T(p),
                          f"net {s['net']}, {s['layer']}, pad {pd['ref']}.{pd['num']} - "
                          f"{s['w']:.2f} mm trace enters off-centre and overhangs the pad edge "
                          f"by {over*1000:.0f} um (it would fit centred)"))

    # --- traces threading a 0.1-in connector must run dead-centre between pins ----
    # Between two pins of a 2.54 mm header the free gap is ~0.84 mm; a 0.2 mm trace
    # fits with margin either way, so DRC stays silent until the netclass floor is
    # actually hit - but every micron off the midline is clearance donated from one
    # pin to the other for nothing. Requested as a gate 2026-08-17.
    # A "gate" is the segment between two pad centres exactly one pitch apart, on any
    # footprint with >=2 plated TH pads whose minimum pad spacing is the 2.54 mm pitch
    # (that is what "a 0.1-in connector" means structurally - no refdes list to rot).
    # A crossing inside either pad's copper is a pad entry, not a thread - exempt.
    PITCH=2.54; PITCH_TOL=0.02; GATE_TOL=0.005
    byref=defaultdict(list)
    for pd in padgeo:
        if pd['type']=='thru_hole': byref[pd['ref']].append(pd)
    seen_gate=set()
    for ref,pds in sorted(byref.items()):
        if len(pds)<2: continue
        dmin=min(math.dist(p['c'],q['c']) for i,p in enumerate(pds) for q in pds[i+1:])
        if abs(dmin-PITCH)>PITCH_TOL: continue
        gates=[(p,q) for i,p in enumerate(pds) for q in pds[i+1:]
               if abs(math.dist(p['c'],q['c'])-PITCH)<=PITCH_TOL]
        for s in segs:
            for p,q in gates:
                x,u=seg_x(s['a'],s['b'],p['c'],q['c'])
                if x is None: continue
                if in_pad(x,p) or in_pad(x,q): continue
                off=abs(u-0.5)*math.dist(p['c'],q['c'])
                if off<=GATE_TOL: continue
                key=(ref,p['num'],q['num'],s['net'],s['layer'],T(x))
                if key in seen_gate: continue      # polyline vertex ON the gate line
                seen_gate.add(key)
                F.append(('pin-gate-offset', T(x),
                          f"net {s['net']}, {s['layer']}, threads {ref} pins "
                          f"{p['num']}/{q['num']} {off*1000:.0f} um off the midline "
                          f"(centre is {(p['c'][0]+q['c'][0])/2:.3f},{(p['c'][1]+q['c'][1])/2:.3f})"))

    if swallowed:
        F.append(('track-runt-in-pad', None, f"{swallowed} runt(s) lie wholly inside their own "
                  f"pad's copper - invisible in the artwork, safe to leave. KiCad's "
                  f"Tools > Cleanup Tracks & Vias > 'Delete tracks fully inside pads' clears "
                  f"them - but that checkbox has no length limit and takes 51 segments on this "
                  f"board, including 3 inside U1's EPAD. Prefer selective deletion"))

    # --- duplicate overlapping copper -------------------------------------
    # Two segments leaving a shared point on the same layer and net with the SAME heading:
    # the shorter lies entirely inside the longer, so it contributes nothing. Invisible on
    # screen - it sits exactly under another track - and well above any runt threshold, so
    # neither the eye nor track-runt finds it. KiCad's track_angle reports these as 0 deg
    # but misses the case where a third segment shares the joint (HISTORY.md 2026-08-05).
    for pt,lst in idx.items():
        by=defaultdict(list)
        for i,e in lst:
            s=segs[i]; o=T(s['b'] if e=='a' else s['a'])
            if o==pt: continue
            by[(s['layer'],s['net'])].append((ang(pt,o), i))
        for (lay,net),ds in by.items():
            for m in range(len(ds)):
                for n in range(m+1,len(ds)):
                    d=abs(ds[m][0]-ds[n][0])%360; d=min(d,360-d)
                    if d>=ANG_TOL: continue
                    s1,s2=segs[ds[m][1]],segs[ds[n][1]]
                    L1=math.dist(s1['a'],s1['b']); L2=math.dist(s2['a'],s2['b'])
                    sh,lg=(s1,s2) if L1<=L2 else (s2,s1)
                    covered = sh['w']<=lg['w']+1e-9
                    F.append(('track-overlap', pt,
                              f"net {net}, {lay}, {min(L1,L2):.3f} mm segment lies inside a "
                              f"{max(L1,L2):.3f} mm one at {ds[m][0]:.0f} deg"
                              + ("" if covered else
                                 f" - but it is WIDER ({sh['w']} vs {lg['w']}), so deleting it "
                                 f"would remove copper")))

    # --- acute corners (same layer, included angle < 90) ------------------
    for pt,lst in idx.items():
        by=defaultdict(list)
        for i,e in lst:
            s=segs[i]; o=T(s['b'] if e=='a' else s['a'])
            if o==pt: continue
            by[s['layer']].append((ang(pt,o), s['net'], s['w']))
        for lay,ds in by.items():
            hs=[h for h,_,_ in ds]
            # A leg with a collinear partner is part of a straight through-run, so a 45 deg leg
            # teeing off it is ordinary routing on a 45 deg grid, not an acid trap - the board
            # is full of them and flagging them is noise (2026-08-05). A true V corner has no
            # through-run. Testing per-leg rather than "exactly 2 legs" also catches the
            # 3-leg-no-through-run case, e.g. (126.8, 121.35) headings [0, 45, 270].
            thru={k for k in range(len(hs))
                  if any(j!=k and abs(sep(hs[k],hs[j])-180)<ANG_TOL for j in range(len(hs)))}
            for m in range(len(hs)):
                for n in range(m+1,len(hs)):
                    if m in thru or n in thru: continue
                    d=sep(hs[m],hs[n])
                    if d >= 90-ANG_TOL: continue
                    # A pad at the vertex fills the wedge - see wedge_buried().
                    if wedge_buried(pt, hs[m], ds[m][2], hs[n], ds[n][2],
                                    lay, ds[m][1], padgeo): continue
                    F.append(('acute-corner', pt, f"net {ds[m][1]}, {lay}, included "
                              f"{d:.1f} deg between headings {hs[m]:.0f} and {hs[n]:.0f}"))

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

    # --- DC-DC switch node: top layer, no vias ----------------------------
    # "Inductor traces must be kept on the PCB top layer free of any vias."
    #   - TPS65186 datasheet SLVSB04A, Layout Guidelines, p.47 (rule 3).
    # Both converters switch at 1 MHz. A via in the switch node adds series
    # inductance exactly where dI/dt is highest, and dropping to an inner layer
    # puts the loop return over a plane the node does not reference. DRC cannot
    # express this: it is a net-scoped LAYER restriction, not a clearance or a
    # width, so there is no rule syntax for it.
    #
    # Scope is the switch node only, NOT every net an inductor touches. L1 also
    # sits on VBUS and L2 on GND - a rail and a plane, both of which legitimately
    # carry vias everywhere; scoping by "any net on an inductor pad" would report
    # the whole board. The switch node is identified STRUCTURALLY, as an inductor
    # net with few pads on it, rather than by matching 'Net-(...)' - an auto-name
    # disappears the moment someone labels the net, and a check that silently
    # stops looking is worse than no check. (2026-08-05)
    SWITCH_MAX_PADS = 4
    netpads = defaultdict(int)
    for pd in padgeo:
        if pd['net']: netpads[pd['net']] += 1
    switch = {pd['net'] for pd in padgeo
              if re.match(r'^L\d+$', pd['ref']) and pd['net'] and pd['net'] != 'GND'
              and netpads[pd['net']] <= SWITCH_MAX_PADS}
    for s in segs:
        if s['net'] in switch and s['layer'] != 'F.Cu':
            F.append(('inductor-trace-off-top', T(s['a']),
                      f"net {s['net']} routed on {s['layer']}, len "
                      f"{math.dist(s['a'],s['b']):.3f} mm - TPS65186 p.47 requires the "
                      f"switch node on the top layer"))
    for v in vias:
        if v['net'] in switch:
            F.append(('inductor-trace-via', T(v['p']),
                      f"net {v['net']} - TPS65186 p.47 requires the switch node free of vias"))
    return F

# Reported but never gated. Via grid placement is a judgement call, not a defect: the four GND
# stitching vias at y=128.05 sit on a 7.62 mm (0.300 in) pitch because their legs land on J5.26 /
# .20 / .14 / .8 - every third pin of a 2.54 mm header. They follow an imperial land pattern, and
# snapping them to a metric grid would be bending the board to suit the rule. Keep the visibility,
# drop the block. (2026-08-05)
ADVISORY = {'via-off-any-grid','via-off-anchor-grid'}

# Switched OFF at the user's call, 2026-08-11: not reported, not counted, not gated, not
# baselined. Kept as a name list rather than deleted code so re-enabling is one edit.
#
# Why: volume without a decision attached. Via grid placement was already ADVISORY above for
# exactly this reason, and the two grid rules trade findings between themselves - snapping a
# via off "any grid" just moves it to "anchor grid", so the pair reported 54 findings that a
# clean sweep turned into 34 without a single via being wrong. `via-mid-diagonal` is the same
# shape: a via mid-run on a diagonal is a routing style, and on this board the calls it flags
# are deliberate (the EPD series-resistor fan-out passes straight through its vias by design -
# see the track_angle note in scratch-001.kicad_dru).
#
# ⚠ NOT dropped: `grid-noise`. It is the trigger for `tools/snap.py` - it is what tells you a
# routing session left sub-micron residue behind, and it is one aggregate line, not a list.
# Add it here if that changes.
DROPPED = {'via-mid-diagonal', 'via-off-any-grid', 'via-off-anchor-grid'}

def fingerprint(F):
    """Stable identity per finding. Aggregate rules keep a count instead."""
    fp=defaultdict(int); loc=set()
    for rule,l,det in F:
        if rule in ADVISORY: continue
        if l is None:
            m=re.match(r'(\d+)',det); fp[rule]=int(m.group(1)) if m else fp[rule]+1
        else: loc.add(f"{rule}|{l[0]:.4f},{l[1]:.4f}")
    return {'located':sorted(loc),'counted':dict(fp)}

def run_drc(path, severity='error'):
    """Invoke KiCad's own DRC. Opt-in (--drc) because it is ~100x slower than these checks and,
    unlike them, is PATH-SENSITIVE: kicad-cli resolves .kicad_dru, .kicad_pro, fp-lib-table and
    lib/ from files sitting beside the board under the same basename. Copy a board somewhere
    without them and DRC silently drops every custom rule - phantom clearance errors with the
    first two missing, phantom lib_footprint_issues with the last two."""
    import shutil, subprocess
    if not shutil.which('kicad-cli'):
        print("drc: kicad-cli not found, skipped"); return 0
    d=os.path.dirname(os.path.abspath(path)); base=os.path.basename(path)[:-len('.kicad_pcb')]
    missing=[f for f in (f"{base}.kicad_dru",f"{base}.kicad_pro","fp-lib-table")
             if not os.path.exists(os.path.join(d,f))]
    if missing:
        print(f"drc: WARNING - {', '.join(missing)} not beside the board; "
              f"custom rules and libraries will not resolve")
    r=subprocess.run(['kicad-cli','pcb','drc',f'--severity-{severity}','--exit-code-violations',
                      '-o','/dev/null',path], capture_output=True, text=True)
    for ln in r.stdout.splitlines():
        if re.search(r'violation|unconnected', ln, re.I): print(f"drc: {ln.strip()}")
    if r.returncode: print(f"drc: FAILED (severity={severity})")
    return 1 if r.returncode else 0

def main():
    args=[a for a in sys.argv[1:] if not a.startswith('--')]
    path=args[0] if args else next(f for f in os.listdir('.') if f.endswith('.kicad_pcb'))
    quiet='--quiet' in sys.argv
    bl=None; label=None
    for a in sys.argv[1:]:
        if a.startswith('--baseline='): bl=a.split('=',1)[1]
        if a.startswith('--as='): label=a.split('=',1)[1]
    F=[f for f in check(path) if f[0] not in DROPPED]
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
        # stale baseline entries for now-advisory or dropped rules must not count as "fixed"
        base['located']=[x for x in base['located']
                         if x.split('|')[0] not in ADVISORY and x.split('|')[0] not in DROPPED]
        for r in DROPPED: base['counted'].pop(r, None)
        new=[x for x in cur['located'] if x not in set(base['located'])]
        grew=[(k,v,base['counted'].get(k,0)) for k,v in cur['counted'].items()
              if v > base['counted'].get(k,0)]
        if not new and not grew:
            fixed=len(set(base['located']))-len(set(cur['located']))
            print(f"layout check: no new findings"
                  + (f" ({fixed} fewer than baseline - consider --update-baseline)" if fixed>0 else ""))
            return run_drc(path) if '--drc' in sys.argv else 0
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
    order=['track-overlap','inductor-trace-off-top','inductor-trace-via',
           'via-mid-diagonal','via-off-any-grid','track-runt-spill','pad-entry-offset',
           'pin-gate-offset','track-runt','segment-off-45',
           'acute-corner','via-off-anchor-grid','track-runt-in-pad','grid-noise']
    # Anything not in `order` still prints, at the end. Without this a new rule is counted in
    # the summary and gated against the baseline but NEVER DISPLAYED - it took a deliberate
    # negative test to notice, and the failure mode is a check that looks like it found
    # nothing. Never let the display silently drop a rule. (2026-08-05)
    order = order + [r for r in by if r not in order]
    for rule in order:
        if rule not in by: continue
        print(f"\n{rule}  ({len(by[rule])})"
              + ("   [advisory - reported, never gated]" if rule in ADVISORY else ""))
        for loc,det in by[rule][:40 if not quiet else 5]:
            print(f"    {str(loc) if loc else '':22s} {det}")
        if len(by[rule])>(40 if not quiet else 5):
            print(f"    ... {len(by[rule])-(40 if not quiet else 5)} more")
    print(f"\n{len(F)} finding(s) across {len(by)} rule(s)" if F else "\nclean")
    rc = 1 if [f for f in F if f[0] not in ADVISORY] else 0
    if '--drc' in sys.argv: rc = run_drc(path) or rc
    return rc

if __name__=='__main__':
    sys.exit(main())
