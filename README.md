# חמשיר (hotsong)

מנחשים שירים מקטעים של 0.5 → 1 → 3 → 10 שניות. Guess the song from tiny clips.

- **Daily** — one popular hit a day, same for everyone. **Endless** — keep going.
- Songs: built-in Hebrew + English hits (default, mixed), or load your own via Exportify CSV, Spotify login (owner-approved accounts only), or a Spotify history zip.
- Guess by title or by an exact lyric line (4+ words, checked via LRCLIB; lyrics are never shown).
- Clips: iTunes Search API previews. Blurbs after a correct guess: `src/facts.py`, Wikipedia fallback.

## Editing
Edit `src/` and run `python3 src/build.py [SPOTIFY_CLIENT_ID]` to regenerate `index.html`.
