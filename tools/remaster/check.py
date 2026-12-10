"""check.py <kit-slug>: verify a kit's lessons against the archive words of the old episode and rewrite their times.
Each lesson quote must appear verbatim (first 4 words, punctuation ignored) in the episode words. Prints time + speaker per lesson."""
import json, re, subprocess, sys, os
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), sys.argv[1]); F = json.load(open(K + '/full.json'))
d = json.loads(subprocess.check_output(['git', 'show', f"origin/words-pass-staging:archive/{F['kit']['archiveId']}/data.json"]))
norm = lambda x: re.sub(r"[^a-z0-9]", '', x.lower()); W = d['words']; wn = [norm(x) for x in W['w']]; T = []; t = 0
for dt in W['dt']: t += dt; T.append(t / 100)
ns = {}; exec(open(K + '/lessons.py').read(), ns); out = []; ok = True
for t0, q, sub in ns['LESSONS']:
    toks = [norm(x) for x in q.split() if norm(x)]
    hits = [j for j in range(len(wn) - len(toks)) if wn[j:j + len(toks)] == toks]
    if not hits: print('NOT FOUND (full quote):', q); ok = False; out.append((t0, q, sub)); continue
    j = min(hits, key=lambda j: abs(T[j] - t0)); out.append((round(T[j]), q, sub))
    print(f"{int(T[j])//60}:{int(T[j])%60:02d} s{W['s'][j]} x{len(hits)}  {q}")
open(K + '/lessons.py', 'w').write('# times are on the OLD (archive) audio; build_full re-finds each quote on the remastered audio\nLESSONS = [\n' + ''.join(f'({a}, {json.dumps(b, ensure_ascii=False)}, {json.dumps(c, ensure_ascii=False)}),\n' for a, b, c in out) + ']\n')
sys.exit(0 if ok else 1)
