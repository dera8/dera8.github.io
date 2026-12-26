"""Flyer artwork and material tiles."""
import math

from doodle import Doodle
import city, letters

def tracemat():
    D = Doodle(21, 1.6); D_G = city.G
    # surfaces on the ground, evidence nodes above, threads between
    nodes = [(120, 120, 'brick', 'O'), (330, 60, 'concrete', 'b'), (560, 110, 'asphalt', 'b'), (770, 60, 'glass', 'B'), (930, 170, 'plaster', 'o'), (220, 270, 'unknown', ''), (700, 250, 'steel', 'B')]
    ends = [(112, 656), (400, 652), (520, 638), (812, 676), (922, 626), (218, 716), (640, 652)]
    for (x, y, m, p), (X, Y) in zip(nodes, ends): D.line(D.curve(lambda t: (x+45+(X-x-45)*t+math.sin(t*3.1)*18, y+45+(Y-y-45)*t), 12, 1), 4)
    for a, b in [(0, 1), (1, 2), (2, 3), (3, 4), (5, 0), (6, 2), (6, 4), (5, 1)]:
        D.line(D.d([(nodes[a][0]+45, nodes[a][1]+45), (nodes[b][0]+45, nodes[b][1]+45)], amp=2), 4)
    for x, y, m, p in nodes: D.rect(x, y, 90, 84, mat=m, plate=p, w=6)
    city.G = 860; city.maradona(D, 300); city.G = 860
    for x, h, m, p in [(60, 210, 'brick', 'O'), (166, 150, 'plaster', 'b'), (760, 190, 'concrete', 'b'), (870, 240, 'brick', 'O')]:
        D.rect(x, 860-h, 104, h, mat=m, plate=p); D.wins(x+8, 868-h, 88, h-50, 3, 2, lit=.5)
    D.rect(-20, 860, 1100, 70, mat='cobblestone', plate='')
    for X, Y in ends: D.blk(D.ell(X, Y, 9))
    city.G = D_G; return D, 1060, 930

def synthcity():
    D = Doodle(33, 1.6)
    blocks = [(0, 0, 230, 200), (300, 0, 250, 200), (620, 0, 440, 200), (0, 270, 230, 230), (300, 270, 250, 230), (620, 270, 190, 230), (880, 270, 180, 230), (0, 570, 230, 370), (300, 570, 510, 150), (300, 790, 510, 150), (880, 570, 180, 370)]
    mats = ['tiles', 'slate', 'cobblestone', 'brick', 'wood', 'limestone', 'glass', 'steel', 'tiles', 'brick', 'gravel']; pl = ['O', '', 'y', 'y', 'O', 'Y', '', 'Y', '', 'O', 'y']
    D.rect(-20, -20, 1100, 980, mat='asphalt')
    for (x, y, w, h), m, p in zip(blocks, mats, pl): D.rect(x, y, w, h, mat=m, plate=p, k=1.5, w=6)
    for x in range(20, 1060, 74): [D.wht(D.d([(x, y), (x+38, y), (x+38, y+9), (x, y+9)], True, 1), 2) for y in (230, 530)]
    city.tram(D, 420, 566, 'Y', 300); city.bus(D, 60, 268, 'O', 190); city.bus(D, 650, 262, 'Y', 190)
    # the closed road
    for a in (-1, 1):
        c = (845, 390); D.surf([(c[0]-92*a-14, c[1]-92), (c[0]-92*a+20, c[1]-98), (c[0]+92*a+14, c[1]+92), (c[0]+92*a-20, c[1]+98)], plate='O', w=6)
    D.rect(752, 500, 188, 34, plate='', w=6)
    for i in range(5): D.blk(D.d([(760+i*38, 502), (778+i*38, 502), (766+i*38, 532), (754+i*38, 532)], True))
    for X, Y in [(270, 700), (270, 130), (590, 400)]: city.bus(D, X-60, Y, 'b' if Y == 380 else 'O', 130)
    return D, 1060, 940

def tile(m, plate, seed):
    D = Doodle(seed, 1.4); D.rect(6, 6, 228, 168, mat=m, plate=plate, k=1.5, w=6)
    return D, 240, 180
def word(t, mats, plates, size=300):
    D = Doodle(12, 1); x = letters.word(D, t, 8, size*.76, size, mats, plates, w=6, k=1.35)
    return D, int(x+14), int(size*.8)
