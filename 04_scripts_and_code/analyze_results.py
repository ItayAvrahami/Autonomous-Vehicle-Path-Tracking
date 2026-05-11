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

def per_track_bests(entries, label):
    print(f"\n=== {label}: per-track best acc ever ===")
    tracks = ['S-Curve', 'Figure-ish', 'Grand Prix']
    best = {t: (0, '', '') for t in tracks}
    for e in entries:
        r = e['results']
        eid = e['id']
        desc = e['desc']
        for t in tracks:
            acc = r[t]['acc']
            if acc > best[t][0]:
                best[t] = (acc, eid, desc)
    for t in tracks:
        acc, eid, desc = best[t]
        print(f"  {t}: acc={acc}  from {eid}")
        print(f"    {desc}")

def summary(entries, label):
    print(f"\n=== {label} ({len(entries)} entries) ===")
    kept = [e for e in entries if 'KEEP' in str(e.get('decision', ''))]
    print(f"KEPT entries: {len(kept)}")
    print("Last 8:")
    for e in entries[-8:]:
        r = e['results']
        sc = r['S-Curve']['acc']
        fi = r['Figure-ish']['acc']
        gp = r['Grand Prix']['acc']
        t = sum(r[x]['total'] for x in r)
        eid = e['id']
        k = "KEEP" if 'KEEP' in str(e.get('decision', '')) else "rej "
        col = any(r[x]['collision'] for x in r)
        div = any(r[x]['diverged'] for x in r)
        flag = " COLL" if col else (" DIV" if div else "")
        print(f"  [{k}] {eid}: SC={sc} Fish={fi} GP={gp} total={t}{flag}")

pidff = load_results('run_pidff_results.json')
mpc = load_results('run_mpc_results.json')
per_track_bests(pidff, 'PIDFF')
per_track_bests(mpc, 'MPC')
summary(pidff, 'PIDFF')
summary(mpc, 'MPC')
