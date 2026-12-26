"""Doodle engine: every material is a pen pattern, every fill is a riso plate."""
import math, random

class Doodle:
    def __init__(s, seed=8, amp=1.5):
        s.r = random.Random(seed); s.amp = amp; s.n = 0; s.defs = []; s.out = []
    # ---- the hand -------------------------------------------------------
    def j(s, a): return s.r.uniform(-a, a)
    def walk(s, pts, closed=False, amp=None, step=26):
        amp = s.amp if amp is None else amp
        P = list(pts) + ([pts[0]] if closed else [])
        q = []
        for (x0, y0), (x1, y1) in zip(P, P[1:]):
            d = math.hypot(x1-x0, y1-y0); n = max(1, int(d/step))
            bow = s.j(amp*.9); nx, ny = ((y0-y1)/d, (x1-x0)/d) if d else (0, 0)
            for i in range(n):
                t = i/n; b = math.sin(math.pi*t)*bow
                q.append((x0+(x1-x0)*t+nx*b+s.j(amp*.35), y0+(y1-y0)*t+ny*b+s.j(amp*.35)))
        if not closed: q.append((P[-1][0]+s.j(amp*.5), P[-1][1]+s.j(amp*.5)))
        return q
    def d(s, pts, closed=False, amp=None, step=26):
        q = s.walk(pts, closed, amp, step)
        t = 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in q)
        return t+('Z' if closed else '')
    def curve(s, f, n=24, amp=.5):
        """smooth hand curve through f(t), t in 0..1"""
        P = [f(i/n) for i in range(n+1)]; P = [(x+s.j(amp), y+s.j(amp)) for x, y in P]
        return s.smooth(P)
    @staticmethod
    def smooth(P):
        t = f'M{P[0][0]:.1f} {P[0][1]:.1f}'
        for i in range(1, len(P)-1):
            mx, my = (P[i][0]+P[i+1][0])/2, (P[i][1]+P[i+1][1])/2
            t += f'Q{P[i][0]:.1f} {P[i][1]:.1f} {mx:.1f} {my:.1f}'
        return t+f'L{P[-1][0]:.1f} {P[-1][1]:.1f}'
    def ell(s, cx, cy, rx, ry=None, amp=.7, n=None):
        ry = ry or rx; n = n or max(8, int(rx/3)+6); a0 = s.j(3)
        P = [(cx+math.cos(a0+2*math.pi*i/n)*rx+s.j(amp), cy+math.sin(a0+2*math.pi*i/n)*ry+s.j(amp)) for i in range(n)]
        t = ''; m = lambda a, b: ((a[0]+b[0])/2, (a[1]+b[1])/2)
        x, y = m(P[-1], P[0]); t = f'M{x:.1f} {y:.1f}'
        for i in range(n):
            x, y = m(P[i], P[(i+1) % n]); t += f'Q{P[i][0]:.1f} {P[i][1]:.1f} {x:.1f} {y:.1f}'
        return t+'Z'
    # ---- marks ----------------------------------------------------------
    def line(s, d, w=2.2): s.out.append(f'<path class="l" d="{d}" stroke-width="{w+s.j(.25):.1f}"/>')
    def blk(s, d): s.out.append(f'<path class="s" d="{d}"/>')
    def wht(s, d, w=0): s.out.append(f'<path class="w" d="{d}"'+(f' stroke="#111" stroke-width="{w}"' if w else '')+'/>')
    def ink(s, d, plate, dx=None, dy=None):
        off = {'o': (3.2, 2.2), 'b': (-2.6, 2.8), 'y': (1.5, -3), 'O': (3.2, 2.2), 'B': (-2.6, 2.8), 'Y': (1.5, -3)}[plate]
        s.out.append(f'<path class="c {"t" if plate.islower() else "f"}{plate.lower()}" d="{d}" transform="translate({off[0]} {off[1]})"/>')
    # ---- material patterns, bbox based -----------------------------------
    def pat(s, m, x0, y0, x1, y1, k=1.0):
        r = s.r; L = []; w = 2.0
        if m == 'brick':
            h = 11*k; y = y0; row = 0
            while y < y1:
                L.append(s.d([(x0, y), (x1, y)], amp=1.1, step=60)); x = x0+(row % 2)*13*k+s.j(3)
                while x < x1: L.append(f'M{x:.1f} {y:.1f}l{s.j(1):.1f} {h:.1f}'); x += 26*k+s.j(3)
                y += h+s.j(.8); row += 1
            w = 1.7
        elif m == 'wood':
            x = x0+6*k
            while x < x1:
                L.append(s.d([(x, y0), (x+s.j(1), y1)], amp=1.4, step=50))
                if r.random() < .3:
                    yy = r.uniform(y0, y1); L.append(s.ell(x+5*k, yy, 2.2, 5, .3, 7))
                x += 10*k+s.j(1.5)
        elif m == 'tiles':
            rr = 8.5*k; y = y0; row = 0
            while y < y1+rr:
                x = x0-rr+(row % 2)*rr; t = f'M{x:.1f} {y:.1f}'
                while x < x1+rr: t += f'q{rr*.1:.1f} {rr*1.15+s.j(1):.1f} {rr:.1f} {rr*1.1:.1f}q{rr*.9:.1f} {-.1*rr:.1f} {rr:.1f} {-rr*1.1:.1f}'; x += 2*rr
                L.append(t); y += rr*1.05; row += 1
        elif m == 'glass':
            x = x0-(y1-y0)*.6; g = 0
            while x < x1:
                L.append(s.d([(x, y1), (x+(y1-y0)*.6, y0)], amp=1, step=70)); g += 1
                x += (7 if g % 4 else 30)*k+s.j(2)
        elif m == 'steel':
            y = y0+5*k; g = 0
            while y < y1: L.append(s.d([(x0, y), (x1, y)], amp=.8, step=70)); g += 1; y += (5 if g % 2 else 15)*k+s.j(.7)
        elif m == 'limestone':
            h = 24*k; y = y0; row = 0
            while y < y1:
                L.append(s.d([(x0, y), (x1, y)], amp=1.3, step=60)); x = x0+(row % 2)*24*k+s.j(6)
                while x < x1:
                    L.append(f'M{x:.1f} {y:.1f}l{s.j(1.5):.1f} {h:.1f}')
                    if r.random() < .4: L.append(f'M{x+9*k:.1f} {y+h*.4:.1f}l{8*k:.1f} {s.j(1.5):.1f}')
                    x += 48*k+s.j(8)
                y += h+s.j(1); row += 1
        elif m in ('concrete', 'gravel', 'plaster'):
            a = (x1-x0)*(y1-y0)/(k*k); n = int(a/{'concrete': 210, 'gravel': 120, 'plaster': 520}[m])
            for _ in range(min(n, 700)):
                x, y = r.uniform(x0, x1), r.uniform(y0, y1)
                if m == 'concrete': L.append(f'M{x:.0f} {y:.0f}l.1 0' if r.random() < .75 else f'M{x:.0f} {y:.0f}l4 6l4 -6z')
                elif m == 'gravel': L.append(s.ell(x, y, r.uniform(2.5, 5)*k, r.uniform(2, 4)*k, .6, 6))
                else: L.append(f'M{x:.0f} {y:.0f}q4 -3 8 {s.j(2):.1f}')
            w = 3.2 if m == 'concrete' else 1.8
        elif m == 'cobblestone':
            h = 13*k; y = y0+h/2; row = 0
            while y < y1+h:
                x = x0+(row % 2)*11*k
                while x < x1+10: rx = (9.5+s.j(1.6))*k; L.append(s.ell(x, y+s.j(1), rx, h*.42, .7, 8)); x += 22*k+s.j(1.5)
                y += h; row += 1
        elif m == 'slate':
            h = 13*k; y = y0; row = 0
            while y < y1:
                L.append(s.d([(x0, y), (x1, y)], amp=1, step=60)); x = x0+(row % 2)*7*k
                while x < x1: L.append(f'M{x:.1f} {y:.1f}l0 {h*.95:.1f}'); x += 14*k+s.j(1.5)
                y += h; row += 1
        elif m == 'asphalt':
            for _ in range(int((x1-x0)*(y1-y0)/(130*k*k))):
                x, y = r.uniform(x0, x1), r.uniform(y0, y1); L.append(f'M{x:.0f} {y:.0f}l.1 0')
            w = 2.4
        elif m == 'plastic':
            y = y0
            while y < y1:
                t = f'M{x0:.1f} {y:.1f}'; x = x0
                while x < x1: t += f'q{6*k:.1f} {-7*k:.1f} {12*k:.1f} 0t{12*k:.1f} 0'; x += 24*k
                L.append(t); y += 11*k
        elif m == 'unknown':
            y = y0+12*k
            while y < y1+10:
                x = x0+8*k+s.r.uniform(0, 12)
                while x < x1: L.append(f'M{x-4*k:.1f} {y-7*k:.1f}q{1*k:.1f} {-6*k:.1f} {5*k:.1f} {-5*k:.1f}q{6*k:.1f} {2*k:.1f} {1*k:.1f} {7*k:.1f}q{-3*k:.1f} {2*k:.1f} {-2*k:.1f} {5*k:.1f}m0 {5*k:.1f}l.1 0'); x += 26*k
                y += 25*k
        import re
        t = re.sub(r'\d{2,}\.\d', lambda q: str(round(float(q[0]))), ''.join(L))
        return f'<path class="l" stroke-width="{w}" d="{t}"/>'
    # ---- a surface = knock-out + plate + clipped material + outline --------
    def surf(s, pts, mat=None, plate='', k=1.0, w=4, d=None, bb=None):
        d = d or s.d(pts, True)
        if bb is None: xs = [p[0] for p in pts]; ys = [p[1] for p in pts]; bb = (min(xs), min(ys), max(xs), max(ys))
        s.out.append(f'<path class="k" d="{d}"/>')
        for p in plate: s.ink(d, p)
        if mat:
            s.n += 1; i = f'q{s.n}'; s.defs.append(f'<clipPath id="{i}"><path d="{d}"/></clipPath>')
            s.out.append(f'<g clip-path="url(#{i})">{s.pat(mat, *bb, k)}</g>')
        s.out.append(f'<path class="l" stroke-width="{w}" d="{d}"/>')
    def rect(s, x, y, ww, hh, **k): s.surf([(x, y), (x+ww, y), (x+ww, y+hh), (x, y+hh)], **k)
    def open(s, mat, place=''): s.out.append(f'<g class="b" data-m="{mat}"'+(f' data-p="{place}"' if place else '')+'>')
    def close(s): s.out.append('</g>')
    def win(s, x, y, w, h, kind='sq', lit=False):
        if kind == 'arch':
            d = f'M{x:.1f} {y+h:.1f}L{x+s.j(1):.1f} {y+w/2:.1f}Q{x:.1f} {y:.1f} {x+w/2:.1f} {y+s.j(1):.1f}Q{x+w:.1f} {y:.1f} {x+w:.1f} {y+w/2:.1f}L{x+w+s.j(1):.1f} {y+h:.1f}Z'
        elif kind == 'o': d = s.ell(x+w/2, y+h/2, w/2, h/2, .5, 9)
        else: d = s.d([(x, y), (x+w, y), (x+w, y+h), (x, y+h)], True, .8, 40)
        if lit: s.wht(d, 2.6)
        else: s.blk(d)
    def wins(s, x, y, w, h, nx, ny, kind='sq', fill=.5, lit=.35):
        cw, ch = w/nx, h/ny
        for a in range(nx):
            for b in range(ny): s.win(x+cw*(a+.5-fill/2)+s.j(.8), y+ch*(b+.5-fill/2)+s.j(.8), cw*fill, ch*fill, kind, s.r.random() < lit)
