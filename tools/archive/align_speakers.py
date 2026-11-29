import json, re, sys, difflib
rv = json.load(open(sys.argv[1]))['sentences']
d = json.load(open('/tmp/leo_words.json')); W = d['w']
norm = lambda t: re.sub(r"[^a-z0-9]", '', t.lower())
host = sys.argv[2] if len(sys.argv) > 2 else 'Jay'
rt, rs = [], []
for r in sorted(rv, key=lambda r: r['playableStartMs']):
    for tok in r['text'].split():
        n = norm(tok)
        if n: rt.append(n); rs.append(0 if r['speaker'] == host else 1)
wt = [norm(w[2]) for w in W]
sm = difflib.SequenceMatcher(None, wt, rt, autojunk=False)
lab = [None] * len(W); matched = 0
for a, b, n in sm.get_matching_blocks():
    for k in range(n):
        lab[a + k] = rs[b + k]; matched += 1
# unmatched words take the label of the nearest matched word before them (else after)
for i in range(len(lab)):
    if lab[i] is None:
        j = i - 1
        while j >= 0 and lab[j] is None: j -= 1
        if j >= 0: lab[i] = lab[j]
        else:
            j = i + 1
            while lab[j] is None: j += 1
            lab[i] = lab[j]
old = open('/tmp/leo_spk.txt').read().strip()
diff = sum(1 for i in range(len(lab)) if str(lab[i]) != old[i])
print('whisper words', len(W), 'riverside tokens', len(rt), 'matched', matched, f'({matched/len(W):.0%})', 'changed vs hand-marked', diff)
open('/tmp/leo_spk_rv.txt', 'w').write(''.join(map(str, lab)))
