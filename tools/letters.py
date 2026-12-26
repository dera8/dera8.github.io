"""Mattone Black letters cut from city materials."""
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import os
F = TTFont(os.path.join(os.path.dirname(__file__), '../assets/fonts/Mattone-Black.woff2'))
GS, CM, UPM = F.getGlyphSet(), F.getBestCmap(), F['head'].unitsPerEm
def glyph(ch, x, y, size):
    k = size/UPM; g = GS[CM[ord(ch)]]; p = SVGPathPen(GS, ntos=lambda v: f'{v:.1f}'); g.draw(TransformPen(p, (k, 0, 0, -k, x, y)))
    b = BoundsPen(GS); g.draw(b); x0, y0, x1, y1 = b.bounds
    return p.getCommands(), (x+x0*k, y-y1*k, x+x1*k, y-y0*k), g.width*k
def word(D, text, x, y, size, mats, plates, tight=.965, w=6, jitter=0, k=1.5):
    for i, ch in enumerate(text):
        if ch == ' ': x += size*.3; continue
        d, bb, adv = glyph(ch, x, y+D.j(jitter), size); m = mats[i % len(mats)]
        D.open(m, 'Letter '+ch); D.surf(None, d=d, bb=bb, mat=m, plate=plates[i % len(plates)], w=w, k=k); D.close(); x += adv*tight
    return x
