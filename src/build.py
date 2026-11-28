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
def logo(gid, size):
    return (f'<svg class="logo" width="{size}" height="{size}" viewBox="0 0 48 48" aria-hidden="true">'
            f'<defs><linearGradient id="{gid}" x1="0" y1="1" x2="0.4" y2="0"><stop offset="0" stop-color="#ff3d6e"/><stop offset="1" stop-color="#ffb547"/></linearGradient></defs>'
            f'<path fill="url(#{gid})" d="M25.5 2.5c1.2 6.8 7.6 10.6 10.4 17.2 2.6 6.1 1.4 13.6-3.6 18.3a14.8 14.8 0 0 1-21.6-1.2C6.6 31.6 7.6 24.4 12 19.5c.4 3.3 1.8 5.8 4.2 7.2-1.3-9 3-17.2 9.3-24.2z"/>'
            '<g fill="#fff"><ellipse cx="21.2" cy="35.4" rx="4.1" ry="3.3" transform="rotate(-18 21.2 35.4)"/>'
            '<rect x="23.6" y="20.5" width="2.6" height="15"  rx="1.2"/>'
            '<path d="M24.8 20.4c3.6.4 6.6 2.4 7.3 6.2-1.6-1.6-3.9-2.4-7.3-2.5z"/></g></svg>')
t = t.replace("%%LOGO_HEADER%%", logo("lg1", 34)).replace("%%LOGO_INTRO%%", logo("lg2", 64))
t = (t.replace("%%CSS%%", open(os.path.join(d, "style.css"), encoding="utf-8").read())
      .replace("%%POPULAR%%", json.dumps(POPULAR, ensure_ascii=False))
      .replace("%%SPOTIFY_CLIENT_ID%%", cid))
open(os.path.join(d, "..", "index.html"), "w", encoding="utf-8").write(t)
print(f"index.html built: {len(POPULAR)} popular songs, Spotify login {'on' if cid else 'off'}")
