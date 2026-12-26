"""Eight UR-MAT scenes packed into one doodle panorama."""
import math
from doodle import Doodle

G = 800  # street level

def bryggen(D, x):
    hs = [(86, 250, 'o'), (78, 285, 'Y'), (92, 235, 'O'), (80, 300, 'b'), (88, 255, 'Oy')]
    for w, h, p in hs:
        D.open('wood', 'Bryggen, Bergen'); t = G-h; a = 62
        D.surf([(x, G), (x, t), (x+w/2, t-a), (x+w, t), (x+w, G)], mat='wood', plate=p)
        D.win(x+w/2-9, t-22, 18, 24, lit=True)
        for r in range(3 if h > 260 else 2):
            for c in range(3): D.win(x+11+c*(w-22)/3+2, t+28+r*58, (w-22)/3-6, 34, lit=(c+r) % 3 != 0)
        D.win(x+w/2-12, G-46, 24, 46, 'arch'); D.close(); x += w-2
    return x

def canary(D, x):
    D.open('steel', 'Canary Wharf, London')
    D.rect(x-6, G-420, 78, 420, mat='steel', plate='b'); D.close()
    D.open('glass', 'Canary Wharf, London'); w = 128; X = x+58
    D.rect(X, G-560, w, 560, plate='By'); D.wins(X+8, G-545, w-16, 505, 6, 17, fill=.62, lit=.3)
    D.surf([(X-4, G-560), (X+w/2, G-650), (X+w+4, G-560)], mat='steel', plate='Y'); D.blk(D.ell(X+w/2, G-662, 6)); D.close()
    D.open('glass', 'Canary Wharf, London'); D.rect(X+w-14, G-330, 84, 330, mat='glass', plate='b', k=1.1); D.close()
    return X+w+68

def louvre(D, x):
    W = 470
    D.open('slate', 'Louvre, Paris')
    for a, w, h in [(0, 120, 96), (120, 230, 62), (350, 120, 96)]:
        D.surf([(x+a, G-210), (x+a+14, G-210-h), (x+a+w-14, G-210-h), (x+a+w, G-210)], mat='slate', plate='B')
    for a in (40, 170, 230, 290, 392): D.win(x+a, G-250, 26, 34, 'arch', True)
    D.close(); D.open('limestone', 'Louvre, Paris')
    D.rect(x, G-212, W, 212, mat='limestone', plate='y')
    for i in range(9): D.win(x+16+i*50, G-190, 30, 64, 'arch', i % 3 == 1)
    D.rect(x-6, G-112, W+12, 14, plate='', w=3); D.close()
    D.open('glass', 'Louvre, Paris'); c, b, h = x+W/2, 190, 215
    D.surf([(c-b, G+14), (c, G-h), (c+b, G+14)], plate='b')
    for i in range(1, 8):
        t = i/8; y = G+14
        D.line(D.d([(c-b+2*b*t, y), (c-b*(1-t), G-h+(h+14)*(1-t))], amp=1), 2.6)
        D.line(D.d([(c-b+2*b*t, y), (c+b*t, G-h+(h+14)*t)], amp=1), 2.6)
    for i, j in [(1, 1), (3, 2), (5, 1), (2, 4), (0, 3)]:
        u = 2*b/8; v = (h+14)/8; X = c-b+u*(i+j/2); Y = G+14-j*v
        D.blk(D.d([(X, Y), (X+u/2, Y-v), (X+u, Y), (X+u/2, Y+v)] if j else [(X, Y), (X+u/2, Y-v), (X+u, Y)], True))
    D.close(); return x+W

def citylife(D, x):
    D.open('glass', 'CityLife, Milan')   # twisted tower
    n = 15; H = 590; f = lambda t: (x+46+30*math.sin(t*2.6), 62+8*math.cos(t*3))
    L = [(f(i/n)[0]-f(i/n)[1]*.62, G-H*i/n) for i in range(n+1)]; R = [(f(i/n)[0]+f(i/n)[1]*.75, G-H*i/n-(18 if i == n else 0)) for i in range(n+1)]
    D.surf(L+R[::-1], plate='O')
    for i in range(1, n):
        (a, b), (c, d) = L[i], R[i]; D.line(D.d([(a, b), (c, d)]), 3)
        if i % 2: D.blk(D.d([(a+6, b+6), (a+(c-a)*.45, b+6), (L[i-1][0]+(R[i-1][0]-L[i-1][0])*.45, L[i-1][1]-6), (L[i-1][0]+6, L[i-1][1]-6)], True))
    D.close(); x += 118
    D.open('steel', 'CityLife, Milan')   # bulging stack
    for i in range(8):
        y = G-66*(i+1); D.surf(None, mat='steel' if i % 2 else None, plate='y' if i % 2 else 'B', bb=(x-10, y, x+84, y+68),
            d=f'M{x} {y+66}C{x-13} {y+50} {x-13} {y+16} {x+D.j(1.5):.1f} {y}L{x+74} {y+D.j(1.5):.1f}C{x+87} {y+16} {x+87} {y+50} {x+74} {y+66}Z')
        if i % 2 == 0: D.wins(x+4, y+10, 66, 46, 4, 2, 'o', .62, .8)
    D.line(D.d([(x+37, G-528), (x+37, G-590)]), 4); D.close()
    return x+88

def trastevere(D, x):
    D.open('brick', 'Trastevere, Rome')   # campanile
    D.rect(x, G-400, 82, 400, mat='brick', plate='O')
    for i, y in enumerate((G-380, G-300, G-220)):
        for c in range(2): D.win(x+14+c*30, y, 23, 50, 'arch', i == 1)
        D.rect(x-5, y+60, 92, 10, w=3)
    D.wht(D.ell(x+41, G-112, 25), 4); D.line(f'M{x+41} {G-112}l0 -17M{x+41} {G-112}l12 6', 3.4)
    D.surf([(x-6, G-400), (x+41, G-462), (x+88, G-400)], mat='tiles', plate='y'); D.line(f'M{x+41} {G-462}l0 -34m-10 11l20 0', 4); D.close()
    x += 84
    for w, h, m, p in [(104, 208, 'plaster', 'y'), (92, 262, 'plaster', 'o'), (112, 190, 'brick', 'Y')]:
        D.open(m, 'Trastevere, Rome'); D.rect(x, G-h, w, h, mat=m, plate=p)
        for r in range(int(h/88)):
            for c in range(2):
                X = x+16+c*(w-34)/1.7; Y = G-h+26+r*76; D.win(X, Y, 22, 38, lit=(r+c) % 2 == 0)
                D.blk(D.d([(X-10, Y), (X-3, Y), (X-3, Y+38), (X-10, Y+38)], True)); D.blk(D.d([(X+25, Y), (X+32, Y), (X+32, Y+38), (X+25, Y+38)], True))
        D.win(x+w/2-13, G-46, 26, 46, 'arch'); D.close()
        D.open('tiles', 'Trastevere, Rome'); D.surf([(x-7, G-h), (x+10, G-h-40), (x+w-10, G-h-40), (x+w+7, G-h)], mat='tiles', plate='O'); D.close(); x += w-1
    return x

def siemens(D, x):
    D.open('concrete', 'Siemensstadt, Berlin')
    D.rect(x+80, G-190, 250, 190, mat='concrete', plate='b')
    for r in range(3):
        D.blk(D.d([(x+100, G-170+r*56), (x+318, G-170+r*56), (x+318, G-146+r*56), (x+100, G-146+r*56)], True))
        for c in range(7): D.wht(D.d([(x+106+c*30, G-167+r*56), (x+128+c*30, G-167+r*56), (x+128+c*30, G-149+r*56), (x+106+c*30, G-149+r*56)], True, .6), 0)
    D.close(); D.open('brick', 'Siemensstadt, Berlin')
    D.rect(x, G-480, 98, 480, mat='brick', plate='Oy', k=.95)
    D.wht(D.ell(x+49, G-424, 35), 5)
    for i in range(12):
        a = i*math.pi/6; D.line(f'M{x+49+math.cos(a)*28:.1f} {G-424+math.sin(a)*28:.1f}L{x+49+math.cos(a)*23:.1f} {G-424+math.sin(a)*23:.1f}', 3)
    D.line(f'M{x+49} {G-446}L{x+49} {G-424}L{x+64} {G-414}', 4.5)
    for c in range(3): D.blk(D.d([(x+18+c*25, G-366), (x+30+c*25, G-366), (x+30+c*25, G-40), (x+18+c*25, G-40)], True))
    D.close(); return x+330

def eixample(D, x):
    W = 262; D.open('plaster', 'Eixample, Barcelona')
    top = lambda t: (x+W*t, G-318-16*math.sin(t*9.5))
    P = [top(i/22) for i in range(23)]
    D.surf([(x, G)]+P+[(x+W, G)], mat='plaster', plate='Yo')
    for r in range(4):
        for c in range(4):
            X, Y = x+18+c*61, G-292+r*62; D.win(X+4, Y, 30, 38, 'arch', (r*c) % 3 == 1)
            D.wht(f'M{X-4} {Y+30}Q{X+19} {Y+64+D.j(3):.1f} {X+44} {Y+30}Z', 3)
            D.line(''.join(f'M{X+3+i*8} {Y+31}l0 {10+6*math.sin(i*.75):.1f}' for i in range(1, 5)), 1.8)
    D.close(); D.open('tiles', 'Eixample, Barcelona')
    Q = [top(i/22) for i in range(23)]; D.surf(Q+[(a, b-24) for a, b in Q[::-1]], mat='tiles', plate='b', k=.9)
    for t in (.17, .42, .76):
        X, Y = top(t); Y -= 20; D.surf(None, bb=(X-13, Y-62, X+13, Y), mat='tiles', plate='O', k=.7, d=f'M{X-12:.0f} {Y:.0f}Q{X-3:.0f} {Y-26:.0f} {X-13:.0f} {Y-42:.0f}Q{X:.0f} {Y-74:.0f} {X+13:.0f} {Y-42:.0f}Q{X+3:.0f} {Y-26:.0f} {X+12:.0f} {Y:.0f}Z')
    D.close(); return x+W

def vesuvio(D, x):
    D.open('gravel', 'Vesuvius, Naples')
    d = f'M{x-150} {G}Q{x+30} {G-60} {x+118} {G-338}Q{x+140} {G-352} {x+158} {G-322}Q{x+178} {G-306} {x+200} {G-330}Q{x+226} {G-344} {x+244} {G-300}Q{x+330} {G-90} {x+560} {G}Z'
    D.surf(None, d=d, bb=(x-150, G-350, x+560, G), mat='gravel', plate='b', k=1.7); D.close()

def maradona(D, x):
    W = 440; c = x+W/2; y = G-150; D.open('concrete', 'Maradona Stadium, Naples')
    D.surf(None, d=f'M{x} {y}L{x+26} {G}L{x+W-26} {G}L{x+W} {y}Z', bb=(x, y, x+W, G), mat='concrete', plate='o')
    for i in range(13):
        X = x+16+i*(W-32)/12; X2 = c+(X-c)*.88; D.surf([(X-7, y+20), (X+7, y+20), (X2+5, G), (X2-5, G)], plate='B' if i % 2 else 'Y', w=3)
    D.surf(None, d=D.ell(c, y, W/2, 74, 1), bb=(x, y-74, x+W, y+74), mat='steel', plate='Y', k=1.1)
    D.surf(None, d=D.ell(c, y+4, W/2-40, 52, 1), bb=(x+40, y-50, x+W-40, y+56), mat='plastic', plate='B')
    D.surf(None, d=D.ell(c, y+10, W/2-92, 30, .8), bb=(0, 0, 1, 1), plate='yb'); D.line(D.ell(c, y+10, 24, 10)+f'M{c} {y-20}L{c} {y+40}', 3)
    for i in range(18):
        a = 2*math.pi*i/18; D.line(f'M{c+math.cos(a)*(W/2-2):.0f} {y+math.sin(a)*72:.0f}L{c+math.cos(a)*(W/2-38):.0f} {y+4+math.sin(a)*52:.0f}', 3)
    D.close(); return x+W

# ---- street furniture -----------------------------------------------------
def tree(D, x, y, h, p='yb'):
    D.line(D.d([(x, y), (x+D.j(2), y-h*.7)]), 6); r = h*.36
    D.surf(None, d=D.ell(x, y-h*.72, r, r*1.15, 2.2, 11), plate=p, bb=(0, 0, 1, 1)); D.line(''.join(f'M{x:.0f} {y-h*.42-i*r*.42:.0f}l{r*.5*(1 if i%2 else -1):.0f} {-r*.34:.0f}' for i in range(4)), 2.6)

def eye(D, x, y, r=9, look=2):
    D.wht(D.ell(x, y, r, r*1.1), 3.4); D.out.append(f'<path class="s pu" d="{D.ell(x+look*.4, y+1, r*.45, r*.5, .2, 7)}"/>')

def bus(D, x, y, p='O', w=176):
    D.surf(None, d=f'M{x+10} {y-74}L{x+w-20} {y-75}Q{x+w-2} {y-72} {x+w} {y-46}L{x+w} {y-8}L{x} {y-8}L{x} {y-62}Q{x} {y-74} {x+10} {y-74}Z', bb=(0, 0, 1, 1), plate=p)
    for i in range(int((w-26)/30)): D.wht(D.d([(x+10+i*30, y-64), (x+34+i*30, y-64), (x+34+i*30, y-38), (x+10+i*30, y-38)], True, .6), 3)
    eye(D, x+w-14, y-49, 9, 3)
    for X in (x+36, x+w-40): D.blk(D.ell(X, y-6, 16)); D.wht(D.ell(X, y-6, 6))
    D.line(f'M{x+8} {y-26}l{w-40} 0', 2.4)

def tram(D, x, y, p='Y', w=250):
    for k in range(2):
        X = x+k*(w/2+3); D.rect(X, y-88, w/2-4, 76, plate=p); D.wins(X+4, y-82, w/2-12, 38, 4, 1, fill=.78, lit=1)
        D.line(f'M{X+4} {y-34}l{w/2-14} 0', 4); [D.blk(D.ell(X+q, y-8, 10)) for q in (24, w/2-28)]
    D.line(f'M{x+w*.25} {y-88}l22 -24l-24 -20', 3)

def lidar_car(D, x, y, p='O'):
    """test car with a roof LiDAR; the dotted rings are its scan lines on the road"""
    D.out.append('<g class="rings">')
    for i in range(4):
        rx = 150+i*62; D.out.append(f'<path class="l" stroke-width="6" stroke-dasharray="0 {13+i*2}" d="M{x+95-rx} {y-8}a{rx} {24+i*9} 0 1 0 {2*rx} 0a{rx} {24+i*9} 0 1 0 {-2*rx} 0"/>')
    D.out.append('</g>')
    D.surf(None, d=f'M{x} {y-14}L{x+2} {y-44}Q{x+4} {y-52} {x+34} {y-55}L{x+58} {y-84}Q{x+62} {y-88} {x+70} {y-88}L{x+122} {y-87}Q{x+130} {y-86} {x+136} {y-79}L{x+156} {y-54}Q{x+188} {y-50} {x+190} {y-38}L{x+190} {y-13}Z', bb=(0, 0, 1, 1), plate=p)
    D.wht(D.d([(x+48, y-56), (x+66, y-79), (x+92, y-79), (x+92, y-56)], True, .6), 3); D.wht(D.d([(x+100, y-56), (x+100, y-79), (x+122, y-79), (x+142, y-56)], True, .6), 3)
    for X in (x+42, x+150): D.blk(D.ell(X, y-10, 18)); D.wht(D.ell(X, y-10, 7))
    D.rect(x+76, y-98, 40, 9, w=3.4); D.rect(x+82, y-122, 28, 24, plate='B'); D.line(f'M{x+84} {y-110}l24 0', 5)

def cloud(D, x, y, w, p='b'):
    n = 5; P = f'M{x} {y}'
    for i in range(n): P += f'c{-4+D.j(2):.0f} {-w*.2+D.j(5):.0f} {w/n+4:.0f} {-w*.2+D.j(5):.0f} {w/n:.0f} {D.j(3):.0f}'
    D.surf(None, d=P+f'q{w*.12:.0f} {w*.13:.0f} {-w*.08:.0f} {w*.14:.0f}l{-w*.86:.0f} 2q{-w*.16:.0f} {-w*.03:.0f} {-w*.06:.0f} {-w*.15:.0f}Z', bb=(0, 0, 1, 1), plate=p)
    for i in range(3): D.line(f'M{x+w*(.2+.22*i):.0f} {y+w*.04:.0f}q{w*.05:.0f} {-w*.07:.0f} {w*.1:.0f} 0', 3)

def sun(D, x, y, r, p='YO'):
    for i in range(18):
        a = i*math.pi/9; D.surf([(x+math.cos(a-.09)*r*1.18, y+math.sin(a-.09)*r*1.18), (x+math.cos(a)*r*(1.62 if i % 2 else 1.42), y+math.sin(a)*r*(1.62 if i % 2 else 1.42)), (x+math.cos(a+.09)*r*1.18, y+math.sin(a+.09)*r*1.18)], plate='Y', w=3)
    D.surf(None, d=D.ell(x, y, r), bb=(0, 0, 1, 1), plate=p)
    eye(D, x-r*.34, y-r*.1, r*.17, 3); eye(D, x+r*.3, y-r*.1, r*.17, 3); D.line(f'M{x-r*.3:.0f} {y+r*.36:.0f}q{r*.3:.0f} {r*.32:.0f} {r*.62:.0f} -4', 5)

def camera(D, x, y, p='O'):
    """the virtual camera that captures every scene"""
    D.line(f'M{x+40} {y}L{x+12} {y+92}M{x+42} {y}L{x+42} {y+98}M{x+44} {y}L{x+74} {y+92}', 5)
    D.rect(x, y-46, 82, 52, plate=p); D.surf([(x+82, y-34), (x+108, y-46), (x+108, y+4), (x+82, y-8)], plate='B')
    D.wht(D.ell(x+36, y-20, 17), 4); D.blk(D.ell(x+39, y-19, 8)); D.rect(x+8, y-62, 26, 14, w=3.4)

def sea(D, x0, x1, y0, y1):
    D.open('unknown', 'Water'); D.surf([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], plate='B', w=0)
    for i in range(int((y1-y0)/20)):
        y = y0+8+i*20; t = f'M{x0} {y}'; x = x0
        while x < x1: t += 'q9 -12 18 0t18 0'; x += 36
        s = D.n = D.n+1; D.defs.append(f'<clipPath id="q{s}"><path d="M{x0} {y0-9}H{x1}V{y1}H{x0}Z"/></clipPath>'); D.out.append(f'<g clip-path="url(#q{s})"><path class="l" stroke-width="{3.6 if i%2 else 2.4}" d="{t}"/></g>')
    D.close()

def boat(D, x, y):
    D.line(f'M{x+50} {y}L{x+50} {y-88}', 4); D.surf([(x+54, y-84), (x+104, y-18), (x+54, y-16)], plate='Y'); D.surf([(x+45, y-74), (x+45, y-16), (x+8, y-16)], mat='plastic', plate='')
    D.surf(None, d=f'M{x-6} {y-10}L{x+112} {y-12}Q{x+102} {y+20} {x+84} {y+20}L{x+20} {y+21}Q{x} {y+16} {x-6} {y-10}Z', bb=(0, 0, 1, 1), plate='O')

def street(D, W, H):
    D.open('cobblestone', 'Pavement'); D.surf([(-10, G), (W+10, G), (W+10, G+46), (-10, G+46)], mat='cobblestone', plate='y', w=4); D.close()
    D.open('asphalt', 'Road'); D.surf([(-10, G+46), (W+10, G+46), (W+10, H+20), (-10, H+20)], mat='asphalt', plate='b', w=5)
    x = 20
    while x < W: D.wht(D.d([(x, G+92), (x+58, G+91), (x+57, G+101), (x, G+102)], True, 1), 2.4); x += 112
    D.close()

def panorama(seed=8, letters=None):
    D = Doodle(seed); W, H = 2900, 960
    cloud(D, 330, 170, 230, 'b'); cloud(D, 1130, 120, 260, 'y'); cloud(D, 1880, 250, 190, 'b'); sun(D, 2530, 88, 52)
    vesuvio(D, 2230)
    x = bryggen(D, 20); xc = x
    x = canary(D, x+10); x = louvre(D, x+4); x = citylife(D, x+26); x = trastevere(D, x+6); x = siemens(D, x+2); xe = x
    x = eixample(D, x-4); xs = x; maradona(D, x+22)
    street(D, W, H)
    D.open('limestone','Quay'); D.rect(318, G+30, 34, H-G, mat='limestone', plate='y'); D.close(); sea(D, -10, 330, G+20, H+20); boat(D, 120, G+66)
    for X, h in [(420, 90), (720, 80), (1290, 86), (1690, 96), (2010, 84), (2268, 100)]: tree(D, X, G+30, h, 'yb' if X % 20 else 'Yb')
    D.out.append('<g class="tram">'); tram(D, 560, G+82); D.out.append('</g><g class="bus">'); bus(D, 1420, G+130); D.out.append('</g>'); lidar_car(D, 2030, G+118); camera(D, 1080, G+48)
    return D, W, H

CSS = '.l{fill:none;stroke:#111;stroke-linecap:round;stroke-linejoin:round}.s{fill:#111}.w{fill:var(--paper,#fff)}.k{fill:var(--paper,#fff)}.c{mix-blend-mode:multiply}.fo{fill:var(--o,#ff5a3c)}.fb{fill:var(--b,#2f6bff)}.fy{fill:var(--y,#ffd400)}.to{fill:url(#ho)}.tb{fill:url(#hb)}.ty{fill:url(#hy)}'
def screens():
    o = ''
    for n, a in (('o', 45), ('b', 75), ('y', 15)): o += f'<pattern id="h{n}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate({a})"><circle cx="3" cy="3" r="2" class="f{n}"/></pattern>'
    return o
def scan(m, rho):
    """LiDAR returns as dots on scan lines: dot area and colour follow the reflectance"""
    t = min(1, rho/.65); r = 1.3+4.1*t**.5; k = [round(a+(b-a)*t) for a, b in zip((47, 107, 255), (255, 70, 30))]
    return f'<pattern id="scan-{m}" width="13" height="26" patternUnits="userSpaceOnUse"><rect width="13" height="26" fill="#fff"/><g fill="rgb({k[0]},{k[1]},{k[2]})"><circle cx="6.5" cy="6.5" r="{r:.1f}"/><circle cx="0" cy="19.5" r="{r:.1f}"/><circle cx="13" cy="19.5" r="{r:.1f}"/></g></pattern>'
def svg(D, W, H, extra=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" {extra}><defs>{screens()}{"".join(D.defs)}</defs>{"".join(D.out)}</svg>'

if __name__ == '__main__':
    import sys
    D, W, H = panorama(); s = svg(D, W, H)
    s = s.replace('<defs>', f'<style>{CSS}svg{{background:#fff}}</style><defs>', 1)
    open(sys.argv[1], 'w', encoding='utf8').write(s); print(len(s)//1024, 'KB')
