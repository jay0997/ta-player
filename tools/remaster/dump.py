"""dump.py <archive-id> [ref]: compact phrase list (time, speaker, text) from archive/<id>/data.json for lesson picking.
ref defaults to the words-pass-staging branch, which holds the whole archive."""
import json, subprocess, sys
aid = sys.argv[1]; ref = sys.argv[2] if len(sys.argv) > 2 else 'origin/words-pass-staging'
d = json.loads(subprocess.check_output(['git', 'show', f'{ref}:archive/{aid}/data.json']))
sp = d['speakers']; print(d['title'], '|', d['guest'], '|', round(d['duration'] / 60), 'min |', [s['name'] if isinstance(s, dict) else s for s in sp])
out = []
for t, s, txt, _ in d['phrases']:
    out.append(f"{int(t)//60}:{int(t)%60:02d}{'JG'[s] if s < 2 else s} {txt.lower()}")
print(' | '.join(out))
