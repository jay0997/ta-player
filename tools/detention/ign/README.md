# Detention ignition sprites (img/det_ign_0..6.webp)

The sign layer of the locked Detention open (render_det4.html from DETENTION/_build/TTA_Detention_Build_2026-12-01.tgz), retimed to the WIP clock (T_WRONG 12.957, T_POP 13.652, lonely pulses 15.047/17.624/19.691/22.802), transparent background, camera push-in removed (sign stays put until it falls; the slam kick stays).
1. Copy render_det4_alpha.html + rend_alpha.py into the unpacked build.
2. `python3 rend_alpha.py render_det4_alpha.html range 0 15.4 15 seq` (15 fps).
3. Crop each frame to plate x -71..859, y 90..1080 (930x990: det_off's window, 60 px taller at the top so the hanging sign fits), 330x351 cells, 7x5 per sheet, frames 0-224 (ends at 14.93 s, the darkest frame after the slam).
In player.js: data.json `detOpen: true` = the episode starts with this open, so the sprite plays in sync from 0:00; otherwise it plays from 1.2 s at 4x on first play. Then it crossfades (0.4 s) into det_off + the misfire engine.
