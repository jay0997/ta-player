"""room.py <slug>: after ep.py build, turn the episode into "the room" mode (one purple speaker).
data.json gets room:true, speakers ["The room","The room"], every word and phrase on speaker 0;
eq.bin speaker byte = 1 wherever anyone talks, so the EQ draws purple."""
import json, sys, numpy as np
D = sys.argv[1] + '/'
d = json.load(open(D + 'data.json'))
d['room'] = True; d['speakers'] = ['The room', 'The room']; d['guestShort'] = 'The room'; d['host'] = 'The room'
d['words']['s'] = [0] * len(d['words']['s'])
for p in d['phrases']: p[1] = 0
json.dump(d, open(D + 'data.json', 'w'), separators=(',', ':'))
a = np.fromfile(D + 'eq.bin', dtype=np.uint8).reshape(-1, 21); a[:, 0] = np.where(a[:, 0] > 0, 1, 0); a.tofile(D + 'eq.bin')
print(sys.argv[1], 'room mode: words', len(d['words']['s']), 'phrases', len(d['phrases']))
