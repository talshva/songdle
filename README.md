# Songdle

Guess the song from 0.5s → 1s → 3s → 10s clips. Live at https://talshva.github.io/songdle/

**Song sources** (⚙︎):
- **Popular hits** (default) — built-in Hebrew + English hits, no login. Everyone gets the same daily song.
- **Log in with Spotify** — your top, saved and recent tracks. Spotify Development Mode allows only 5 users, added by email in the Spotify dashboard.
- **Upload Spotify history** — your Extended streaming history zip; filter by play count and how long since you last played it. Read in the browser only.

Clips: iTunes Search API 30s previews (looked up one song at a time). Autocomplete: your songs + live iTunes search.
Lyric guesses (4+ words, exact line) are checked against LRCLIB (lrclib.net); lyrics are never shown.

## Editing
Edit `src/` then run `python3 src/build.py [SPOTIFY_CLIENT_ID]` to regenerate `index.html`.
- `src/popular.py` — the popular song list
- `src/template.html` — page + game code
- `src/style.css` — styles
