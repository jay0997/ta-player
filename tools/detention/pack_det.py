# packs the baked Detention sign into the website player's assets: det_off.webp (1000x1000, plate px 1:1) + det_fx.webp atlas + det_fx.json
import json
from PIL import Image
S, X0, Y0 = 930, -71, 150          # crop of the 1920x1080 plate: the hanging sign + cord to the bottom edge
m = json.load(open('bake/meta.json'))
off = Image.open('bake/off.png'); sq = Image.new('RGBA', (S, S)); sq.alpha_composite(off.crop((X0, Y0, X0 + S, Y0 + S)))
sq.save('/home/claude/ta-player/img/det_off.webp', quality=90, method=6)
T = sorted(m['tiles'], key=lambda t: -t['h']); AW = 1024; x = y = sh = 0
for t in T:
    if x + t['w'] > AW: x = 0; y += sh + 2; sh = 0
    t['ax'], t['ay'] = x, y; x += t['w'] + 2; sh = max(sh, t['h'])
AH = y + sh; atlas = Image.new('RGBA', (AW, AH))
for t in T: atlas.alpha_composite(Image.open('bake/' + t['file']).convert('RGBA'), (t['ax'], t['ay']))
atlas.save('/home/claude/ta-player/img/det_fx.webp', quality=86, method=6)
out = {'S': S, 'X0': X0, 'Y0': Y0, 'rot': m['rot'], 'slip': m['slip'], 'P1': m['P1'],
       'tiles': [[{'sec': 0, 'cups': 1, 'panel': 2}[t['kind']], t.get('s', -1) if t.get('s') is not None else -1, t.get('bin', -1), t['x'], t['y'], t['w'], t['h'], t['ax'], t['ay']] for t in T]}
json.dump(out, open('det_fx.json', 'w'), separators=(',', ':'))
print(AW, AH, len(T))
