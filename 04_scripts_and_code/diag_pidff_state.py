import json

entries = []
with open('run_pidff_results.json') as f:
    for line in f:
        line = line.strip()
        if not line: continue
        try:
            obj = json.loads(line)
            inner = json.loads(obj['content']) if isinstance(obj, dict) and 'content' in obj else obj
        except:
            continue
        entries.append(inner)

print("=== All PIDFF KEEP entries ===")
for e in entries:
    dec = str(e.get('decision', ''))
    if 'KEEP' not in dec:
        continue
    r = e['results']
    sc = r.get('S-Curve', {})
    fi = r.get('Figure-ish', {})
    gp = r.get('Grand Prix', {})
    print(f"  {e['id']:15s} total={e['total']:5d}  SC a={sc.get('acc',0)} s={sc.get('smooth',0)} | Fish a={fi.get('acc',0)} s={fi.get('smooth',0)} | GP a={gp.get('acc',0)} s={gp.get('smooth',0)}")

# H2 full results
print("\n=== H2 details ===")
for e in entries:
    if e['id'] == 'PIDFF-H2':
        r = e['results']
        for t, d in r.items():
            print(f"  {t}: {d}")
        print(f"  decision: {e['decision']}")
