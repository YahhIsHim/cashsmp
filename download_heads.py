"""Downloads every player's Minecraft head into the website folder.
Run:  python download_heads.py
Needs Python 3 and an internet connection. Re-run any time you change names in config.yml."""
import re, os, urllib.request, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
names = []
for line in open(os.path.join(HERE, "src/main/resources/config.yml"), encoding="utf-8"):
    m = re.match(r"^\s+[SABCDF]:\s*(\S+)", line)
    if m and "?" not in m.group(1):
        names.append(m.group(1))

out = os.path.join(HERE, "src/main/resources/web/heads")
os.makedirs(out, exist_ok=True)
ok = 0
for n in names:
    url = "https://mc-heads.net/avatar/" + urllib.parse.quote(n) + "/64"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        data = urllib.request.urlopen(req, timeout=15).read()
        open(os.path.join(out, n + ".png"), "wb").write(data)
        ok += 1
        print("ok     ", n)
    except Exception as e:
        print("FAILED ", n, e)
print(f"\nDone: {ok}/{len(names)} heads saved to {out}")
