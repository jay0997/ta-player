# Remaster player kits

Every episode in the remaster queue gets its **full** ta-player (Bruce / Tyler / Cindy / Heffler standard). Work that doesn't depend on the remastered media is done ahead of time as a **kit**; release day is mechanical.

## Kit = `tools/remaster/<slug>/`
- `full.json`: same schema as `tools/archive/heffler-remaster/full.json`, plus a `kit` block (queue position, episode number, `archiveId` = old Riverside episode id, `oldPage`, `gary`, `room`, notes). Release-time fields stay `null`: `folder`, `youtube`, `audio`, `video`, `page`.
- `lessons.py`: `LESSONS = [(seconds_on_OLD_audio, "exact quote", "takeaway"), ...]`, 6-7 per episode. Quotes are verbatim from the archive words; run `python3 check.py <slug>` to verify and re-time them.
- Kits never touch the live site. Nothing in `tools/` is linked from any page.

## Building a kit
1. `python3 dump.py <archiveId>`: compact phrase list (already hand-picked highlights) for reading the episode.
2. `python3 ctx.py <archiveId> <mm:ss> [secs]`: exact words around a moment, to lift quotes.
3. Show notes + guest links: the current Podpage page (`oldPage`). Use only links that are on it or otherwise verified; never invent URLs.
4. Write `full.json` + `lessons.py`, then `python3 check.py <slug>` (exit 0 = every quote found).
- Archive words for all ~179 episodes are on branch `words-pass-staging` (`archive/<id>/data.json`); the scripts read from there.

## Release day (when the remastered episode is live on Riverside)
1. Whisper words pass on the remastered audio (browser `tools/words.html` + `queue.js`), speakers from the Riverside transcript of the remaster upload.
2. `tools/archive/remap.py <old archive data.json> <slug>` carries the old hand-picked phrases onto the new timing; hand-check misses.
3. Fill `folder` (e.g. `ep128`), `youtube`, `audio`, `video` (Riverside clip mp3/mp4), `page` (new Podpage page). Re-point any `more` links whose episodes have since been remastered (old pages go away when old imports are unpublished).
4. Images into the work folder `img/<slug>_{cover,guest,poster,share}.jpg`: cover = new remaster cover, poster = 1920x1080 from the 4K thumbnail, share = 1200x630, guest = from the cover or Podpage guest photo.
5. Copy the kit into the work folder, `python3 tools/archive/build_full.py <slug>`. Lessons are re-found by quote anywhere in the new words (nearest to the old time), so the remaster's new open/cuts don't break them.
6. Push to main, wait for Pages, then Podpage `custom_embed_html` on the new episode page (Tyler's embed with the folder swapped). Update `latest.json` only if this is the newest release.
