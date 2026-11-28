#!/usr/bin/env python3
"""Assemble ../index.html from template.html + style.css + popular.py.
   Usage: python3 src/build.py [SPOTIFY_CLIENT_ID]"""
import json, os, sys
d = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, d)
from popular import POPULAR
from facts import FACTS
POPULAR = [[t, a, FACTS.get(f'{t}|{a}', '')] for t, a in POPULAR]
t = open(os.path.join(d, "template.html"), encoding="utf-8").read()
cid = sys.argv[1] if len(sys.argv) > 1 else ""
if not cid:  # keep the id already in index.html when rebuilding
    try:
        import re
        m = re.search(r"SPOTIFY_CLIENT_ID = '([^']*)'", open(os.path.join(d, "..", "index.html"), encoding="utf-8").read())
        cid = m.group(1) if m else ""
    except FileNotFoundError:
        pass
t = (t.replace("%%CSS%%", open(os.path.join(d, "style.css"), encoding="utf-8").read())
      .replace("%%POPULAR%%", json.dumps(POPULAR, ensure_ascii=False))
      .replace("%%SPOTIFY_CLIENT_ID%%", cid))
open(os.path.join(d, "..", "index.html"), "w", encoding="utf-8").write(t)
print(f"index.html built: {len(POPULAR)} popular songs, Spotify login {'on' if cid else 'off'}")
