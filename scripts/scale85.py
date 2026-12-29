#!/usr/bin/env python3
"""Scale an already-ported SFUI font to 85% (glyphs + advances), keep all
identity/variable tables, re-pad to the original file size."""
import os, sys
from fontTools.ttLib import TTFont

SCALE = 0.85
src = sys.argv[1]
dst = sys.argv[2]
target = os.path.getsize(src)

font = TTFont(src)
glyf = font['glyf']
for name in font.getGlyphOrder():
    g = glyf[name]
    if g.isComposite():
        for comp in g.components:
            comp.x = round(comp.x * SCALE)
            comp.y = round(comp.y * SCALE)
            if hasattr(comp, 'transform') and comp.transform:
                (a, b), (c, d) = comp.transform
                comp.transform = ((a * SCALE, b * SCALE), (c * SCALE, d * SCALE))
    elif g.numberOfContours > 0:
        coords, endPts, flags = g.getCoordinates(glyf)
        for i, (x, y) in enumerate(coords):
            coords[i] = (round(x * SCALE), round(y * SCALE))
        g.coordinates = coords
    g.recalcBounds(glyf)

for tag in ('hmtx', 'vmtx'):
    if tag in font:
        m = font[tag]
        for name in font.getGlyphOrder():
            adv, sb = m[name]
            m[name] = (round(adv * SCALE), round(sb * SCALE))

font['hhea'].advanceWidthMax = max(v[0] for v in font['hmtx'].metrics.values())
if 'vhea' in font:
    font['vhea'].advanceHeightMax = max(v[0] for v in font['vmtx'].metrics.values())
os2 = font['OS/2']
if getattr(os2, 'sCapHeight', None):
    os2.sCapHeight = round(os2.sCapHeight * SCALE)
if getattr(os2, 'sxHeight', None):
    os2.sxHeight = round(os2.sxHeight * SCALE)

font.recalcBBoxes = True
tmp = dst + '.tmp'
font.save(tmp)
size = os.path.getsize(tmp)
print('unpadded', size, 'target', target)
assert size <= target
with open(tmp, 'rb') as fh, open(dst, 'wb') as fo:
    fo.write(fh.read())
    fo.write(b'\x00' * (target - size))
os.remove(tmp)

f2 = TTFont(dst)
cm = f2.getBestCmap()
print('final', os.path.getsize(dst), 'upm', f2['head'].unitsPerEm,
      'glyphs', f2['maxp'].numGlyphs, 'cmap', len(cm),
      'name6', f2['name'].getDebugName(6))
for ch in '思源黑体Aa09':
    g = cm.get(ord(ch))
    print(ch, g, f2['hmtx'][g] if g else None)
