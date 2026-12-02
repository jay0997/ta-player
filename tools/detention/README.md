# Detention sign assets (img/det_off.webp, img/det_fx.webp, DET in player.js)

Baked from the Detention open build on Drive (DETENTION/_build/TTA_Detention_Build_2026-12-01.tgz).
1. Unpack the build. Make bake_det.html = render_det3.html with bake_addon.js pasted in before the closing </script>.
2. `python3 bake_det.py` → bake/off.png (the dead sign hanging at the slam angle + cord + shadow) and bake/tile_*.png (lit flicker sections per side and ignition wave, cups per side, lettering panel).
3. `python3 pack_det.py` → img/det_off.webp, img/det_fx.webp and det_fx.json (paste into `var DET` in player.js with the cut table from player_paths_det.json and the break ends).
