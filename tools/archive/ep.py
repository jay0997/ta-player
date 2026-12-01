"""Words pass for one archive episode.
  python3 ep.py prep  <slug>   -> speakers from Riverside, prints a readable transcript (t | who | line) to <slug>/lines.txt
  python3 ep.py build <slug>   -> data.json + eq.bin from picks.py into <slug>/
Inputs in <slug>/: words.json ({"w":[[startcs,endcs,text],...],"dur":s}), eq.b64 (gzip, browser), meta.json, picks.py (PH = [(t, "exact words")]),
and optionally rv.json (Riverside aligned transcript) + meta host label. No rv.json = host only (solo episode)."""
import json, re, sys, os, difflib, base64, gzip, math
import numpy as np
cmd, slug = sys.argv[1], sys.argv[2]; D = slug + '/'
M = json.load(open(D + 'meta.json')); src = json.load(open(D + 'words.json')); W = src['w']
norm = lambda t: re.sub(r"[^a-z0-9]", '', t.lower())

def speakers():
    if not os.path.exists(D + 'rv.json'):
        if os.path.exists(D + 'turns.py'):  # hand-marked: TURNS = [(startSec, 'J'|'G'), ...] switch points
            ns = {}; exec(open(D + 'turns.py').read(), ns); T = sorted(ns['TURNS']); out = []; k = 0; cur = 0
            for w in W:
                while k < len(T) and T[k][0] * 100 <= w[0] + 30: cur = 0 if T[k][1] == 'J' else 1; k += 1
                out.append(cur)
            for a, b, s in ns.get('RANGES', []):  # stretches marked by hand
                for i, w in enumerate(W):
                    if a * 100 <= w[0] < b * 100: out[i] = 0 if s == 'J' else 1
            return out, 1.0
        return [0] * len(W), 1.0
    rv = json.load(open(D + 'rv.json'))['sentences']; rt, rs = [], []
    for r in sorted(rv, key=lambda r: r['playableStartMs']):
        for tok in r['text'].split():
            n = norm(tok)
            if n: rt.append(n); rs.append(0 if r['speaker'] in M['hostLabels'] else 1)
    wt = [norm(w[2]) for w in W]; lab = [None] * len(W); m = 0
    for a, b, n in difflib.SequenceMatcher(None, wt, rt, autojunk=False).get_matching_blocks():
        for k in range(n): lab[a + k] = rs[b + k]; m += 1
    for i in range(len(lab)):
        if lab[i] is None:
            j = i - 1
            while j >= 0 and lab[j] is None: j -= 1
            if j >= 0: lab[i] = lab[j]
            else:
                j = i + 1
                while j < len(lab) and lab[j] is None: j += 1
                lab[i] = lab[j] if j < len(lab) else 0
    if os.path.exists(D + 'turns.py'):  # hand turns override the start of a session Riverside didn't record (UNTIL = seconds)
        ns = {}; exec(open(D + 'turns.py').read(), ns); T = sorted(ns['TURNS']); U = ns.get('UNTIL', 1e9) * 100; k = 0; cur = 0
        for i, w in enumerate(W):
            if w[0] >= U: break
            while k < len(T) and T[k][0] * 100 <= w[0] + 30: cur = 0 if T[k][1] == 'J' else 1; k += 1
            lab[i] = cur
        for a, b, s in ns.get('RANGES', []):  # RANGES = [(startSec, endSec, 'J'|'G')]: fix stretches Riverside put on the wrong track
            for i, w in enumerate(W):
                if a * 100 <= w[0] < b * 100: lab[i] = 0 if s == 'J' else 1
    return lab, m / max(1, len(W))

def lines(spk):
    L = []; cur = None
    for i, w in enumerate(W):
        brk = cur is None or spk[i] != cur['s'] or w[0] - cur['e'] > 90 or cur['n'] >= 24
        if brk: cur = {'i': i, 's': spk[i], 'b': w[0], 'e': w[1], 't': w[2], 'n': 1}; L.append(cur)
        else: cur['t'] += ' ' + w[2]; cur['e'] = w[1]; cur['n'] += 1
        if re.search(r'[.?!]["\']?$', w[2]) and cur['n'] >= 6: cur = None
    return L

if cmd == 'prep':
    spk, rate = speakers(); json.dump(spk, open(D + 'spk.json', 'w'))
    tag = ['J', 'G']
    with open(D + 'lines.txt', 'w') as f:
        for l in lines(spk): f.write(f"{l['b']/100:.0f}|{tag[l['s']]}|{l['t']}\n")
    print(slug, 'words', len(W), 'matched', f'{rate:.0%}', 'host', spk.count(0), 'guest', spk.count(1))

if cmd == 'build':
    spk = json.load(open(D + 'spk.json')); sys.path.insert(0, D)
    import importlib.util; spec = importlib.util.spec_from_file_location('picks', D + 'picks.py'); P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
    STAR = [(r'(?i)bullshit', 'BULLSH*T'), (r'(?i)fucking', 'F*CKING'), (r'(?i)fucked', 'F*CKED'), (r'(?i)fuck', 'F*CK'), (r'(?i)shit', 'SH*T'), (r'(?i)bitch', 'B*TCH'), (r'(?i)asshole', 'A*SHOLE')]
    T = [w[0] / 100 for w in W]; wn = [norm(w[2]) for w in W]; phr = []; miss = []
    for t, text in P.PH:
        toks = [norm(x) for x in text.split() if norm(x)]; hit = None; best = 1e9
        for j in range(len(W) - len(toks) + 1):
            if abs(T[j] - t) > 25: continue
            if wn[j:j + len(toks)] == toks and abs(T[j] - t) < best: hit, best = j, abs(T[j] - t)
        if hit is None: miss.append((t, text)); continue
        up = ' '.join(W[i][2] for i in range(hit, hit + len(toks))).upper()
        up = re.sub(r'^[^A-Z0-9]+|[,.;:]+$', '', up).replace('"', '')
        for a, b in STAR: up = re.sub(a, b, up)
        phr.append([round(T[hit], 2), spk[hit], up, max(toks, key=len)])
    phr.sort(key=lambda p: p[0])
    GAP = float(M.get('minGap', 2.5)); kept = []
    for p in phr:
        if not kept or p[0] - kept[-1][0] >= GAP: kept.append(p)
    phr = kept
    dt, du, s, w = [], [], [], []; last = 0
    for i, x in enumerate(W):
        dt.append(x[0] - last); last = x[0]; du.append(max(8, min(300, x[1] - x[0]))); s.append(spk[i]); w.append(x[2])
    out = {'v': 1, 'ep': slug, 'title': M['title'], 'guest': M.get('guest', ''), 'host': 'Jay', 'speakers': ['Jay', M.get('guest') or 'Jay'],
           'guestShort': M['guestShort'], 'duration': round(src['dur'], 2), 'eq': {'fps': 15, 'bands': 20},
           'words': {'dt': dt, 'd': du, 's': s, 'w': w}, 'phrases': phr, 'source': M['source']}
    json.dump(out, open(D + 'data.json', 'w'), separators=(',', ':'))
    raw = gzip.decompress(base64.b64decode(open(D + 'eq.b64').read().strip()))
    a = np.frombuffer(raw, dtype=np.uint8).reshape(-1, 21).copy(); a[:, 0] = 0; nF = len(a)
    for (st, en, _), k in zip(W, spk):
        a[max(0, int(st / 100 * 15)):min(nF, int(math.ceil(en / 100 * 15)) + 1), 0] |= (2 if k else 1)
    a.tofile(D + 'eq.bin')
    print(slug, 'phrases', len(phr), 'missed', len(miss), miss[:12], 'frames', nF)
