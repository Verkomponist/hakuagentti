#!/usr/bin/env python3
"""Luo ics/<id>.ics jokaiselle data.json-kohteelle. Aja ennen committia."""
import json, os, datetime, re
IKKUNA = {"residenssit": 7, "professuurit": 14, "kilpailut": 28, "deadlinevahti": 7}
d = json.load(open("data.json", encoding="utf-8"))
os.makedirs("ics", exist_ok=True)
def esc(s): return str(s).replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")
def fold(line):
    b = line.encode("utf-8"); out = []
    while len(b) > 73:
        cut = 73
        while (b[cut] & 0xC0) == 0x80: cut -= 1
        out.append(b[:cut].decode()); b = b[cut:]
    out.append(b.decode()); return "\r\n ".join(out)
tehty = set()
for lista, xs in d["lists"].items():
    for i in xs:
        if i["id"] in tehty or not i.get("deadline"): continue
        tehty.add(i["id"])
        koti = lista
        for k, v in i.get("tiedot", []):
            if k == "Lista":
                koti = {"Residenssit ja apurahat": "residenssit", "Professuurit": "professuurit", "Kilpailut": "kilpailut", "Deadline-vahti": "deadlinevahti"}.get(v, koti)
        dl = datetime.datetime.fromisoformat(i["deadline"][:16] if len(i["deadline"]) > 10 else i["deadline"] + "T23:59")
        paiva = dl.date() - datetime.timedelta(days=IKKUNA.get(koti, 7))
        if paiva < datetime.date.today(): paiva = datetime.date.today()
        kuvaus = f"Deadline {dl.day}.{dl.month}.{dl.year}" + (f" klo {dl:%H.%M} (Berliinin aikaa)" if len(i['deadline']) > 10 else "") + "\n" + "\n".join(f"{k}: {v}" for k, v in i.get("tiedot", [])) + f"\n{i.get('linkki','')}"
        rivit = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Hakuagentti//FI", "CALSCALE:GREGORIAN", "METHOD:PUBLISH", "BEGIN:VEVENT",
                 f"UID:{i['id']}@hakuagentti", f"DTSTAMP:{datetime.datetime.now(datetime.timezone.utc):%Y%m%dT%H%M%SZ}",
                 f"DTSTART;VALUE=DATE:{paiva:%Y%m%d}", f"DTEND;VALUE=DATE:{paiva + datetime.timedelta(days=1):%Y%m%d}",
                 f"SUMMARY:{esc('DL ' + f'{dl.day}.{dl.month}. ' + i['nimi'])}", f"DESCRIPTION:{esc(kuvaus)}",
                 f"URL:{i.get('linkki','')}", "TRANSP:TRANSPARENT",
                 "BEGIN:VALARM", "ACTION:DISPLAY", f"DESCRIPTION:{esc('Deadline lähestyy: ' + i['nimi'])}", "TRIGGER:PT9H", "END:VALARM",
                 "END:VEVENT", "END:VCALENDAR"]
        open(f"ics/{re.sub(r'[^A-Za-z0-9_-]', '-', i['id'])}.ics", "w", encoding="utf-8", newline="").write("\r\n".join(fold(r) for r in rivit) + "\r\n")
print(f"{len(tehty)} kalenteritiedostoa")
