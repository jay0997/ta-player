"""ctx.py <archive-id> <mm:ss|sec> [seconds=40]: words (with speaker) around a time, to lift exact lesson quotes."""
import json, subprocess, sys
aid, t0 = sys.argv[1], sys.argv[2]; span = float(sys.argv[3]) if len(sys.argv) > 3 else 40
t0 = sum(float(x) * 60 ** i for i, x in enumerate(reversed(t0.split(':'))))
d = json.loads(subprocess.check_output(['git', 'show', f'origin/words-pass-staging:archive/{aid}/data.json']))
W = d['words']; t = 0; cur = None; line = []
for dt, w, s in zip(W['dt'], W['w'], W['s']):
    t += dt / 100
    if t0 - 5 <= t <= t0 + span:
        if s != cur:
            if line: print(' '.join(line))
            line = [f"[{int(t)//60}:{int(t)%60:02d} {'JG'[s] if s < 2 else s}]"]; cur = s
        line.append(w)
print(' '.join(line))
