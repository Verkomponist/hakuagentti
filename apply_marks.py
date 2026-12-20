"""Kirjaa sivulta lähetetyt merkinnät (GitHub-issuet, label 'merkinnat') data.json-tiedostoon.
Käyttö: python3 apply_marks.py            -> hakee avoimet issuet gh api:lla, kirjaa, tulostaa käsitellyt issuenumerot
        python3 apply_marks.py --close N.. -> kommentoi ja sulkee issuet (aja vasta kun commit on pushattu)"""
import json, re, subprocess, sys
R = "repos/Verkomponist/hakuagentti"
def gh(*a):
    return subprocess.run(["gh", "api", *a], check=True, capture_output=True, text=True).stdout
if len(sys.argv) > 2 and sys.argv[1] == "--close":
    for n in sys.argv[2:]:
        gh(f"{R}/issues/{n}/comments", "-f", "body=Kirjattu data.json-tiedostoon.")
        gh("-X", "PATCH", f"{R}/issues/{n}", "-f", "state=closed")
    sys.exit()
issues = json.loads(gh(f"{R}/issues?state=open&labels=merkinnat&per_page=100"))
d = json.load(open("data.json"))
idx = {}
for xs in d["lists"].values():
    for i in xs: idx.setdefault(i["id"], []).append(i)
done, recs = [], []
for iss in sorted(issues, key=lambda x: x["number"]):
    m = re.search(r"```json\s*(.*?)```", iss.get("body") or "", re.S)
    if not m: continue
    try: rows = json.loads(m.group(1))
    except Exception: continue
    for k, r in enumerate(rows): recs.append((r.get("aika") or "", iss["number"], k, r))
    done.append(iss["number"])
for _, _, _, r in sorted(recs):
    t = r.get("aika") or ""
    for i in idx.get(r.get("id"), []):
        if t and "menestyi" not in r and i.get("muutettu", "") > t: continue  # uudempi tieto jo kirjattu
        if "merkinta" in r:
            i["merkinta"] = r["merkinta"]
            if r["merkinta"] in ("Tehty", "Tarpeeton"): i["merkitty"] = r.get("merkitty") or i.get("merkitty") or t[:10]
            else: i.pop("merkitty", None)
        if "menestyi" in r:
            if t and i.get("menestyi_aika", "") > t: continue
            if r["menestyi"]:
                i["menestyi"] = True; i["menestyi_pvm"] = r.get("menestyi_pvm") or t[:10]
            else:
                i.pop("menestyi", None); i.pop("menestyi_pvm", None)
            if t: i["menestyi_aika"] = t
            continue
        if "kalenterissa" in r: i["kalenterissa"] = bool(r["kalenterissa"])
        if t: i["muutettu"] = t
json.dump(d, open("data.json", "w"), ensure_ascii=False, indent=2)
print(" ".join(map(str, done)))
