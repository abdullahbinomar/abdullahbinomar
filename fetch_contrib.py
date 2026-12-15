"""Pulls the public contribution calendar for the profile and saves data/contrib.json."""
import datetime as dt, json, os, re, sys, urllib.request

USER = "abdullahbinomar"
HERE = os.path.dirname(os.path.abspath(__file__))
req = urllib.request.Request(f"https://github.com/users/{USER}/contributions", headers={"User-Agent": "profile-streak"})
html = urllib.request.urlopen(req, timeout=30).read().decode()
cells = {m.group("id"): (m.group("date"), int(m.group("lvl"))) for m in re.finditer(
    r'<td[^>]*?data-date="(?P<date>[\d-]+)"[^>]*?id="(?P<id>[^"]+)"[^>]*?data-level="(?P<lvl>\d)"', html)}
tips = {m.group(1): m.group(2) for m in re.finditer(r'<tool-tip[^>]*?for="([^"]+)"[^>]*>([^<]*)</tool-tip>', html)}
days = {}
for cid, (date, lvl) in cells.items():
    n = re.match(r"\s*(\d+)", tips.get(cid, ""))
    days[date] = [int(n.group(1)) if n else (1 if lvl else 0), lvl]
if len(days) < 300:
    sys.exit(f"only parsed {len(days)} days, keeping old data")
json.dump({"today": dt.date.today().isoformat(), "days": days}, open(os.path.join(HERE, "data", "contrib.json"), "w"))
print("days:", len(days), "total:", sum(v[0] for v in days.values()))
