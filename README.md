# HOLLOW BELL — Official Live-Ops Repository
**FamBam Studios** | 2D Hardcore ARPG Roguelite (Brotato × Vampire Survivors × Diablo)
**World Setting:** Lantern Hollow | **Release Target:** Free Public Alpha (Web PWA + Google Play TWA)

## Included in This Official Drag-and-Drop Pack
- `index.html` — Complete 20-Wave Hardcore HTML5 Canvas engine wired to fetch `live_patch.json`, load HD `sprites/`, and register `sw.js`.
- `live_patch.json` — Single source of truth for economy caps, Wave 1–20 scaling, Bell Toll I–V multipliers, non-overlapping Martial × Ki disciplines, and 6 permanent Diablo Boss Relics.
- `sprites/` — High-resolution 90s cel-shaded assets (`logo_fambam_vegas.png`, `hero_raccoon.png`, `hero_ult.png`, `enemy_hyena.png`, `boss_raven.png`).
- `manifest.json` & `sw.js` — Mobile fullscreen PWA & Google Play TWA offline shell.
- `scripts/fambam_patch_bot.py` & `.github/workflows/fambam-liveops.yml` — Automated Gemini API Live-Ops Pull Request bot triggered by edits to `PLAYTEST_NOTES.md`.
- `PLAYTEST_NOTES.md` — Director playtest queue (edit on your phone to trigger automated balance PRs).
- `DEPLOY_GUIDE.md` — 5-minute GitHub + Cloudflare Pages setup instructions.

## Quick Deploy
See `DEPLOY_GUIDE.md` — drag and drop all files and folders from this pack straight into a GitHub repo named `hollow-bell`, connect Cloudflare Pages, and go live in ~30 seconds.
