import json

def load_results(path):
    entries = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line: continue
            try:
                obj = json.loads(json.loads(line)['content'])
            except Exception:
                try: obj = json.loads(line)
                except Exception: continue
            entries.append(obj)
    return entries

pidff = load_results('run_pidff_results.json')

tracks = ['S-Curve', 'Figure-ish', 'Grand Prix']

print("=== PIDFF: all-time best per component per track ===")
best_acc    = {t: (0, '') for t in tracks}
best_smooth = {t: (0, '') for t in tracks}
best_total  = {t: (0, '') for t in tracks}

for e in pidff:
    eid = e['id']
    for t in tracks:
        x = e['results'][t]
        if x['acc']    > best_acc[t][0]:    best_acc[t]    = (x['acc'],    eid)
        if x['smooth'] > best_smooth[t][0]: best_smooth[t] = (x['smooth'], eid)
        if x['total']  > best_total[t][0]:  best_total[t]  = (x['total'],  eid)

for t in tracks:
    print(f"\n  {t}:")
    print(f"    best acc    = {best_acc[t][0]}  from {best_acc[t][1]}")
    print(f"    best smooth = {best_smooth[t][0]}  from {best_smooth[t][1]}")
    print(f"    best total  = {best_total[t][0]}  from {best_total[t][1]}")

# Show current KEEP state per-track
print("\n=== PIDFF: current KEEP state (what runner accepted per track) ===")
kept_per_track = {t: (0, 0, '') for t in tracks}  # acc, smooth, id
for e in pidff:
    dec = str(e.get('decision', ''))
    if 'KEEP' not in dec:
        continue
    for t in tracks:
        x = e['results'][t]
        if t in dec or 'ALL' in dec:
            if x['acc'] > kept_per_track[t][0]:
                kept_per_track[t] = (x['acc'], x['smooth'], e['id'])

for t in tracks:
    acc, sm, eid = kept_per_track[t]
    print(f"  {t}: acc={acc} smooth={sm}  from {eid}")

print("\n=== KEY QUESTION: smooth score gap from max (400) ===")
for t in tracks:
    sm = best_smooth[t][0]
    print(f"  {t}: best smooth={sm}  gap={400-sm} points left  (x3 tracks = {3*(400-sm)} total)")
