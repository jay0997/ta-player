# START HERE — TA Lite Player words pass (archive episodes)

Written 2026-12-01 20:45 ET, updated 21:45 ET. Read this first. The full record (every episode row, method, player details) is in **"TA Lite Player (Archive Pages) - Decisions"**.

## How Jay wants replies
Answer first. Short. One topic per reply. One question at a time. Restate the context a reply depends on. End with a one-line next action. Durable decisions go in project files. Verify live before calling anything done. Swearing is fine.

## What this workstream is
Every old episode page on thetragedyacademy.com has the lite player (live since 2026-11-28). The "words pass" gives each one real rising words, the real EQ and Jay/guest speaker colours, episode by episode, newest first.

## Decisions (with dates, Jay's words where quoted)
- **2026-11-28** — Lite player site-wide (Jay: "love it"). Rising words added in batches through a words pass, newest first (Jay: "run it"). No faking with sentence-level times.
- **2026-11-29** — No episode gets skipped. Jay: "you can still pull phrases and shit from that. just not the actual shit. hannah spanke has some of the best metaphors and delivery ever."
- **2026-11-29** — The episode's own subject is never cut. Jay: "what is the fucking episode about?"
- **2026-11-29, final rule** — Jay: "you are going to find that ALL of them are going to have this. its a show about trauma" … "everything but profanity". Profanity rises starred — Jay: "and that can be SH*T". The builder stars it automatically.
- **2026-11-30** — "The room" mode for crowded episodes with no speaker data. Jay: "maybe a group set of words showing the room is talking". One purple "The room" colour.
- **2026-12-01** — 2024 finished. Jay: "Go" for 2023, newest first, audio versions only (skip "| Video", "Bonus video" and "Archive Video" duplicates).
- **Claude's judgment calls under the final rule (Jay hasn't reviewed these):** left out race jokes, slurs, gratuitous crude bits, song/rap lyrics, unsourced health or science claims (e.g. Delagrange's SSRI claim; J.K. Emezi's Civil War and gender-transition claims), stale crisis-line numbers, and harsh framings of suicide (Jon Katz calling it "selfish"/"cowardice"). Whisper repeat loops are skipped.

## Current status (2026-12-01, late evening ET)
- **2024: done.** **2023: 34 episodes live so far**, each checked on the site (data.json returns 200): Indie Films Detention, Kimberly Braun, Angelica Lara, Nico Verresen, Ryan Deitsch, Ryan McCarthy, Kelsey & Aiden pt 1–2, Exploring New Live Formats, Aaron Gold, Billy Henderson, Nic Martinez, Emma G, David Hawkins, Jeffrey Heim, Jordan Delagrange, Daniel Maigler, Nico Gutierrez, Tyler Council Detention (704), Pirate Broadcast (645), Kálmán Márton (469), J.K. Emezi (339), Clementine Moss (496), Marc Paisant (466), Damien Dibbell (430), Vin Infante (431), Jon Katz (449), Kristal Klear (333), Dallas Fueston Part 2 (372), **Dallas Fueston Part 1 (398), Joseph Grable (774), Hogan Sherrow (690), Keli Kane (621)** — all hand-picked; rows are in the decisions doc. The decisions doc's working copy is `/home/claude/words/doc_lite.md`.
- **Browser queue (restarted 21:30 ET after the old tab was lost):** sasha (transcribing), legolvan, hyland, prison, gunton, jodie, cam, pearl. Still to add to the queue, in order: beijing, castillo, audrey, pritchard, grauman, musto, susan11, marina, origin, bear.

## File locations and IDs
- **Whisper page:** built-in browser tab "seed" at https://jay0997.github.io/ta-player/tools/words.html. Results live only in that tab's memory (`TA.results`).
  - If the tab closes, the queue and finished results are lost. Reopen the page, load `tools/queue.js` from the repo with a script tag, push `[id, mp3]` pairs onto `TA.queue` and run `TA.runQueue()`. mp3 = `hosting_get_episode` → `media.audio.url`.
  - Always pass `tabId:"seed"`.
  - Pull results with `TA.part(id,k,n)`, where n = ceil(result length / 200000). Each part overflows to a file in `/tmp/claude-tool-results/…/mcp-remote-devices-Claude_Browser__javascript_tool-<ms>-….txt`; `./grab.sh <slug> <fromMs> <toMs>` assembles the parts saved between those times.
- **Work folder (Claude's cloud workspace):** `/home/claude/words`. One folder per episode, holding meta.json, turns.py, picks.py, lines.txt and data.json.
  - Tools: grab.sh, ep.py (prep/build), room.py, publish.sh. All in the repo under `tools/archive/` (grab.sh and publish.sh added 1 Dec 21:40 after a workspace reset wiped them). **room.py is not in the repo** — rewrite it if a room-mode episode comes up (sets every word to one speaker and data.json `room:true`, speakers `["The room","The room"]`).
  - Clone the repo to `/home/claude/ta-player` (attach it with push access first), `mkdir /home/claude/words`, copy `tools/archive/*` there.
- **Live files:** repo `jay0997/ta-player`, at `archive/<Riverside episode id>/data.json` + `eq.bin`. publish.sh also saves meta/turns/picks to `tools/archive/<slug>/`.
- **Riverside podcast id:** 10c80b0f-bba1-4e2c-9659-7d01a7193272.
- **Remaining 2023 episode ids** (slug → id): grable b288d722-84e6-4572-a9f9-a83d50e4b850 · hogan 57307f5c-fe24-435b-992c-0b75eb59b04a · keli 06985207-8003-42db-8529-dd1b7653bfdb · sasha bdb52b13-62cf-4810-a2f3-6793711b129b · legolvan 6880c6f4-70a7-42a9-92cd-dd81bd7af017 · hyland 8e134315-fe87-4da1-a8b3-ecd5f218c9a3 · prison fed7aaeb-5631-47e3-b0d7-4cfeb9dac4b5 · gunton 5c773189-4691-401d-9253-fbd7a2e60a75 · jodie 446a5530-24a7-44fc-baa8-28aa1ff4aefd · cam 37ad7206-5708-4c64-acbc-768b0dbe1904 · pearl abab571a-4098-41f3-9c9a-4cd20c54b4c0 · beijing fdf82019-61ad-44c5-8df4-edad3ea0a07b · castillo 3e0620a6-b705-4a80-a38d-811f71eef3b9 · audrey efcc9ca7-cc6f-45fc-a50b-af1498a38d69 · pritchard fbfb153a-1796-4817-a8ca-1161abdd66ee · grauman e5ba9c1b-e6f4-4b25-86ef-d341acb027b1 · musto 48c37f70-86fc-4d45-89ca-7c8dce75e404 · susan11 11ea9f05-acc8-4692-aa65-3cf51b45d5d8 · marina 771a2760-3e34-4dd3-91b0-0c8cbeb25675 · origin 2beb6371-b718-4e39-8e59-f21527076fbe · bear b3361fa0-88fa-4200-8ae5-29e9b03b7041.

## How one episode is done
1. Pull the transcript parts from the seed tab.
2. Run `./grab.sh <slug> <fromMs> <toMs>`.
3. Write meta.json and turns.py:
   - Riverside rv.json if there is one.
   - Otherwise hand-marked `RANGES=[(s,e,'G')]` (Jay and Gary both count as host).
   - For crowded Detentions, room mode: `TURNS=[(0,'J')]`.
4. Run `python3 ep.py prep <slug>` and read lines.txt in full. Re-run prep after any change to turns.py, or the speaker colours won't apply.
5. Write picks.py as `PH=[(t,"exact words"),...]`. Phrases must be at least 2.5 s apart.
6. Run `python3 ep.py build <slug>`. For room mode, also run `python3 room.py <slug>`.
7. Run `./publish.sh <slug>`.
8. Wait about 75 s, then check data.json returns 200 in the seed tab.
9. Add a row to the decisions doc.

## Open problems
- **The Browser pane must be showing on the Mac.** Hidden, Whisper is throttled. (1 Dec 21:30: hidden, still about 35 s per 4-minute window.)
- **Claude's cloud workspace can restart.** It did again on 1 Dec ~21:28 and this time `/home/claude/words` was gone; rebuilt from the repo.
- **Slurs:** Jay hasn't answered whether slurs stay out. They are being left out for now.
- **Susan Gold has two ids.** The 2023 original (11ea9f05) is separate from the rerelease already done (48fbd98e), so it needs its own pass.
- **Leo Marrs** is still on his original 381 phrases, not redone on the final rule.
- **Riverside working edits** named "TA words pass - speaker read (safe to delete)" are listed in the decisions doc. They are safe to delete once the pass is done.
- **Dallas Fueston Part 2 picks were part auto-filled (2026-12-01).** 69 hand-picked lines, then short pieces pulled automatically from every transcript line to reach 372. Jay hasn't said whether auto-fill is OK; hand-picking continues unless he says otherwise (Part 1 was fully hand-picked).
- **The judgment calls above are unreviewed.** Jay may want any of them reversed.
- **Separate workstream:** Cindy (EP170) and Jason (EP173) are still blocked on Jay. See "TA EP170 Cindy + EP173 Jason - Edit Log".

## The single next step
Pull Sasha Rogers (sasha, bdb52b13, solo Jay) from the seed tab and build it. Then legolvan, hyland, prison, and keep the queue topped up. The decisions doc in the project may lag the working copy (doc_lite.md) by a few rows — sync it.
