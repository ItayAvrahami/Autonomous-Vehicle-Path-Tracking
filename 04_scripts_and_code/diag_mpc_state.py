import json

entries = []
with open('run_mpc_results.json') as f:
    for line in f:
        line = line.strip()
        if not line: continue
        try:
            obj = json.loads(json.loads(line)['content'])
        except Exception:
            try: obj = json.loads(line)
            except Exception: continue
        entries.append(obj)

tracks = ['S-Curve', 'Figure-ish', 'Grand Prix']
state = {t: {'acc': 0, 'smooth': 0, 'src': ''} for t in tracks}

for e in entries:
    dec = str(e.get('decision', ''))
    if 'KEEP' not in dec:
        continue
    for t in tracks:
        r = e['results'][t]
        if r['acc'] > state[t]['acc']:
            state[t] = {'acc': r['acc'], 'smooth': r['smooth'], 'src': e['id']}

print("MPC final per-track best:")
total = 0
for t in tracks:
    s = state[t]
    row = f"  {t}: acc={s['acc']} smooth={s['smooth']} from={s['src']}"
    print(row)
    total += s['acc'] + s['smooth'] + 700 + 400
print(f"Rolling best (hypothetical combined): {total}")
