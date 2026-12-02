# TA Lite Player (Archive Pages) — Decisions

Holding player for every old episode on thetragedyacademy.com until that episode is remastered and gets the full Watch/Listen player (see "TA Custom Player - Decisions"). Goes with "TA Home Page - Decisions".

## LIVE (28 Nov 2026, Jay: "love it")
- **Site-wide loader installed** in Podpage → Design → **Advanced Design → Custom Header Code** (field `custom_header_code`; it was empty before):
  ```
  <!-- TA player: lite players on archive episodes + Episodes-page cards. Remove this block to roll back. -->
  <script>window.TA_LITE=true;(function(){var s=document.createElement("script");s.src="https://jay0997.github.io/ta-player/player.js?v="+Date.now();s.defer=true;document.head.appendChild(s);})();</script>
  ```
- **Rollback:** empty that Custom Header Code box and save. Every old page goes back to Podpage's own player.
- **Checked live 28 Nov:** Better Off Bald (52:46) and Kristal Klear (48:55, phone) show the lite player at the top, with Podpage's player and YouTube hidden, the drawer in place and the sidebar trimmed. /episodes/ has 23 lite cards and Bruce's full compact card, with no Podpage players showing. Home page: the hero only (its Recent Episodes cards have no Podpage players, so nothing to convert). Bruce's page: his one full player with 6 lessons, unaffected by the double load (player.js guards against it).
- Pages that already load player.js themselves (Bruce, home) now load it twice; the second copy skips anything already mounted.
- **Intro sync, by luck (Jay, 28 Nov):** the old intro music hits the sign's 7-second light-up on the beats, same as the new open.

## Decided (Jay, 28 Nov 2026)
- **The old episode pages need replacing in bulk** (Jay: "hot garbage"): a lite player plus the same cleanup as Bruce's page, using the generic show cover, until each episode gets its full player.
- **Get rid of the clutter:** the show description sitting above the episode, and the piles of category and other-episode links ("enough to start a farm").
- **Bulk, not by hand:** one site-wide script swaps Podpage's audio player for the lite one on every episode page that doesn't have the full player. One change, and one change to roll back.
- **The Episodes-page mini players go in the same rollout** (Jay: "makes sense right?" — agreed).
- **Rising words in the lite players — yes, in batches after launch (Jay: "love it").** Ship lite now; add the floating words episode by episode through a "words pass". No faking with sentence-level times (the locked rule from Bruce).
- **Check Riverside and Descript for existing transcripts (Jay, 28 Nov)** — done, see below.
- **Batch the words pass newest first (Jay: "run it", 28 Nov).**

## Decided (Jay, 29 Nov 2026): no episode gets skipped
- Jay: "you can still pull phrases and shit from that. just not the actual shit. hannah spanke has some of the best metaphors and delivery ever."
- **Rule now:** every episode gets a words pass, however heavy the topic. Pull the metaphors, the delivery, the humour and the big ideas; leave out the explicit specifics (the graphic details of abuse, sex, drugs, medical claims and private health facts).
- Eric Weiss and Hannah Spanke: both done on this rule (29 Nov).
- **Correction (Jay, 29 Nov: "what is the fucking episode about?"):** the episode's own subject is never cut. If the episode is about the guest's heart condition, cancer, recovery, panic or disability, those lines are the episode and they rise. Only gratuitous graphic detail stays out. Florida Bushman redone the same day (heart, pacemaker, chemo, stroke and the "Fred" origin now in, 344 phrases). Episodes where the old rule cut the subject get redone: Eric Weiss, Jessica Baladad, John Graham, AmiLynne Carroll, Austin Davis, Dr. Samantha Harte, Rachel.
- **Final rule (Jay, 29 Nov: "you are going to find that ALL of them are going to have this. its a show about trauma" … "everything but profanity"):** everything said can rise — trauma, health, addiction, abuse, loss, politics, all of it. **Profanity rises starred** (Jay: "and that can be SH*T") — the builder already stars SH*T, F*CK, B*TCH, A*SHOLE, BULLSH*T. Every earlier pass gets redone on this rule.

## Words pass — progress
| Episode | Riverside episode id | Speakers from | Phrases | Status |
|---|---|---|---|---|
| Leo Marrs | 5828de23… | Riverside | 381 | Live |
| The Lens You Didn't Know You Needed (Julie) | af59370e… | Riverside (93% matched) | 423 | Live — redone 29 Nov on the final rule |
| The Mirror Has an Echo (solo Jay) | 9c01bd0a… | solo — all Jay | 299 | Live — redone 29 Nov on the final rule |
| Better Off Bald (Andrea) | f88d2c2b… | Riverside (96%) | 465 | Live — redone 29 Nov on the final rule |
| Breaking the Chains (Adi) | 3d4b7272… | Riverside (96%) | 524 | Live — redone 29 Nov on the final rule |
| The Reawakening of Rachel | 6ee4ff43… | Riverside (95%) | 662 | Live — redone 29 Nov on the final rule |
| The Blue Collar Mystic (Bootsy) | 1894fb29… | Riverside (94%) | 466 | Live — redone 29 Nov on the final rule |
| Finding Authenticity Through Connection (Alec) | acd61bd9… | Riverside (95%) | 734 | Live — redone 29 Nov on the final rule |
| Jenn's Realignment | 50cce0bf… | Claude, by hand (no Riverside recording) | 488 | Live — redone 29 Nov on the final rule |
| Detention: Sniffies, Stand-Up (Hernando) | ecc6f61b… | Riverside (87%) | 535 | Live — redone 29 Nov on the final rule |
| Detention: Willie Nelson's Braid (Dan) | 116ff6c6… | Riverside (90%) | 595 | Live — redone 29 Nov on the final rule |
| Edison Jakupi | d707bebf… | Claude, by hand (no Riverside recording) | 592 | Live — redone 29 Nov on the final rule |
| Susan Gold (rerelease) | 48fbd98e… | Claude, by hand (Riverside transcript wouldn't load) | 561 | Live — redone 29 Nov on the final rule |
| Dani Meza | 4cf4b7ac… | Riverside | 547 | Live — redone 29 Nov on the final rule |
| Jessica Baladad | 5ee9e10a… | Riverside (97%) | 414 | Live — redone 29 Nov on the final rule |
| Zelda Khan Black | abd2e264… | Riverside (95%) | 472 | Live — redone 29 Nov on the final rule |
| Chuck Duran | 6a184a35… | Riverside (95%) | 485 | Live — redone 29 Nov on the final rule |
| Hakeem Javaid | 21913b5c… | Riverside (94%) | 498 | Live — redone 29 Nov on the final rule |
| Crystal Cassidy | 1f0b96dd… | Riverside (97%) | 407 | Live — redone 29 Nov on the final rule |
| Austin Davis | c48f491d… | Riverside (94%) | 325 | Live — redone 29 Nov on the final rule |
| Steve Young | 2657d119… | Riverside (95%) | 556 | Live — redone 29 Nov on the final rule |
| Dr. Eric Weiss (stem cells) | 84df9c64… | Riverside (94%) | 302 | Live — redone 29 Nov on the final rule |
| Matt Dawson | 19048afa… | Riverside (93%) | 518 | Live — redone 29 Nov on the final rule |
| Jennifer Johnson (nursing) | 497d88b2… | Riverside | 524 | Live — redone 29 Nov on the final rule |
| Dara McKinley | 8dd4adcc… | Riverside + hand turns | 396 | Live — redone 29 Nov on the final rule; Riverside take started ~14:44 in; opening speakers by hand in dara/turns.py |
| Hannah Spanke | f1e5361b… | Riverside (95%, 2025 "Final Video" upload) | 489 | Live — redone 29 Nov on the final rule |
| Shaun Hadsall | 39549716… | Riverside | 371 | Live — redone 29 Nov on the final rule |
| Dr. Samantha Harte | 0a995ec9… | Riverside (97%) | 446 | Live — redone 29 Nov on the final rule |
| John Graham | 8326488d… | Riverside (95%) | 340 | Live — redone 29 Nov on the final rule |
| Krishnni Khanna | 633133e8… | Riverside (92%) | 288 | Live — redone 29 Nov on the final rule |
| AmiLynne Carroll (Babs) | 29572f39… | Riverside (95%) | 395 | Live — redone 29 Nov on the final rule |
| Joy Giovanni (with Gary) | 5a3c378f… | Riverside (95%) | 434 | Live — redone 29 Nov on the final rule; Jay and Gary both blue; legend reads Jay / Joy |
| Marc S. Fussell | dc163e81… | Riverside (97%) | 352 | Live — redone 29 Nov on the final rule; a few short stretches have Jay/Marc colours swapped |
| M. Aurelius Higgs | 3079f808… | Riverside (92%) | 461 | Live — redone 29 Nov on the final rule |
| Florida Bushman (Chris Hunt) | f725899a… | Riverside (92%, 2025 upload) | 351 | Live — redone 29 Nov on the final rule |
| Justin Long | 3724865f… | Riverside | 439 | Live (29 Nov, final rule) |
| Ann Swanson | 6ee8b58b… | Riverside | 323 | Live (29 Nov, final rule) |
| Meg Calvin | c181e3de… | Riverside (94%) | 533 | Live (30 Nov, final rule) |
| Elizabeth Snyder | 2702949b… | Riverside (96%) | 492 | Live (30 Nov, final rule) |
| Jeralyn Glass (with Gary) | 32cb2a5e… | Riverside (95%) | 476 | Live (30 Nov, final rule); Jay and Gary both blue |
| Detention Part II (Andre & Niki) | 077bb0ab… | none — "the room" mode | 374 | Live (30 Nov, final rule): every word in one purple "The room" colour |
| Manny Bains (with Gary) | 30404bd7… | Riverside (94%; "Second Camera" track dropped) | 526 | Live (30 Nov, final rule); Jay and Gary both blue |
| Detention Part 1 (Andre & Niki) | b7960101… | none — "the room" mode | 336 | Live (30 Nov, final rule); checked live: purple, words rising |
| Leslie Draffin | bd8b9ff6… | Riverside (93%) | 638 | Live (30 Nov, final rule) |
| Jisun Sunny Fisher, Ph.D. (with Gary) | 705bb866… | Riverside (94%) | 567 | Live (30 Nov, final rule); Jay and Gary both blue |
| Scott Edwards (with Gary) | 34e7c8ff… | Riverside (82%) + hand fixes | 771 | Live (30 Nov, final rule); Riverside mixed Scott and Gary on one track, a few stretches fixed by hand in scott/turns.py (RANGES) |
| Furkhan Dandia | a74262d5… | Riverside (93%) | 688 | Live (30 Nov, final rule) |
| Stephen V. Stone (with Gary) | 1028dcae… | Riverside (93%) + hand fixes | 747 | Live (30 Nov, final rule); a few Gary stretches recoloured by hand (stephen/turns.py RANGES) |
| Heather Eck | 0c47eaa2… | Riverside (95%) | 733 | Live (30 Nov, final rule) |
| Adam Butler (with Gary) | 8fb8e3ed… | Riverside (72%) + hand fixes | 695 | Live (1 Dec, final rule); Gary's track is named "warning"; a few stretches recoloured by hand (butler/turns.py RANGES) |
| Iden Crockett | 75b01795… | Riverside (94%) | 745 | Live (1 Dec, final rule); the old 1-800-273 crisis line read in the intro is left out (it's now 988) |
| Florida Man on Florida Man (Wayne & Josh) | 3a9ce95a… | none — "the room" mode | 874 | Live (1 Dec, final rule) |
| Matt Zemon (with Gary) | 8e87ce9a… | Riverside (93%) + hand fix | 744 | Live (1 Dec, final rule) |
| Peter Young (with Gary) | d553ad61… | Riverside (92%) | 721 | Live (1 Dec, final rule) |
| Ivan "Flipz" Velez | 1dfddad9… | Riverside (86%) + hand fixes | 773 | Live (1 Dec, final rule); Riverside put Jay's opening on the guest track, recoloured by hand |
| Kelly Baums (with Gary) | 052b65fe… | Riverside (95%) | 692 | Live (1 Dec, final rule) |
| Bonus! Detention: Indie Films (Jonah in studio) — first 2023 | 3695afd8… | Room mode (one shared mic) | 459 | Live (1 Dec, final rule) |
| Kimberly Braun (with Gary) | 2bb9965c… | Hand-marked ranges (no recording found) | 650 | Live (1 Dec, final rule) |
| Angelica Lara (with Gary, Caroline) | 1f24b175… | Hand-marked ranges (Riverside "Studio" track mixed Jay + Angelica) | 1190 | Live (1 Dec, final rule); 98 min |
| Nico Verresen (with Gary) | 30d35cf1… | Riverside (85%) + hand fixes | 687 | Live (1 Dec, final rule) |
| Ryan Deitsch | 60d723cc… | Hand-marked ranges (recording has only Jay's track) | 743 | Live (1 Dec, final rule) |
| Ryan McCarthy (with Gary, Caroline) | 41ec8b04… | Riverside (92%) | 708 | Live (1 Dec, final rule) |
| Kelsey & Aiden pt 2 — "Why Are You Like This?" pod (with Gary, Caroline) | d9a67aaa… | none — "the room" mode (Riverside session covers both parts, only 22% matched) | 401 | Live (1 Dec, final rule) |
| Kelsey & Aiden pt 1 — show and tell (with Gary, Caroline) | aba7af57… | none — "the room" mode (34% matched) | 543 | Live (1 Dec, final rule) |
| Detention: Exploring New Live Formats (Jay & Caroline) | 876e5cc9… | none — "the room" mode | 598 | Live (1 Dec, final rule) |
| Aaron Gold (with Caroline) | fdd1f70d… | Riverside (93%) | 678 | Live (1 Dec, final rule) |
| Billy "The Extractor" Henderson | f2574968… | Hand-marked ranges (no separate-track recording) | 636 | Live (1 Dec, final rule) |
| Dr. Nic Martinez (with Caroline) | a1a80524… | Hand-marked ranges (Nic red; Caroline on the host side) | 682 | Live (1 Dec, final rule) |
| Emma G (with Gary) | 2a187b14… | Riverside (93%) | 621 | Live (1 Dec, final rule) |
| Dr. David Hawkins (with Gary) | e08cde94… | Riverside (83%) + hand fixes | 638 | Live (1 Dec, final rule); two Gary stretches moved back to the host side (hawkins/turns.py RANGES) |
| Jeffrey Heim (SHRKco) | 18991cc7… | Hand-marked ranges (no separate-track recording) | 724 | Live (1 Dec, final rule) |
| Jordan Delagrange (with Gary) | 32a7a0f9… | Riverside (87%) + hand fixes | 724 | Live (1 Dec, final rule); left out his unsourced health claims (SSRI "permanent damage", the 256-year-old herbalist, the "population control" remark) |
| Daniel Maigler (Paws for Patrick) | e1775a8b… | Riverside (71%) + hand fixes | 629 | Live (1 Dec, final rule); many of Jay's stretches had landed on Daniel's track, moved back by hand (maigler/turns.py RANGES) |
| Nico Gutierrez — Code Ninjas (with Gary) | 6766b69b… | Hand-marked ranges (no separate-track recording) | 946 | Live (1 Dec, final rule); 89 min |
| Detention: Tyler Council of The Reel Idiots (with Gary) | 8e8f8ed4… | Room mode (crowded banter, no separate tracks) | 704 | Live (1 Dec, final rule); 82 min; crude bits and rap verse left out |
| Pirate Broadcast — Florida Men on Florida Man crossover (with Gary, Josh & Wayne) | c45ab69b… | Room mode (four voices, no separate tracks) | 645 | Live (1 Dec, final rule); 97 min; race jokes, trunk joke and a Whisper repeat loop left out |
| Kálmán Márton — Rediscovering Identity (with Gary) | aa7b0897… | Hand-marked ranges (no separate-track recording) | 469 | Live (1 Dec, final rule); 77 min |
| J.K. Emezi — Porn Reboot (with Gary) | de92ad81… | Riverside (92%) | 339 | Live (1 Dec, final rule); left out his unsourced claims (the Civil War "addiction" story, porn causing a gender transition) and the crudest banter |
| Clementine Moss — From Bonham to Buddha (with Gary) | c6c3e74f… | Riverside (85%) + hand fixes | 496 | Live (1 Dec, final rule); Gary's stretches that landed on Clem's track moved back by hand (clem/turns.py RANGES) |
| Marc Paisant — Navigating ADHD | 6994cb56… | Riverside (59%) + hand fixes | 466 | Live (1 Dec, final rule); Riverside matched poorly, so many Jay/Marc stretches were recoloured by hand (paisant/turns.py RANGES) |
| Detention: Damien "The Bell" Dibbell — Power Slap (with Gary) | f2c9a169… | Room mode (three voices, audio issues, no separate tracks) | 430 | Live (1 Dec, final rule); 105 min; race jokes, the bathroom/porta-potty bits and the Cancun slap story left out |
| Vin Infante | 5d68a671… | Hand-marked ranges (no separate-track recording) | 431 | Live (1 Dec, final rule) |
| Jon Katz (with Gary) | 357d1b2d… | Hand-marked ranges (no separate-track recording) | 449 | Live (1 Dec, final rule); left out his harsh framings (suicide as "selfish"/"cowardice", "psychotic", "disgusting blob") and the unsourced health statistics; his own story, the fire and the food rescue rise |
| Kristal Klear — Rock Paper Scissors Foundation | 68986bbb… | Hand-marked ranges (no separate-track recording) | 333 | Live (1 Dec, final rule) |
| Dallas Fueston Part 2 (with Gary) | d38f5907… | Hand-marked ranges (no separate-track recording) | 372 | Live (1 Dec, final rule); Jay and Gary both blue, Dallas red; picks part auto-filled (see START HERE) |
| Dallas Fueston Part 1 (with Gary) | 8f06f141… | Hand-marked ranges (no separate-track recording) | 398 | Live (1 Dec, final rule); Jay and Gary both blue, Dallas red; all hand-picked |
| Joseph Grable — Heart of a Fighter, Mind of a Creator | b288d722… | Hand-marked ranges (no separate-track recording) | 774 | Live (1 Dec, final rule); 81 min; his heart surgeries and recovery rise; left out the crack-pipe banter, a "hang myself" joke and the crude "three-year-old" analogy |
| Dr. Hogan Sherrow — Primal Instincts (with Gary) | 57307f5c… | Hand-marked ranges (no separate-track recording) | 690 | Live (1 Dec, final rule); 75 min; Jay and Gary both blue, Hogan red; left out the initiation-rite example, his unsourced claims on gender care for minors and the intersex statistic, and the crude "pansexual" banter; his bonobo, chimp, Masai, bullying and gender-as-social-contract material rises |
| Keli Kane — Overcoming Trauma, New Abilities (with Gary) | 06985207… | Hand-marked ranges (no separate-track recording) | 621 | Live (1 Dec, final rule); 63 min; her TBI, PTSD, medications, parents' deaths and recovery rise; left out Gary's heroin "nodding out" tangent and the "head cave in" fight joke |
| Sasha Rogers — Self-Discovery, Parenting a Child with Autism | bdb52b13… | Hand-marked ranges (no separate-track recording) | 587 | Live (1 Dec, final rule); 56 min; left out the barbershop "wife in the trunk" joke |
| Joe Legolvan — The Path to Overcoming Tragedy (with Gary) | 6880c6f4… | Hand-marked ranges (no separate-track recording) | 622 | Live (1 Dec, final rule); 58 min; his sister's suicide and the Denver jail counseling rise; left out the trap-house and "stab someone to go back" bits and the "white trash express" and octopus-legs jokes |

- **Phrase spacing rule (28 Nov):** phrases at least 2.5 s apart (the builder drops the later one), so two never stack. Median gap about 5–6 s, same feel as Leo.
- **Riverside working edits Claude created** to read speaker-tagged transcripts (those sessions had no usable full-length edit). Titled "TA words pass - speaker read (safe to delete)". They change nothing published and are **safe to delete** once the words pass is done: Andrea `6b0b87bff48770fbcf0272cf`, Adi `6b0b87bff48770fbcf0272d1`, Rachel `6b0b87c079e336e32947fb76`, Alec `6b0b8f252a49eb6f8cf0c850`, Bootsy `6b0b8f2df48770fbcf02835c`, Hernando `6b0b92940b88752072259da8`, Dan `6b0b929d566b2c606f110c6d`, Susan `6b0b9a130b8875207225aab7`, Dani `6b0b9a140b8875207225aab9`, Jessica `6b0b9a1479e336e329481fd3`, Zelda `6b0b9a1579e336e329481fd6`, Chuck `6b0b9f2b0b8875207225b353`, Hakeem `6b0b9f2c566b2c606f112373`, Crystal `6b0ba0fa79e336e329482b7f`, Steve `6b0ba0fb79e336e329482b83`, Austin `6b0ba12279e336e329482bce`, Eric `6b0baa7e4b1decca6577caeb`, Matt `6b0baa7e566b2c606f11360a`, Jennifer Johnson `6b0baa7f79e336e32948390d`, Dara `6b0baa7f5831d6a06fd9cca3`, Shaun `6b0bb2f1f48770fbcf02c1c2`, Samantha `6b0bb2f20b8875207225d49a`, John Graham `6b0bb2f279e336e329484866`, Krishnni `6b0bb882f48770fbcf02c9ab`, AmiLynne `6b0bb8875831d6a06fd9e510`, Joy `6b0bba2cf48770fbcf02cbde`, Marc `6b0bba2d5831d6a06fd9e6a2`, Higgs `6b0bba2d0b8875207225de75`, Hannah `6b0c65107ea0f30d71f48ba7`, Bushman `6b0c66ebd54df6a5be704e61`, Justin Long `6b0c66eb3f685bd983b613e4`, Ann Swanson `6b0c66ec0069a8ee6b067515`, Meg Calvin `6b0c66edd54df6a5be704e77`, Elizabeth Snyder `6b0ca30dd54df6a5be70e744`, Jeralyn Glass `6b0ca30d5743bce9e9c40af0`, Manny Bains `6b0ca30ed54df6a5be70e746`, Leslie Draffin `6b0df981ac1fdc6b30a206e8`, Jisun Fisher `6b0df982c13f301eb0e4a07a`, Scott Edwards `6b0df9832730f3397f167514`, Furkhan Dandia `6b0dff4752bc88d0ecd7127a`, Stephen V. Stone `6b0dff48f2221dafb5bb43b4`, Heather Eck `6b0dff4fac1fdc6b30a218ec`, Adam Butler `6b0e0564f2221dafb5bb567f`, Iden Crockett `6b0e05642730f3397f169949`, Matt Zemon `6b0e0565ac1fdc6b30a22aab`, Peter Young `6b0e0566ac1fdc6b30a22ab2`, Ivan Flipz Velez `6b0e0566c13f301eb0e4c2a3`, Kelly Baums `6b0e05672730f3397f169955`, Nico `6b0f3a91e2bdca9712968c90`, Ryan McCarthy `6b0f3a9280c8116a3f705e66`, Kelsy `6b0f3a93fb37029b787d8810`, Aaron `6b0f3a94fb37029b787d8819`, Angelica `6b0f3a94e2bdca9712968cad`, Emma G `6b0f3ae480c8116a3f705fad`, David Hawkins `6b0f3ae5be97ec7d7135401f`, Jordan Delagrange `6b0f3ae5166a309705d11bdb`, Daniel Maigler `6b0f3ae6fb37029b787d8948`, J.K. Emezi `6b0f4c2980c8116a3f709710`, Clementine Moss `6b0f4c29fb37029b787dc023`, Marc Paisant `6b0f4c2a166a309705d15269`.
- **What's left out of the phrases (superseded 29 Nov by the correction above — the episode's subject always stays in):** gratuitous graphic detail, slurs, and side-topic politics. Earlier passes also cut private medical and family health details, substance and arrest specifics, suicide, abuse and violence — that over-cut the episodes whose subject those were. Guests' own published stories (Andrea's sister, Rachel's CCI advocacy, Adi's and Jenn's recovery, Jessica's breast-cancer advocacy) appear only at the level they told them, without the clinical or legal detail. Episodes heavy in those topics end up with fewer phrases (Austin 288, Jessica 358).
- **Duplicate episodes in Riverside:** some shows were posted twice (e.g. Dani Meza and Jessica Baladad each have two ids). The words pass is built for the id the page uses; a twin with a different audio length needs its own pass. Jessica's twin `8a12e038` is the same length (3242 s), so her data can be copied to it if a page uses that id.

- **Redo on the final rule — done 29 Nov:** every published episode was re-picked so its own subject, the heavy stories and the swearing (starred) rise. Method: a scan of each transcript for uncovered heavy-topic and profanity lines plus every gap longer than ~25 s without a phrase. Slurs are the one thing still left out (Hernando's episode discusses the F-slur; the discussion rises, the word itself doesn't).
- **Browser queue code now lives in the repo** (`tools/queue.js`; it was only pasted into the page before and was lost when the pane closed). Load it into words.html, push `[id, mp3]` pairs onto `TA.queue`, run `TA.runQueue()`. EQ uses gamma 1.7 to match the earlier level. **The Browser pane must be showing on the Mac** — hidden, the page is throttled and Whisper crawls.

- **Fixing wrong-track stretches (30 Nov):** when Riverside puts one person's words on another track, `turns.py` can carry `RANGES = [(startSec, endSec, 'J'|'G')]` to recolour just those stretches (first used on Scott Edwards).

- **"The room" mode (Jay, 30 Nov: "maybe a group set of words showing the room is talking"):** for episodes with no speaker data and several voices talking over each other, every word is one speaker, "The room", in purple (blue + red mixed). data.json carries `room: true` and speakers `["The room","The room"]`; player.js then shows a single "● The room" legend and hides the guest meter. Only on full episode pages, not the Episodes-page cards. First use: Detention Part II (checked live 30 Nov: purple EQ, words rising, legend reads The room).

## Words pass — method (proven on Leo Marrs, 28 Nov)
- **Leo's page has real rising words, the real EQ and the sign's tracers on the real rhythm**, with Jay in blue above the line and Leo in red below; legend "Jay / Leo".
- **How it's done:**
  1. **Word timings: Whisper in the browser.** Neither Claude's workspace nor the Mac sandbox can download Riverside media (blocked), but the built-in browser can read the published audio (hosting-media.riverside.com allows it) and load models. `https://jay0997.github.io/ta-player/tools/words.html` runs Whisper (`onnx-community/whisper-small.en_timestamped`, WebGPU): about 6–12 minutes per episode. A queue runs episodes back to back.
  2. **Who's speaking: Riverside's separate-track transcript**, aligned word by word onto the Whisper words (87–97% matched; the rest take their neighbour's speaker). No Riverside recording → Claude reads the transcript and marks the speaker turns by hand (`turns.py`, switch points in seconds). Automatic voice-splitting of the mixed audio failed: it's dual mono and the voice models mixed them up.
  3. **Phrases hand-picked by Claude:** the speaker's exact words, swears starred, at least 2.5 s apart.
  4. **EQ** built in the browser from the published audio: 20 bands × 15 fps, split to host/guest by who is talking (same format as Bruce's `eq.bin`).
- **Files:** `archive/<Riverside episode id>/data.json` + `eq.bin` in the ta-player repo. The lite player reads the episode id out of the page's Riverside audio link and loads these if they exist; if not, it falls back to the stand-in rhythm. Picks, turns, builder and speaker-alignment scripts in `tools/archive/` (grab.sh and publish.sh added there 1 Dec after a workspace reset).
- **Known gaps:** Whisper skips a few short stretches (Leo: about 14:37–15:03 and 26:04–26:16), so no words rise there. Phrases containing a "%" sign don't match (Whisper splits it into its own token) — leave the "%" bit out of the pick.

## Existing transcripts (checked 28 Nov)
- **Riverside — the main source.** 282 recordings in the studio. Episodes recorded in Riverside have separate tracks and a transcript tagged by speaker. Riverside's raw recordings run longer than the published edits (cuts, intro), which is why the speakers are aligned by the words, not by time.
- **Descript — text only, no speakers, for the older episodes.** Projects like "01–27 – <guest>" hold a single mixed-down file, so the transcripts have sentence-level times and no speaker names.
- **Batch rule:** Riverside recording exists → speakers from Riverside (fast, exact). No Riverside recording → Claude reads and marks speakers from the transcript (slower, a few % off).

## What the lite player is (built 28 Nov, in player.js)
- Living sign as the hero: starts dark, plays the real intro light-up on play, stays lit; tracers pulse while it plays (stand-in rhythm until the episode has its words pass).
- "FROM THE ARCHIVE" + the episode's date, the title (split at the colon into title / subtitle), and a two-sentence blurb from the opening of the show notes.
- Controls (speed, −15, play, +15) and the neon timeline. Plays the episode's own Riverside audio.
- With a words pass: EQ, rising words, synapses and the Jay/guest legend appear. Never in lite: Watch/Listen switch, lessons, transcript, share, small cover.
- Podpage's own audio player and its YouTube embed are hidden; Podpage's notes, takeaways and tabs fold into the "EPISODE NOTES & FULL TEXT" drawer.
- Page cleanup (same rules as Bruce's page): nothing above the player but the site menu, full width, sidebar under the episode trimmed to email signup, Browse by category and Ko-fi. Platform badges and the episode's topic tags stay under the player.

## Episodes-page cards
- Each old episode's card on a Podpage episode list gets the compact mini player (same as Bruce's card): the sign as the artwork, date, title + subtitle, controls, timeline, "Open the full episode page →". No Watch pill (audio only for now).
- Podpage's own card player is hidden; its audio link feeds ours. Cards that already carry the full player (Bruce) are skipped.
- Each card only fetches its audio details when it scrolls into view (within 300 px). Until then the card shows "▶ <title>".

## How it switches on
- **Switch:** the lite players only run when the page sets `window.TA_LITE = true` before player.js runs (the site-wide loader does this). For testing without it, add `?talite=1` to a page URL.
- player.js then: (1) converts every old episode card on a list page, (2) on an episode page (`.post-content`) with Podpage's audio player and no full player, builds the lite player. Pages with the full player (Bruce) are untouched.
- Note (28 Nov): for about two minutes before the switch was added, the card conversion was live on pages that already loaded player.js (Episodes list, home page).

## Podpage direct access (1 Dec 2026)
- Podpage is now connected to Claude directly (owner access, slug `the-tragedy-academy`): episodes, site settings, pages, guests, categories, redirects and more can be read and changed without the dashboard.
- **Time zone set to America/New_York** (was America/Los_Angeles) — Jay: "both".
- **Sidebar trimmed at the source, site-wide:** only Join the Email List, Browse episodes by category and Support On (Ko-fi) stay on. Turned off: episode sponsors, player links, featured episodes, custom content, related episodes by category, recent episodes, the per-category episode lists. Checked live on Heather Eck's page. To roll back, switch those sections back on in sidebar settings. player.js still hides the same blocks, so the two agree.

## Notes
- Old episode pages also carry a YouTube video. A Watch mode for archive pages could use it later.
- Riverside's tracked audio links (api.riverside.com, which count plays) don't allow live audio analysis, so the EQ comes from the words pass.

## Next
- Live on the final rule: every episode above except Leo Marrs (still his original 381). **2024 is finished (1 Dec).** Room mode is now a script: `python3 room.py <slug>` after the build (room.py isn't in the repo yet — see START HERE).
- Any future episode with no speaker data and a crowded room uses "the room" mode.
- 2023 started 1 Dec, same method, newest first (audio versions only).
- Episodes with no separate-track Riverside recording get speaker colours from hand-marked stretches: turns.py `RANGES=[(startSec,endSec,'G')]` with no rv.json. ep.py now honours RANGES on that path too (fixed 1 Dec); re-run `prep` before `build` after changing turns.py.
