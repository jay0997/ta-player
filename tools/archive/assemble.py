import json, re, sys, base64, gzip, glob
slug, files = sys.argv[1], sys.argv[2:]
parts = {}
for f in files:
    t = json.load(open(f))[0]['text']
    assert 'truncated' not in t[-200:], f
    t = t.split('\n\n(captured at origin')[0]
    if t.startswith('"'): t = json.loads(t)
    m = re.match(r'PART(\d+)/(\d+)<<(.*)>>$', t, re.S); parts[int(m.group(1))] = m.group(3); n = int(m.group(2))
assert sorted(parts) == list(range(n)), sorted(parts)
s = ''.join(parts[k] for k in range(n)); a, b = s.split('|EQ:')
w = json.loads(a); json.dump(w, open(slug + '/words.json', 'w')); open(slug + '/eq.b64', 'w').write(b)
print(slug, 'words', len(w['w']), 'dur', round(w['dur']), 'eq frames', len(gzip.decompress(base64.b64decode(b))) // 21)
