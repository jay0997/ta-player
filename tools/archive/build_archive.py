import json, re, sys
sys.path.insert(0, '.')
from leo_picks import SPK, PH
d = json.load(open('/tmp/leo_words.json')); W = d['w']; LI = d['li'] + [len(d['w'])]
nl = len(d['li']); lspk = [None] * nl
for a, b, s in SPK:
    for k in range(a, b + 1): lspk[k] = s
missing = [k for k in range(nl) if lspk[k] is None]; assert not missing, missing
wspk = []
for k in range(nl):
    wspk += [lspk[k]] * (LI[k + 1] - LI[k])
# speakers from the Riverside separate-track transcript, aligned word by word (align_speakers.py), when available
import os
if os.path.exists('/tmp/leo_spk_rv.txt'):
    wspk = [int(c) for c in open('/tmp/leo_spk_rv.txt').read().strip()]; assert len(wspk) == len(W)
norm = lambda t: re.sub(r"[^a-z0-9%']", '', t.lower().replace('’', "'"))
STAR = [(r'(?i)bullshit', 'BULLSH*T'), (r'(?i)fucking', 'F*CKING'), (r'(?i)fucked', 'F*CKED'), (r'(?i)fuck', 'F*CK'), (r'(?i)shit', 'SH*T'), (r'(?i)bitch', 'B*TCH')]
phr, miss = [], []
for line, text in PH:
    if text in ('non', 'AI'): continue
    toks = [norm(x) for x in text.split()]; ws = range(LI[line], LI[line + 1])
    wn = [norm(W[i][2]) for i in ws]; hit = None
    for j in range(len(wn) - len(toks) + 1):
        if wn[j:j + len(toks)] == toks: hit = ws[j]; break
    if hit is None:
        # allow the phrase to run into the next line
        ws2 = range(LI[line], LI[min(nl, line + 2)]); wn2 = [norm(W[i][2]) for i in ws2]
        for j in range(len(wn2) - len(toks) + 1):
            if wn2[j:j + len(toks)] == toks: hit = ws2[j]; break
    if hit is None: miss.append((line, text)); continue
    up = ' '.join(W[i][2] for i in range(hit, hit + len(toks))).upper()
    up = re.sub(r'^[^A-Z0-9]+|[,.;:]+$', '', up).replace('"', '').replace('“', '').replace('”', '')
    for a, b in STAR: up = re.sub(a, b, up)
    key = max(toks, key=len)
    phr.append([round(W[hit][0] / 100, 2), wspk[hit], up, key])
phr.sort(key=lambda p: p[0])
dt, du, s, w = [], [], [], []; last = 0
for i, x in enumerate(W):
    dt.append(x[0] - last); last = x[0]; du.append(max(8, min(300, x[1] - x[0]))); s.append(wspk[i]); w.append(x[2])
out = {'v': 1, 'ep': 'leo-marrs', 'title': 'Creativity, Consciousness & the Breath Between', 'guest': 'Leo Marrs', 'host': 'Jay',
       'speakers': ['Jay', 'Leo Marrs'], 'guestShort': 'Leo', 'duration': 2670.24, 'eq': {'fps': 15, 'bands': 20},
       'words': {'dt': dt, 'd': du, 's': s, 'w': w}, 'phrases': phr,
       'source': 'words pass 28 Nov 2026: Whisper small.en word timings in the browser; speakers from the Riverside separate-track transcript (session 929ee544), aligned word by word; phrases hand-picked'}
json.dump(out, open('/tmp/leo_data.json', 'w'), separators=(',', ':'))
open('/tmp/leo_spk.txt', 'w').write(''.join(str(x) for x in wspk))
print('phrases', len(phr), 'missed', len(miss)); print(miss[:40])
print('jay words', wspk.count(0), 'leo words', wspk.count(1))
