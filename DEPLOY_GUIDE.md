# HOLLOW BELL — Official GitHub + Cloudflare Pages Live-Ops Guide

Everything is already wired and **100% drag-and-drop ready** (`index.html`, `live_patch.json`, `manifest.json`, `sw.js`, `sprites/`, `scripts/`, and `.github/workflows/`).

## 1. Put Your Game Live on PC (5 Minutes, Free)
1. Unzip `HOLLOW_BELL_OFFICIAL_LIVEOPS_PACK_v1.0.zip` into a folder on your PC.
2. Go to [github.com](https://github.com) and create a new repository named `hollow-bell` (Public or Private).
3. Click **uploading an existing file**, select **ALL files and folders** inside the unzipped folder (including `index.html`, `live_patch.json`, `sprites/`, `scripts/`, and `.github/`), drag them into GitHub, and click **Commit changes**.
4. Go to [dash.cloudflare.com](https://dash.cloudflare.com) -> **Workers & Pages** -> **Create** -> **Pages** -> **Connect to Git** -> select `hollow-bell`.
5. Leave **Build command** blank, set **Build output directory** to `/`, and click **Save and Deploy**.
6. Your live HTTPS game URL (`hollow-bell.pages.dev`) goes live in ~30 seconds! Open it on your phone or tablet and tap **Add to Home screen** for fullscreen app play.

## 2. Connect the Automated Gemini Live-Ops Patch Bot (Free Tier)
1. Grab a free Gemini API key at [aistudio.google.com](https://aistudio.google.com).
2. In your GitHub repo, open **Settings -> Secrets and variables -> Actions -> New repository secret**:
   - Name: `GEMINI_API_KEY` | Value: your Gemini API key
   - *(Optional)* Name: `CANON_DOC_TXT_URL` | Value: `https://docs.google.com/document/d/<DOC_ID>/export?format=txt`
3. From your phone (GitHub app), edit `PLAYTEST_NOTES.md` and save. GitHub Actions automatically runs `scripts/fambam_patch_bot.py`, validates hardcore bounds + canon rules, and opens a **Pull Request** updating `live_patch.json`.
4. Tap **Merge** on your phone to sign off—Cloudflare Pages deploys your balance patch globally in ~30 seconds.

## 3. Drop-In HD Sprite Upgrades (Zero Code Changes)
`index.html` already checks `sprites/` automatically. Dropping any of these future PNGs into `sprites/` activates them instantly:
- `sprites/hero_pitbull.png`
- `sprites/hero_crypto.png`
- `sprites/hero_tabby.png`
- `sprites/hero_capybara.png`

## 4. Google Play Store Release (TWA)
When you're ready for Google Play, paste your `hollow-bell.pages.dev` URL into [PWABuilder.com](https://www.pwabuilder.com) on PC to export a signed Android `.aab` bundle. Future `live_patch.json` merges update Play Store players automatically without waiting on store review.
