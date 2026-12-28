"""SynthCity flyer: one street in Genoa on four different days.
The houses, the Lanterna, the stadium and the metro never change. Only the day does:
a normal one, then the three scenarios simulated in the paper."""
import math
from doodle import Doodle
import city, letters

W, H, PW, PH = 1200, 900, 600, 450
ROAD, UNDER = 262, 346            # top of the road, top of the ground cut

def text(D, t, x, y, size, fill='#fff'):
    for ch in t:
        if ch == ' ': x += size*.3; continue
        d, _, adv = letters.glyph(ch, x, y, size); D.out.append(f'<path d="{d}" fill="{fill}"/>'); x += adv*.97
    return x

def lanterna(D, x, lit):
    y = ROAD
    D.rect(x-12, y-26, 74, 26, mat='limestone', plate='y', w=4)
    D.rect(x, y-104, 50, 78, plate='', w=4.5); D.rect(x-7, y-112, 64, 10, plate='O', w=4)
    D.rect(x+7, y-172, 36, 60, plate='', w=4.5); D.rect(x, y-180, 50, 10, plate='O', w=4)
    D.rect(x+13, y-202, 24, 22, plate='Y', w=4); D.surf([(x+10, y-202), (x+25, y-218), (x+40, y-202)], plate='O', w=4)
    if lit: D.out.append(f'<path d="M{x+13} {y-192}L{x-190} {y-232}V{y-146}Z" fill="#ffd400"/>')

def houses(D, x, lit):
    for w, h, p in [(56, 150, 'O'), (50, 176, 'Y'), (58, 136, 'o'), (48, 162, 'y')]:
        D.rect(x, ROAD-h, w, h, plate=p, w=4.5)
        D.surf([(x-4, ROAD-h), (x+6, ROAD-h-15), (x+w-6, ROAD-h-15), (x+w+4, ROAD-h)], plate='B', w=4)
        for r in range(int((h-34)/34)):
            for c in range(2):
                X, Y = x+9+c*(w-32), ROAD-h+12+r*34
                if lit: D.surf([(X, Y), (X+14, Y), (X+14, Y+20), (X, Y+20)], plate='Y', w=3)
                else: D.blk(D.d([(X, Y), (X+14, Y), (X+14, Y+20), (X, Y+20)], True, .6))
        D.blk(D.d([(x+w/2-7, ROAD-24), (x+w/2+7, ROAD-24), (x+w/2+7, ROAD), (x+w/2-7, ROAD)], True, .6)); x += w

def stadium(D, x, on):
    """the four towers and the box of the Luigi Ferraris"""
    y = ROAD; w = 206
    if on:
        for X in (x+13, x+w-13):                    # floodlights
            for k in range(7): a = math.pi*(1+k/6); D.out.append(f'<path d="M{X+math.cos(a)*22:.0f} {y-136+math.sin(a)*22:.0f}L{X+math.cos(a)*36:.0f} {y-136+math.sin(a)*36:.0f}" stroke="#ffd400" stroke-width="6" stroke-linecap="round"/>')
            D.surf(None, d=D.ell(X, y-136, 13), bb=(0, 0, 1, 1), plate='Y', w=4)
    D.rect(x+10, y-84, w-20, 84, mat='brick', plate='O', w=4.5)
    for i in range(5): D.win(x+34+i*29, y-52, 20, 52, 'arch', on)
    D.rect(x+6, y-100, w-12, 17, plate='B', w=4.5)
    for X in (x, x+w-26): D.rect(X, y-126, 26, 126, plate='O', w=4.5); D.wins(X+3, y-120, 20, 104, 1, 4, fill=.55, lit=on*1.0)
    if on:
        for i in range(8): D.out.append(f'<path class="l" stroke-width="4" d="M{x+44+i*17} {y-104}v-{12+(i*5)%9}"/>'); D.surf(None, d=D.ell(x+44+i*17, y-120-(i*5) % 9, 6), bb=(0, 0, 1, 1), plate='YOB'[i % 3], w=3)

def car(D, x, y, p, left=False):
    k = -1 if left else 1; X = lambda v: x+(92-v if left else v)
    q = lambda P: D.d([(X(a), y+b) for a, b in P], True, .7, 40)
    D.surf(None, d=q([(0, -8), (1, -27), (20, -31), (33, -48), (62, -48), (75, -30), (91, -26), (92, -8)]), bb=(0, 0, 1, 1), plate=p, w=4.5)
    D.wht(q([(27, -31), (37, -43), (46, -43), (46, -31)]), 3); D.wht(q([(51, -31), (51, -43), (60, -43), (68, -31)]), 3)
    for v in (20, 72): D.blk(D.ell(X(v), y-6, 10.5)); D.wht(D.ell(X(v), y-6, 4))

def person(D, x, y, p):
    D.surf(None, d=f'M{x-9} {y}L{x-8} {y-25}Q{x} {y-36} {x+8} {y-25}L{x+9} {y}Z', bb=(0, 0, 1, 1), plate=p, w=3.8); D.surf(None, d=D.ell(x, y-41, 8.5), bb=(0, 0, 1, 1), plate='', w=3.8)

def metro(D, strike):
    D.surf([(-20, UNDER), (PW+20, UNDER), (PW+20, PH+20), (-20, PH+20)], mat='gravel', plate='y', k=1.3, w=5)
    D.blk(D.d([(-20, UNDER+20), (PW+20, UNDER+20), (PW+20, UNDER+94), (-20, UNDER+94)], True, 1))
    x = 236
    for i in range(0 if strike else 3):
        X = x+i*112; D.rect(X, UNDER+30, 106, 52, plate='B', w=4)
        for j in range(3):
            d = D.d([(X+9+j*31, UNDER+38), (X+33+j*31, UNDER+38), (X+33+j*31, UNDER+58), (X+9+j*31, UNDER+58)], True, .6)
            D.surf(None, d=d, bb=(0, 0, 1, 1), plate='Y', w=3)
        for q in (24, 82): D.wht(D.ell(X+q, UNDER+84, 7), 3)
    if strike:                                      # shutters down over the tunnel
        for i in range(-1, 13): D.out.append(f'<path d="M{i*52} {UNDER+20}l26 0l-34 74l-26 0z" fill="#ff5a3c" stroke="#111" stroke-width="3.5"/>')
        D.rect(150, UNDER+25, 300, 64, plate='', w=5); text(D, 'NO METRO', 172, UNDER+70, 35, '#111')
    else:
        for i in range(3): D.out.append(f'<path d="M{70+i*22} {UNDER+42+i*14}h{116-i*22}" stroke="#fff" stroke-width="5" stroke-linecap="round"/>')

def road(D):
    D.surf([(-20, ROAD), (PW+20, ROAD), (PW+20, UNDER), (-20, UNDER)], plate='', w=5)
    D.out.append(f'<path d="M-20 {ROAD+2}H{PW+20}V{UNDER-2}H-20Z" fill="#c9d3e6"/>')
    for x in range(8, PW, 74): D.out.append(f'<path d="M{x} {ROAD+42}h38" stroke="#fff" stroke-width="7"/>')

def bus(D, x, y, p, w=150, full=False):
    city.bus(D, x, y, p, w)
    if full:
        for i in range(int((w-26)/30)): D.blk(D.ell(x+22+i*30, y-47, 7)); D.blk(D.d([(x+12+i*30, y-38), (x+15+i*30, y-44), (x+29+i*30, y-44), (x+32+i*30, y-38)], True, .3))

def day(D, i):
    match = i == 2                                  # an afternoon match, 15:00 to 18:00 in the paper
    D.out.append(f'<path d="M0 0H{PW}V{ROAD}H0Z" fill="#fff"/><path class="c t{"byoy"[i]}" d="M0 0H{PW}V{ROAD}H0Z"/>')
    lanterna(D, 522, False); houses(D, 24, False); stadium(D, 262, match); road(D); metro(D, i == 1)
    lo, hi = ROAD+80, ROAD+37
    if i == 0:
        car(D, 416, hi, 'Y', True); bus(D, 70, lo-2, 'O'); car(D, 330, lo, 'B')
    if i == 1:                                      # everyone waits for the bus
        for k in range(13): person(D, 210+k*27+D.j(3), lo-2-(k % 2)*7, ('O', 'Y', 'B', '')[k % 4])
        bus(D, 12, lo-2, 'O', 162, True); D.line(f'M{572} {lo}V{lo-46}', 5); D.rect(554, lo-70, 36, 25, plate='Y', w=4)
    if i == 2:                                      # demand towards the stadium raised by 300%
        for k in range(6): car(D, -40+k*102, hi, 'YOBYOB'[k], False)
        for k in range(6): car(D, 0+k*102, lo, 'BYOOBY'[k], False)
    if i == 3:                                      # closed: queue on one side, nobody on the other
        car(D, 6, lo, 'B'); car(D, 108, lo, 'Y'); car(D, 40, hi, 'O')
        for y in (4, 46):
            D.rect(296, ROAD+2+y, 250, 26, plate='', w=4.5)
            for k in range(6): D.out.append(f'<path d="M{304+k*40} {ROAD+5+y}h20l-10 20h-20z" fill="#ff5a3c"/>')
        c = (421, ROAD+22)
        for a in (-1, 1): D.surf([(c[0]-66*a-15, c[1]-62), (c[0]-66*a+15, c[1]-68), (c[0]+66*a+15, c[1]+62), (c[0]+66*a-15, c[1]+68)], plate='O', w=6)

NAMES = ('NORMAL DAY', 'STRIKE', 'MATCH DAY', 'ROAD CLOSED')

def flyer():
    D = Doodle(41, 1.3)
    D.defs.append(f'<clipPath id="qp"><path d="M0 0H{PW}V{PH}H0Z"/></clipPath>')
    for i in range(4):
        D.out.append(f'<g transform="translate({i % 2*PW} {i//2*PH})"><g clip-path="url(#qp)">'); day(D, i)
        w = text(Doodle(), NAMES[i], 0, 0, 40); D.out.append(f'<path d="M0 0H{w+44:.0f}V60H0Z" fill="#111"/>'); text(D, NAMES[i], 24, 45, 40)
        D.out.append('</g></g>')
    D.out.append(f'<path d="M{PW} 0V{H}M0 {PH}H{W}M6 6H{W-6}V{H-6}H6Z" stroke="#111" stroke-width="12" fill="none"/>')
    return D, W, H

def save(path):
    D, w, h = flyer(); s = city.svg(D, w, h).replace('<defs>', f'<style>{city.CSS}</style><defs>', 1)
    open(path, 'w', encoding='utf8', newline='\n').write(s)

def save_days(folder):
    """the four panels as single files, for the SynthCity project page"""
    for i, n in enumerate(('normal', 'strike', 'match', 'closed')):
        D = Doodle(41+i, 1.3); day(D, i)
        open(f'{folder}/day-{n}.svg', 'w', encoding='utf8', newline='\n').write(city.svg(D, PW, PH).replace('<defs>', f'<style>{city.CSS}</style><defs>', 1))

if __name__ == '__main__':
    import sys; save(sys.argv[1])
