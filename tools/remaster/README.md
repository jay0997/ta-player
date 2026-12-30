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

## Dec 30 2026: release-day pipeline used for EP001 / EP002 (no browser needed)
Scripts in `tools/remaster/pipeline/` (work folder paths are at the top of each):
1. `tx.py <n>`: Whisper large-v3-turbo on the published full-quality audio. 2. `merge.py` + `gaps.py`: settled phrase list re-timed to the new words, stretches still quiet are listed for hand picks. 3. `words.py`: new words + punctuation from the older words file where they match. 4. `diar.py` + `spk.py`: who is talking, by voice. 5. `final.py`: spelling fixes (`fix2.txt`), extra phrases (`fix.json`), writes `data.json`. 6. `../../archive/tamir-release/eq.py`, then `archive/eq_speakers.py` (byte 0 = who is talking; without it the Conversation graph is empty). 7. `build_full.py`, then `arch.py` (floating words on the Episodes-page card).
- Hook-up: add the new Riverside episode id to `FULL` in `player.js`. The new Podpage page then shows the full player by itself; nothing to paste in Podpage.
- Poster/share/cover/guest images: from the full-size thumbnail PNG and 3000px cover only.

Picking phrases faster (Jordan, Christine): `draft.py` -> `apply.py <slug> list` prints a cleaned numbered list; write `<slug>/ed.txt` (`<n> NEW TEXT`, empty = drop, trailing ` *` = highlighted) -> `apply.py <slug>` -> `fill.py` (candidates for gaps) -> `adddrop.txt`/`added.txt` + `addin.py` -> `adj.json` + `adj.py` (renames/adds) -> `spkfix.py` -> `final.py` -> `chk.py` (every phrase against the spoken words, plus gaps) -> `eq_speakers.py` -> `build_full.py` -> `arch.py`.
