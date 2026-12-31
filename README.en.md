# Steam Achievement WoW Customizer

**Steam 成就魔兽定制版** — [简体中文](README.md) | **English**

![License](https://img.shields.io/badge/license-BSD--3--Clause-blue)
![Platform](https://img.shields.io/badge/platform-Decky%20Loader-1a9fff)
![Version](https://img.shields.io/badge/version-1.0.0-blueviolet)
![Price](https://img.shields.io/badge/price-free%20%C2%B7%20non--commercial-brightgreen)

A **Decky Loader** plugin for the **Steam Deck** that replaces Steam's native achievement notifications with a 1:1 recreation of the *World of Warcraft* (retail) achievement toast. The in-plugin UI is fully localized to Simplified Chinese and works out of the box.

> Note: this English README mirrors the Chinese [README.md](README.md), which is the primary document. The plugin's settings panel, preset names and status strings are in Chinese only (the in-game toast text is Chinese too); the screenshots below show that UI.

## Screenshots

![WoW achievement toasts: unlocked / progress / long title / shine sweep peak](docs/preview.png)

*Achievement toasts rendered offline from the real patched plugin code (2x): top-left regular unlock · top-right progress bar + shine sweep at peak · bottom-left long English title · bottom-right rare achievement*

![Localized settings panel: Preview / Test Toasts / Sound / Theme / Colors / Style / Effects / Position & Timing / Reset](docs/panel.png)

*Settings panel (offline Decky panel mock-up): Preview, Test Toasts, Sound, Theme, Colors, Style, Effects, Position & Timing, Reset — all localized*

---

## ⚠️ Important notices (please read first)

### 1. Scope: a Decky Loader plugin only

- This is a **Decky Loader plugin** (`api_version` 2 in `plugin.json`) for Steam Deck / SteamOS in Steam Gaming Mode. It **must be loaded through Decky Loader** (sidebar → plugin store, or Developer mode → install from ZIP).
- It is **not** a standalone application and cannot run on its own. It does not support desktop Steam on Windows, the Steam mobile app or any other platform.
- After installation it appears in Decky's sidebar and Quick Access panel as **「成就定制器」** ("Achievement Customizer"). The project/repository itself is called **Steam 成就魔兽定制版** ("Steam Achievement WoW Customizer").

### 2. Non-commercial and free — do not charge for it

- This project (source code, build scripts, prebuilt ZIP, preview images and docs) is **completely free** and **must not be used commercially**.
- Nobody may use it for: **paid sales, paywalled downloads, paid installation / remote setup services, members-only or donation-gated downloads, bundles, paid courses, or reselling the prebuilt package**.
- If you paid for it, someone is violating the license and reselling it; ask for a refund. Neither this project nor the upstream author is responsible for such transactions.
- Sharing the repository link is welcome. Keep the original author's attribution and this notice, and do not re-brand the embedded Blizzard textures or the prebuilt package as your own — especially not for money.

### 3. Forked from an open-source project

| | |
|---|---|
| **Upstream project** | [AG69075/SteamOS-plugin-achievements-customizer](https://github.com/AG69075/SteamOS-plugin-achievements-customizer) |
| **Upstream version** | v1.4.2 (commit `ec64c63`, release 1.4.2) |
| **This project's version** | v1.0.0 — an independent version number maintained by this repository, unrelated to the upstream versioning (first public release) |
| **Upstream author** | bloodshine |
| **Upstream license** | BSD-3-Clause; original copyright by bloodshine and Steam Deck Homebrew (see [LICENSE](LICENSE)) |
| **What this fork adds** | The 1:1 WoW (retail) achievement-toast preset and default theme, full Simplified Chinese localization, the build script `build_wow.py`, the localization table `localize_zh.py`, the offline render test `test_bundle.js`, screenshots and documentation |
| **License of this project** | Also BSD-3-Clause. Copyright of the modifications belongs to this repository's maintainer. The pristine upstream code is kept unmodified in `release/Achievement Customizer/` |

> This repository is **not** the upstream repository and the upstream author may not know about or endorse these changes. Report upstream bugs upstream; report bugs in this fork here.

### 4. Not affiliated with Blizzard Entertainment, Valve or Decky

- *World of Warcraft*, its art assets and UI text are the property of **Blizzard Entertainment**. This plugin is a fan-made Steam Deck theme: it is **not a Blizzard product and is neither endorsed nor licensed by Blizzard**.
- The frame, icon frame, shield, glow and shine textures embedded in the theme come from the retail *World of Warcraft* client's achievement-toast atlas (`achievementtoast`, FileDataID 4035524). Layout and animation timings follow Blizzard's UI source code. They are included **for personal, non-commercial use only**; no commercial use is permitted, and they will be removed from this project if the rights holder asks.
- This plugin is not an official Valve or Decky Loader feature. Replacing the native Steam notification is an unofficial modification and may break after a Steam client update.
- This project contains **no game cracking, modification or bypassing**: it does not read game memory and only draws a toast from the achievement data Steam already provides (title, icon, global unlock percentage).

### 5. Provided "as is"

The software is provided "as is", without warranty of any kind, express or implied, including but not limited to merchantability and fitness for a particular purpose (see LICENSE). Install and use it at your own risk.

---

## Features

- **1:1 WoW retail achievement toast (default theme)**
  - The full 310×101 retail background texture as the card: thin silver-grey border, open filigree gold vines at the corners, translucent warm interior.
  - 52×52 achievement icon plus the official 74×74 icon frame drawn above it (matching the in-game OVERLAY layer).
  - Eyebrow label 「获得成就 / 成就进度」 ("Achievement unlocked / Achievement progress") and the achievement name in KaiTi (Chinese brush/serif-style) font, centered, up to two lines with overflow clipped at the bottom (official `maxLines=2`).
  - The gold-winged shield on the right shows the achievement's **global unlock percentage** (two significant digits, e.g. `10`, `4.7`).
  - A central glow flash and a diagonal shine sweeping left → right use the official timings (0.76 s / 0.85 s / 240 px).
  - Progress achievements automatically switch to a smaller title + gold progress bar + counter; achievements without an icon fall back to a dark tile with a gold medal glyph.
  - Scales automatically for Steam's regular notification window (90 px tall, scale 0.89) and compact window (80 px tall, scale 0.79).
- **Fully localized Chinese UI**: Decky sidebar/panel title, section titles, every control and dropdown option, sample achievements and the sound debug status line are translated. Internal stored setting keys keep their old English values, so existing settings upgrade losslessly.
- **All upstream features kept**: presets (Gold, Midnight, Sky Day, Sky Night, Pixel Day/Night, Cherry Blossom, Halloween, Custom), icon shape & border, toast shape, banner style (gradient / solid / glass), 8 entrance animations (unfold, drop, slide, pop, bounce, fade, flip, retro 16-bit), decorations, shine & glow controls, rarity effects, 9 toast positions, display duration, 5 sounds with volume, test toasts and reset-to-default.
- **Verifiable offline**: `test_bundle.js` runs the real plugin component in Node to render 5 achievement states, compact mode and the localized panel, and writes HTML you can screenshot in a browser.

## Installation (Steam Deck)

1. Download `achievement-customizer-wow.zip` from `dist/` in this repository, or from the [Releases](https://github.com/jmac1990cn/Steam-Achievement-WoW/releases/latest) page (or `git clone` and run `python build_wow.py` yourself).
2. Copy the zip into the Deck's `Downloads` folder.
3. Steam button → **Decky** → gear (settings) → General → enable **Developer Mode** → Decky settings → **Developer** → **Install Plugin from ZIP File**, then pick the zip.
4. If you already have an older version or the upstream plugin: **uninstall it in Decky first, then install this zip** (plugin settings are stored per plugin folder and survive uninstalling).
5. **Disable or uninstall other achievement popup plugins** such as Finally Achievement Plugin to avoid duplicate popups.
6. Open **Steam button → Settings → Notifications → "When I unlock an achievement"** and make sure "Show notification" and "Play sound" are enabled. The plugin takes over *the place* where Steam shows its native notification, so Steam's own achievement notifications must stay on.
7. Unlock an achievement in a game to test, or use "Test Toasts" at the bottom of the panel.

## Usage

- Steam button → Decky → **成就定制器** to open the panel.
- "Preview" at the top shows the current theme live. "Test Toasts" sends four sample notifications through Steam's own notification system (achievement / rare / ultra rare / progress).
- `WoW (魔兽风)` in the **Theme** dropdown is the default preset. Pick another preset to change the look, and switch back to `WoW (魔兽风)` or press Reset to Default at any time.
- Editing colors while the WoW preset is active keeps it active instead of jumping to "Custom".
- Options such as display duration apply to all presets. The whole panel is in Chinese.
- Sounds include Steam default, chime, sparkle and Xbox rare achievement, with a debug line 「音频：上下文 … · 最近播放：…」 (Audio: context … · Last played: …).

## Notes

- **Do not update this plugin by URL.** Decky's "Update" / reinstalling from the repository URL would restore the upstream original or overwrite the modifications. When upstream releases a new version, the theme changes need to be re-applied (see "Build from source").
- The WoW theme textures are inlined into the CSS inside `dist/index.js`; nothing is loaded from the network at install time. **After switching "Preset" to another theme, the toast is no longer the WoW style** — remember to switch back.
- The theme repaints Steam's notification window. If a major Steam client update changes the notification DOM, `wow/wow.css` may need adjustment.
- The panel preview sample is always 「声名远扬 / 10」 ("Famous / 10") so the shield digits can be checked.
- `docs/preview.png` is rendered offline from the real patched plugin code; actual pixels on screen vary with the game background and display scaling.
- Found a bug or want to tweak the look? Open an issue. To restyle, edit `wow/wow.css` and run `python build_wow.py` again.

## Repository layout

```
.
├─ dist/
│  └─ achievement-customizer-wow.zip   # Ready-to-install plugin package (textures inlined)
├─ release/
│  └─ Achievement Customizer/          # Pristine upstream v1.4.2 (unmodified, build input)
├─ wow/
│  ├─ wow.css                          # WoW theme stylesheet (__ART:name__ tokens inlined as base64 PNG by the build script)
│  ├─ art/                             # wow-glow.png / wow-shine.png (glow & shine, converted to white-with-alpha)
│  │                                   # plus the self-drawn SVG fallback art from v1–v3
│  ├─ gen_art.py                       # Generator for the early self-drawn SVGs (fallback, unused by the current build)
│  ├─ make_glow_alpha.py               # Converts additive glow textures into white-with-alpha PNGs
│  └─ original/
│     ├─ SOURCES.md                    # Where the art comes from: atlas coordinates, official layout and timings
│     └─ retail/                       # Unmodified crops of the retail achievementtoast atlas (frame/iconframe/shield/glow)
├─ docs/
│  ├─ preview.png                      # Toast preview image (offline render, 2x)
│  ├─ panel.png                        # Localized settings panel screenshot (Decky panel mock-up)
│  └─ 魔兽风主题说明.md                 # Detailed theme notes (Chinese): sources, changes, reproduction steps
├─ build_wow.py                        # Patch the bundle + inline textures + apply localization + zip
├─ localize_zh.py                      # Chinese string replacement table (each entry asserts its match count)
├─ test_bundle.js                      # Offline test: renders toasts and the localized panel with the real component
└─ LICENSE                             # BSD-3-Clause (upstream copyright notice)
```

`build/`, `wow/rendered*.html` and `wow/showcase.html` are build/test artifacts and are listed in `.gitignore`.

## Build from source

Requirements: Python 3.9+ (with `Pillow`, only needed to regenerate the glow textures) and Node.js 18+ (only for the test).

```bash
# 1. Rebuild (produces build/ and dist/achievement-customizer-wow.zip)
python build_wow.py

# 2. Syntax check + offline render test (writes wow/rendered.html etc. for the browser)
node --check "build/Achievement Customizer/dist/index.js"
node test_bundle.js

# 3. (Optional) Regenerate the glow / shine textures
python wow/make_glow_alpha.py
```

What the build script does (all steps are exact string replacements that fail loudly if a match is missing, so nothing is silently skipped):

0. Copies `release/Achievement Customizer/` to `build/Achievement Customizer/`.
1. Stamps the built `package.json` with version `1.0.0` (the `VERSION` constant) and replaces description, repository links and keywords with this fork's metadata (the upstream `package.json` in `release/` stays at 1.4.2).
2. Registers the `wow` preset, its dropdown entry, the `WOW_CSS` stylesheet, the `WOW_PREVIEW` sample, the glow/shine layer `ac-wow-fx` and the 「获得成就 / 成就进度」 eyebrow label in the bundled `dist/index.js`.
3. Replaces `__ART:frame__` etc. in `wow/wow.css` with base64 data URIs of the PNGs under `wow/`.
4. Makes the WoW preset the out-of-the-box default in the bundle and in `main.py`.
5. Localizes panel strings, dropdown options, sample achievements and the sound status line via `localize_zh.py`, and updates the name/description in `plugin.json`.
6. Repackages everything as `dist/achievement-customizer-wow.zip` using Decky's release layout.

> After rebuilding, remember to commit the refreshed `dist/achievement-customizer-wow.zip`.

## Credits and asset sources

| Source | Used for | Notes |
|---|---|---|
| [AG69075/SteamOS-plugin-achievements-customizer](https://github.com/AG69075/SteamOS-plugin-achievements-customizer) by bloodshine | The whole plugin foundation: notification takeover, settings panel, multi-theme and animation framework | BSD-3-Clause; upstream of this fork |
| Retail *World of Warcraft* client atlas `achievementtoast` (FileDataID 4035524) | Frame, icon frame, shield, glow and shine textures | © Blizzard Entertainment; personal use only, no commercial use |
| [Gethe/wow-ui-source](https://github.com/Gethe/wow-ui-source) (`live` branch) | Sizes, anchors and animation durations from `AlertFrameSystems.lua/.xml`; font definitions | Layout reference only, no code included |
| Self-drawn SVGs (`wow/art/*.svg`, `wow/gen_art.py`) | Corner brackets, clasps and crest shield from v1–v3 (fallback) | Drawn for this project, released under BSD-3-Clause |

Detailed coordinates and parameters: [`wow/original/SOURCES.md`](wow/original/SOURCES.md) and [`docs/魔兽风主题说明.md`](docs/魔兽风主题说明.md) (Chinese).

## Changelog

- **v1.0.0 (current; theme iteration 4 / v4)**
  - Theme switched to a 1:1 recreation of the retail *World of Warcraft* toast: 310×101 card assembled from the retail atlas, official art for icon frame, shield, glow and shine; KaiTi typography, two-line clip, shield digits anchored per the official points layout.
  - Full Simplified Chinese localization (panel title, sections, controls, options, sample achievements, sound status line); the plugin shows up in Decky as 「成就定制器」.
  - Added `localize_zh.py`, the panel smoke test in `test_bundle.js`, docs and screenshots, and this English README.
  - Plugin version is now an independent `1.0.0` (upstream stays at `1.4.2`).
- **Theme v3 and earlier**: self-drawn bronze/gold frame with LS: Toasts vine corners (no longer used).

## License

BSD-3-Clause, see [LICENSE](LICENSE). When using, modifying or redistributing, keep the upstream copyright notice and disclaimer, and keep this project's non-commercial notice. **This project and its derivatives must never be charged for.**
