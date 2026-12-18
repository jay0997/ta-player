"""build_full.py <slug>: words/<slug>/{data.json,eq.bin,full.json,lessons.py} + img -> ta-player/<folder>/"""
import json, sys, shutil, os, html
slug = sys.argv[1]; D = slug + '/'; F = json.load(open(D + 'full.json')); A = json.load(open(D + 'data.json'))
ns = {}; exec(open(D + 'lessons.py').read(), ns)
T = []; t = 0
for dt in A['words']['dt']: t += dt; T.append(t / 100)
import re
norm = lambda x: re.sub(r"[^a-z0-9]", '', x.lower()); wn = [norm(x) for x in A['words']['w']]
les = []
for t0, quote, sub in ns['LESSONS']:
    toks = [norm(x) for x in quote.split() if norm(x)][:4]; best = None
    for j in range(len(wn) - len(toks)):
        if wn[j:j + len(toks)] == toks and (best is None or abs(T[j] - t0) < abs(T[best] - t0)): best = j
    assert best is not None, quote
    if abs(T[best] - t0) > 40: print(f'note: lesson moved {T[best] - t0:+.0f}s (kit times are on the old audio):', quote)
    les.append([round(T[best], 2), A['words']['s'][best], quote, sub])
out = {'v': 1, 'ep': F['number'], 'title': F['guest'], 'guest': F['guest'], 'host': 'Jay', 'speakers': F['speakers'], 'duration': A['duration'],
       'audio': F['audio'], 'video': F['video'], 'videoPoster': 'poster.jpg', 'youtube': F['youtube'], 'eq': {'file': 'eq.bin', 'fps': 15, 'bands': 20},
       'lessons': les, 'phrases': A['phrases'], 'words': A['words'],
       'meta': {'number': F['number'], 'title': F['title'], 'subtitle': F['subtitle'], 'guest': F['guest'], 'guestShort': F['guestShort'], 'badge': F.get('badge', 'REMASTERED'),
                'cover': 'cover.jpg', 'links': [], 'guestCard': F['guestCard'], 'resources': F['resources'], 'blurb': F['blurb'], 'more': F['more']},
       'source': A.get('source', '')}
R = '/home/user/ta-player/' + F['folder'] + '/'; os.makedirs(R, exist_ok=True)
json.dump(out, open(R + 'data.json', 'w'), separators=(',', ':'), ensure_ascii=False)
shutil.copy(D + 'eq.bin', R + 'eq.bin')
for k in ['cover', 'guest', 'poster', 'share']: shutil.copy(f'img/{slug}_{k}.jpg', R + k + '.jpg')
e = html.escape; t1 = f"{F['title']} · {F['guest']}"
open(R + 'index.html', 'w').write(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(t1)} · The Tragedy Academy</title>
<meta name="description" content="{e(F['blurb'])}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="The Tragedy Academy">
<meta property="og:title" content="{e(t1)}">
<meta property="og:description" content="{e(F['blurb'])}">
<meta property="og:url" content="https://jay0997.github.io/ta-player/{F['folder']}/">
<meta property="og:image" content="https://jay0997.github.io/ta-player/{F['folder']}/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(t1)}">
<meta name="twitter:image" content="https://jay0997.github.io/ta-player/{F['folder']}/share.jpg">
<link rel="icon" href="../img/sign_on.webp" type="image/webp">
<style>body{{margin:0;background:#111;padding:24px}}main{{max-width:1240px;margin:0 auto}}@media(max-width:600px){{body{{padding:0}}}}</style>
</head><body><main>
<div data-ta-player="{F['folder']}"></div>
<script src="../player.js" defer></script>
</main></body></html>
''')
print(slug, '->', R, 'lessons', len(les), 'phrases', len(A['phrases']), 'words', len(T))
