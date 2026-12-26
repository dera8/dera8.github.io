"""UR-MAT flyer: the Louvre courtyard as a small 3D scene, cut into the four layers of the dataset.
Colour, material labels, depth and point cloud are all computed from the same geometry."""
import math
from doodle import Doodle

W, H = 1200, 900
F, CX, CY = 900, 600, 590            # focal length and principal point, in pixels
EX, EY = -4, 6                       # camera position, metres
CUTS = [(-40, -40), (520, 420), (765, 665), (1000, 900), (1260, 1260)]   # x at the top, x at the bottom
INK = {'limestone': '#ffee00', 'slate': '#2b3cff', 'glass': '#00e5e5', 'cobblestone': '#ff8c00', 'water': '#c4c4c4', 'sky': '#8b8b8b', 'steel': '#b04fc4'}

def pr(p): x, y, z = p; return CX+(x-EX)/z*F, CY-(y-EY)/z*F
def mix(a, b, t): return tuple(p+(q-p)*t for p, q in zip(a, b))

class Quad:
    """a planar face with corners a b c d: u runs a->b, v runs a->d"""
    def __init__(s, mat, a, b, c, d, plate='', tri=False):
        s.mat, s.c, s.plate, s.tri = mat, (a, b, c, d), plate, tri
        s.p2 = [pr(q) for q in ((a, b, c) if tri else (a, b, c, d))]
        u = [q-p for p, q in zip(a, b)]; v = [q-p for p, q in zip(a, d)]
        s.n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]); s.k = sum(n*p for n, p in zip(s.n, a))
    def at(s, u, v): a, b, c, d = s.c; return pr(mix(mix(a, b, u), mix(d, c, u), v))
    def hit(s, x, y):
        """depth where the ray through pixel x, y meets the face, or None"""
        P = s.p2; n = len(P); inside = False
        for i in range(n):
            (x0, y0), (x1, y1) = P[i], P[i-1]
            if (y0 > y) != (y1 > y) and x < (x1-x0)*(y-y0)/(y1-y0)+x0: inside = not inside
        if not inside: return None
        r = ((x-CX)/F, -(y-CY)/F, 1); q = sum(a*b for a, b in zip(s.n, r))
        return (s.k-s.n[0]*EX-s.n[1]*EY)/q if q else None

def wall(p, q, h0, h1, mat='limestone', plate='y'):
    (x0, z0), (x1, z1) = p, q
    return Quad(mat, (x0, h0, z0), (x1, h0, z1), (x1, h1, z1), (x0, h1, z0), plate)

def scene():
    """faces, back to front, with how many window bays each wall has"""
    B, L, R = 170, -62, 66; S = []
    def wing(p, q, bays):
        (x0, z0), (x1, z1) = p, q; dx = -7 if x0 == x1 and x0 < 0 else 7 if x0 == x1 else 0; dz = 7 if z0 == z1 else 0
        S.append((Quad('slate', (x0, 34, z0), (x1, 34, z1), (x1+dx, 48, z1+dz), (x0+dx, 48, z0+dz), 'B'), 'roof', bays))
        S.append((wall(p, q, 0, 34), 'wall', bays))
    wing((L, B), (R, B), 14)
    x0, x1, z = -57, -31, 158
    S.append((Quad('slate', (x0, 52, z), (x1, 52, z), (x1-6, 76, z+6), (x0+6, 76, z+6), 'B'), 'dome', 3)); S.append((wall((x0, z), (x1, z), 0, 52), 'pavilion', 3))
    wing((L, 70), (L, B), 9); wing((R, B), (R, 70), 9)
    g = lambda pts, mat, plate: Quad(mat, *pts, plate)
    ground = Quad('cobblestone', (-400, 0, 12.2), (400, 0, 12.2), (400, 0, 400), (-400, 0, 400), '')
    def pyr(cx, cz, r, h):
        a, b, c, d = (cx-r, 0, cz-r*.55), (cx+r*.35, 0, cz-r), (cx+r, 0, cz+r*.45), (cx, h, cz)
        return [(Quad('glass', a, b, d, d, 'b'), 'glass', 0), (Quad('glass', b, c, d, d, 'B'), 'glass', 0)]
    pool = Quad('water', (-46, 0, 37), (1, 0, 28), (-3, 0, 21.5), (-40, 0, 25), 'b')
    pool2 = Quad('water', (15, 0, 29), (44, 0, 41), (40, 0, 27), (17, 0, 21.5), 'b')
    return [(ground, 'ground', 0)]+S+pyr(44, 92, 11, 15)+pyr(0, 66, 26, 33)+[(pool, 'pool', 0), (pool2, 'pool', 0)]

def poly(D, P, amp=1.2): return D.d(P, True, amp, 40)
def seg(D, q, a, b, amp=.9): return D.d([q.at(*a), q.at(*b)], amp=amp, step=60)

def arch(q, u, v, du, dv):
    P = [q.at(u, v), q.at(u, v+dv*.62)]+[q.at(u+du/2-du/2*math.cos(math.pi*t/8), v+dv*(.62+.38*math.sin(math.pi*t/8))) for t in range(1, 8)]+[q.at(u+du, v+dv*.62), q.at(u+du, v)]
    return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in P)+'Z'

def windows(kind, n):
    """(u, v, du, dv, lit) boxes on a face"""
    if kind == 'wall': return [((i+.24)/n, v, .52/n, dv, (i*7+k*3) % 5 == 1) for i in range(n) for k, (v, dv) in enumerate(((.05, .36), (.55, .32)))]
    if kind == 'pavilion': return [((i+.22)/n, v, .56/n, dv, (i+k) % 3 == 1) for i in range(n) for k, (v, dv) in enumerate(((.03, .24), (.36, .22), (.69, .2)))]
    if kind == 'roof': return [((i+.3)/n, .1, .4/n, .5, True) for i in range(0, n, 2)]
    if kind == 'dome': return [(.38, .1, .24, .42, True)]
    return []

def glazing(D, q, n=9):
    L = [seg(D, q, (i/n, 0), (i/n, 1)) for i in range(1, 1)]
    a, b, d = q.c[0], q.c[1], q.c[2]
    for i in range(1, n):
        t = i/n
        L += [D.d([pr(mix(a, b, t)), pr(mix(a, d, t))], amp=.8, step=90), D.d([pr(mix(a, b, t)), pr(mix(b, d, 1-t))], amp=.8, step=90)]
    return ''.join(L)

def pane(q, i, j, n=9):
    """diamond pane i, j of a triangular glass face"""
    a, b, d = q.c[0], q.c[1], q.c[2]
    P = lambda s, t: pr(tuple(o+(m-o)*s+(k-o)*t for o, m, k in zip(a, b, d)))
    return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in (P(i/n, j/n), P((i+1)/n, j/n), P(i/n, (j+1)/n), P((i-1)/n, (j+1)/n)))+'Z'

def colour(D, S):
    D.out.append(f'<path class="c ty" d="M-40 -40H700V560H-40Z"/>')
    x, y = 150, 150
    for i in range(20):
        a = i*math.pi/10; r = 128 if i % 2 else 112
        D.surf([(x+math.cos(a-.09)*84, y+math.sin(a-.09)*84), (x+math.cos(a)*r, y+math.sin(a)*r), (x+math.cos(a+.09)*84, y+math.sin(a+.09)*84)], plate='Y', w=3.4)
    D.surf(None, d=D.ell(x, y, 70), bb=(0, 0, 1, 1), plate='O', w=5)
    for q, kind, n in S:
        if kind == 'ground':
            D.surf(None, d=poly(D, [(-60, 598), (1260, 598), (1260, 960), (-60, 960)]), plate='', bb=(0, 0, 1, 1))
            L = []
            for X in range(-150, 151, 6): L.append(D.d([pr((X, 0, 14)), pr((X, 0, 168))], amp=.8, step=120))
            z = 15
            while z < 168: L.append(D.d([(-50, pr((0, 0, z))[1]), (800, pr((0, 0, z))[1])], amp=1.2, step=90)); z *= 1.105
            D.line(''.join(L), 2.2); continue
        D.surf(None, d=poly(D, q.p2 if q.mat == 'glass' and q.c[2] == q.c[3] else q.p2), bb=(0, 0, 1, 1), plate=q.plate, w=5)
        if q.mat == 'limestone':
            m = 13 if kind == 'wall' else 20; L = []
            for r in range(1, m):
                L.append(seg(D, q, (0, r/m), (1, r/m))); c = n*2
                L += [seg(D, q, ((k+(r % 2)*.5)/c, r/m), ((k+(r % 2)*.5)/c, (r+1)/m), .3) for k in range(c) if D.r.random() < .55]
            D.line(''.join(L), 1.6)
            for v in ((.47, .52) if kind == 'wall' else (.3, .34, .62, .66)): D.line(seg(D, q, (0, v), (1, v)), 3.6)
        if q.mat == 'slate':
            m = 9 if kind == 'roof' else 14; c = n*(5 if kind == 'roof' else 9)
            D.line(''.join([seg(D, q, (0, r/m), (1, r/m)) for r in range(1, m)]+[seg(D, q, ((k+.5*(r % 2))/c, r/m), ((k+.5*(r % 2))/c, (r+1)/m), .2) for r in range(m) for k in range(1, c)]), 1.7)
        for u, v, du, dv, lit in windows(kind, n):
            (D.wht(arch(q, u, v, du, dv), 3.2) if lit else D.blk(arch(q, u, v, du, dv)))
        if q.mat == 'glass':
            big = q.p2[1][0]-q.p2[0][0] > 90 or q.p2[1][0] > 560; N = 11 if big else 5
            for i, j in ([(2, 1), (5, 2), (7, 0), (3, 4), (1, 6), (4, 3)] if q.plate == 'b' else [(3, 2), (6, 1), (2, 5)]) if big else [(2, 1)]: D.blk(pane(q, i, j, N))
            for i, j in ([(4, 1), (2, 3), (6, 0)] if q.plate == 'b' else [(5, 1)]) if big else []: D.wht(pane(q, i, j, N))
            D.line(glazing(D, q, N), 2.8 if big else 2.2)
        if q.mat == 'water':
            for r in range(1, 7):
                v = r/7; P = [q.at(.05+.9*t/24, v) for t in range(25)]
                D.line(D.smooth([(x, y+(3.4 if i % 2 else -3.4)) for i, (x, y) in enumerate(P)]), 2.8)
    # the virtual camera that takes every frame
    x, y = 96, 700
    D.line(f'M{x+50} {y}L{x+8} {y+150}M{x+54} {y}L{x+56} {y+162}M{x+58} {y}L{x+104} {y+150}', 7)
    D.rect(x, y-72, 116, 76, plate='O', w=6); D.surf([(x+116, y-52), (x+154, y-70), (x+154, y+4), (x+116, y-14)], plate='B', w=6)
    D.wht(D.ell(x+50, y-34, 25), 5); D.blk(D.ell(x+57, y-34, 12)); D.rect(x+10, y-94, 38, 20, w=5)

def label(D, S):
    D.out.append(f'<path d="M300 -40H1000V960H300Z" fill="{INK["sky"]}"/>')
    for q, kind, n in S:
        d = 'M300 598H1000V960H300Z' if kind == 'ground' else 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in q.p2)+'Z'
        D.out.append(f'<path d="{d}" fill="{INK[q.mat]}"/>')
        D.out.append(''.join(f'<path d="{arch(q, *w[:4])}" fill="{INK["glass"]}"/>' for w in windows(kind, n)))
        if q.mat == 'glass': D.out.append(f'<path d="{glazing(D, q, 11 if q.c[2][1] > 20 else 5)}" fill="none" stroke="{INK["steel"]}" stroke-width="5"/>')

def cast(S, x, y):
    for q, kind, n in reversed(S):
        z = q.hit(x, y)
        if z: return z, q, kind
    return None

def cutx(i, y): a, b = CUTS[i]; return a+(b-a)*y/H

def depth(D, S, i):
    """black halftone: the closer the surface, the bigger the dot"""
    B = {}; c = 10; a = math.radians(45)
    for m in range(-150, 150):
        for k in range(-150, 150):
            x = W/2+(m*math.cos(a)-k*math.sin(a))*c; y = H/2+(m*math.sin(a)+k*math.cos(a))*c
            if not (-8 < y < H+8 and cutx(i, y)-10 < x < cutx(i+1, y)+10): continue
            h = cast(S, x, y); t = 0 if not h else max(0, min(1, (math.log(230)-math.log(h[0]))/(math.log(230)-math.log(17))))
            w = round(1.6+11*t**.8, 1); B.setdefault(w, []).append(f'M{x:.0f} {y:.0f}h.1')
    D.out.append('<path d="M500 -40H1100V960H500Z" fill="#fff"/>'+''.join(f'<path class="l" stroke-width="{w}" d="{"".join(p)}"/>' for w, p in sorted(B.items())))

def points(D, S, i):
    """scan rings on the ground, scan lines on the walls, coloured by material"""
    last = (0, 0); C = {'limestone': '#ffd400', 'slate': '#5c8bff', 'glass': '#fff', 'cobblestone': '#ff5a3c', 'water': '#5c8bff'}; B = {}
    y = 4.0
    while y < H+6:
        step = 9.5; x = cutx(i, y)-8+(int(y/9.5) % 2)*4.7
        while x < cutx(i+1, y)+8:
            h = cast(S, x, y)
            if h:
                z, q, kind = h; keep = 1; X, Y = x, y
                if q.mat == 'glass': keep = D.r.random() < .42
                if q.mat == 'water': keep = D.r.random() < .16
                if kind == 'ground': keep = 0
                if keep and D.r.random() < .96:
                    w = 6.6 if z < 45 else 5.6 if z < 110 else 4.8
                    B.setdefault((C[q.mat], w), []).append(f'M{X+D.j(1):.0f} {Y+D.j(1):.0f}h.1')
            x += step
        y += 9.5
    R = 13.0
    while R < 165:                                # rings of a spinning sensor, hidden points removed
        n = int(2300/R**.25)
        for k in range(n):
            a = math.pi*k/n; X, Z = math.cos(a)*R, math.sin(a)*R
            if Z < 11: continue
            x, y = pr((EX+X, 0, Z))
            if not (cutx(i, y)-8 < x < cutx(i+1, y)+8 and y < H+6): continue
            h = cast(S, x, y)
            if h and h[2] == 'ground':
                q = B.setdefault((C['cobblestone'], 6.6 if Z < 45 else 5), []); s = f'M{x:.0f} {y:.0f}h.1'
                if not q or math.dist(last, (x, y)) > 8.5: q.append(s); last = (x, y)
        R *= 1.085
    D.out.append('<path d="M800 -40H1300V960H800Z" fill="#111"/>'+''.join(f'<path fill="none" stroke-linecap="round" stroke="{c}" stroke-width="{w}" d="{"".join(p)}"/>' for (c, w), p in B.items()))

def flyer():
    D = Doodle(17, 1.6); S = scene()
    D.out.append(f'<path class="k" d="M0 0H{W}V{H}H0Z"/>')
    for i, f in enumerate((colour, label, depth, points)):
        (a, b), (c, d) = CUTS[i], CUTS[i+1]
        D.defs.append(f'<clipPath id="qz{i}"><path d="M{a} 0H{c}L{d} {H}H{b}Z"/></clipPath>'); D.out.append(f'<g clip-path="url(#qz{i})">')
        f(D, S) if i < 2 else f(D, S, i); D.out.append('</g>')
    for a, b in CUTS[1:4]: D.out.append(f'<path d="M{a} -10L{b} {H+10}" stroke="#111" stroke-width="13" fill="none"/>')
    D.out.append(f'<path d="M6 6H{W-6}V{H-6}H6Z" stroke="#111" stroke-width="12" fill="none"/>')
    return D, W, H

def save(path):
    import city
    D, w, h = flyer(); s = city.svg(D, w, h).replace('<defs>', f'<style>{city.CSS}</style><defs>', 1)
    open(path, 'w', encoding='utf8', newline='\n').write(s)

if __name__ == '__main__':
    import sys; save(sys.argv[1])
