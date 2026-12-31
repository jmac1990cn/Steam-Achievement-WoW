"""Build Steam 成就魔兽定制版 from the pristine upstream release.

Usage: python build_wow.py
Reads:  release/Achievement Customizer/  (pristine upstream 1.4.2 release, unmodified)
        wow/wow.css                      (theme stylesheet, __ART:name__ placeholders)
        localize_zh.py                   (Chinese localization table)
Writes: build/Achievement Customizer/     (patched plugin, git-ignored)
        dist/achievement-customizer-wow.zip  (Decky-installable package)
"""
import pathlib
import shutil
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / "release" / "Achievement Customizer"
BUILD = ROOT / "build" / "Achievement Customizer"
DIST = ROOT / "dist"

VERSION = "1.0.0"
REPO_URL = "https://github.com/jmac1990cn/Steam-Achievement-WoW"
# package.json of the built plugin (Decky shows this version in the panel).
PACKAGE_PATCH = {
    "version": VERSION,
    "description": (
        "Steam 成就魔兽定制版 — Decky Loader plugin that turns Steam achievement "
        "notifications into a 1:1 World of Warcraft (retail) achievement toast, "
        "with a fully localized Chinese UI. Non-commercial, free of charge. "
        "Fork of AG69075/SteamOS-plugin-achievements-customizer."
    ),
    "homepage": REPO_URL + "#readme",
    "repository": {"type": "git", "url": "git+" + REPO_URL + ".git"},
    "bugs": {"url": REPO_URL + "/issues"},
}

# Art inlined into wow.css, keyed by __ART:name__; paths are relative to wow/.
# PNGs are the retail achievement-toast atlas regions (fdid 4035524, see
# wow/original/SOURCES.md); glow/shine are white-with-alpha conversions of the
# additive originals (wow/make_glow_alpha.py).
ART_FILES = {
    "frame": "original/retail/modern-alert-background.png",
    "iconframe": "original/retail/modern-iconframe.png",
    "shield": "original/retail/modern-shield-2.png",
    "glow": "art/wow-glow.png",
    "shine": "art/wow-shine.png",
}


def inline_art(css):
    """Swap __ART:name__ tokens for base64 data URIs of wow/art/*.svg."""
    import base64
    import re

    for name, filename in ART_FILES.items():
        path = ROOT / "wow" / filename
        if filename.endswith(".svg"):
            raw = path.read_text(encoding="utf-8")
            compact = re.sub(r"\s+", " ", raw).replace("> <", "><").strip()
            mime, payload = "image/svg+xml", compact.encode("utf-8")
        else:
            mime, payload = "image/png", path.read_bytes()
        uri = f"data:{mime};base64," + base64.b64encode(payload).decode("ascii")
        token = f"__ART:{name}__"
        if token not in css:
            raise SystemExit(f"art token missing in wow.css: {token}")
        css = css.replace(token, uri)
    if "__ART:" in css:
        raise SystemExit("unresolved __ART token left in wow.css")
    return css


WOW_CSS = inline_art((ROOT / "wow" / "wow.css").read_text(encoding="utf-8"))


def replace_once(text, old, new, label):
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"[{label}] expected exactly 1 match, found {count}")
    return text.replace(old, new)


def patch_package_json(path):
    """Stamp the fork's version / description / links into the built plugin."""
    import json

    data = json.loads(path.read_text(encoding="utf-8"))
    data.update(PACKAGE_PATCH)
    data["keywords"] = sorted(set(data.get("keywords", [])) | {"achievements", "wow", "world-of-warcraft"})
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    if BUILD.parent.exists():
        shutil.rmtree(BUILD.parent)
    shutil.copytree(SRC, BUILD)

    # 0. Version and metadata of the fork (upstream package.json stays untouched).
    patch_package_json(BUILD / "package.json")
    if f'"version": "{VERSION}"' not in (BUILD / "package.json").read_text(encoding="utf-8"):
        raise SystemExit("package.json version was not patched")

    bundle_path = BUILD / "dist" / "index.js"
    raw = bundle_path.read_bytes()
    newline = "\r\n" if b"\r\n" in raw else "\n"
    text = raw.decode("utf-8").replace("\r\n", "\n")

    # 1. Register the preset id.
    text = replace_once(
        text,
        "    'pixel-halloween',\n    'custom',\n];",
        "    'pixel-halloween',\n    'wow',\n    'custom',\n];",
        "PRESET_NAMES",
    )

    # 2. Preset values.
    text = replace_once(
        text,
        "        decorativeElements: 'pixel-halloween',\n"
        "        entranceStyle: 'retro',\n"
        "    },\n};",
        "        decorativeElements: 'pixel-halloween',\n"
        "        entranceStyle: 'retro',\n"
        "    },\n"
        "    // Warcraft-style banner: gold filigree frame, amber band and a\n"
        "    // shield carrying the global unlock percentage. The CSS lives in\n"
        "    // WOW_CSS; colors here drive the palette and the accent glow.\n"
        "    'wow': {\n"
        "        ...BASE,\n"
        "        primaryColor: '#3a1c08',\n"
        "        secondaryColor: '#7a3d12',\n"
        "        accentColor: '#f0c96a',\n"
        "        textColor: '#fff3d6',\n"
        "        descColor: '#f2d79a',\n"
        "        glowEnabled: true,\n"
        "        glowIntensity: 20,\n"
        "        borderRadius: 4,\n"
        "        iconBorder: false,\n"
        "        iconShape: 'square',\n"
        "        bannerStyle: 'gradient',\n"
        "        rarityEffects: false,\n"
        "        popupAnimation: true,\n"
        "        decorativeElements: 'none',\n"
        "        entranceStyle: 'slide',\n"
        "        shineEnabled: true,\n"
        "    },\n};",
        "PRESETS.wow",
    )

    # 3. Dropdown entry.
    text = replace_once(
        text,
        "    { data: 'gold', label: 'Gold' },\n",
        "    { data: 'gold', label: 'Gold' },\n"
        "    { data: 'wow', label: 'WoW (魔兽风)' },\n",
        "PRESET_OPTIONS",
    )

    # 4. WoW stylesheet + preview sample, inserted before buildToastCss.
    wow_block = (
        "// WoW-style theme CSS. Appended after the base, motion, rarity and\n"
        "// decoration sheets so it wins the cascade for preset === 'wow'.\n"
        "const WOW_CSS = {\n"
        "    always: `" + WOW_CSS + "`,\n"
        "    full: '',\n"
        "    reduced: '',\n"
        "};\n"
        "/**\n"
        " * Builds the complete stylesheet of a toast. Exported so the CSS can be\n"
        " * checked off-device; pass sanitized settings.\n"
        " */\n"
        "function buildToastCss(settings, tier) {\n"
        "    const parts = [\n"
        "        baseCss(settings, tier),\n"
        "        motionCss(settings.popupAnimation ? settings.entranceStyle : null, PULSE[tier]),\n"
        "        rarityCss(tier),\n"
        "        decorationCss(settings.decorativeElements),\n"
        "        settings.preset === 'wow' ? WOW_CSS : NO_DECORATION,\n"
        "    ];\n"
    )
    text = replace_once(
        text,
        "/**\n"
        " * Builds the complete stylesheet of a toast. Exported so the CSS can be\n"
        " * checked off-device; pass sanitized settings.\n"
        " */\n"
        "function buildToastCss(settings, tier) {\n"
        "    const parts = [\n"
        "        baseCss(settings, tier),\n"
        "        motionCss(settings.popupAnimation ? settings.entranceStyle : null, PULSE[tier]),\n"
        "        rarityCss(tier),\n"
        "        decorationCss(settings.decorativeElements),\n"
        "    ];\n",
        wow_block,
        "buildToastCss",
    )

    # 5. Toast component: flag, class, ornaments, localized eyebrow label.
    text = replace_once(
        text,
        "    const tier = rarityTier(achievement.globalPercent, settings.rarityEffects);\n",
        "    const tier = rarityTier(achievement.globalPercent, settings.rarityEffects);\n"
        "    const isWow = settings.preset === 'wow';\n",
        "isWow flag",
    )
    text = replace_once(
        text,
        "    if (tier !== 'none')\n"
        "        classes.push(`ac-${tier}`);\n",
        "    if (isWow)\n"
        "        classes.push('ac-wow');\n"
        "    if (tier !== 'none')\n"
        "        classes.push(`ac-${tier}`);\n",
        "ac-wow class",
    )
    text = replace_once(
        text,
        'children: [SP_JSX.jsx(DecorationLayer, { variant: settings.decorativeElements }), ',
        'children: [isWow ? SP_JSX.jsx("span", { key: "fx", className: "ac-wow-fx" }) : null, SP_JSX.jsx(DecorationLayer, { variant: settings.decorativeElements }), ',
        "fx layer",
    )
    text = replace_once(
        text,
        "children: shownProgress ? 'Achievement progress' : UNLOCK_LABEL[tier] }",
        "children: shownProgress ? (isWow ? '成就进度' : 'Achievement progress') : (isWow ? '获得成就' : UNLOCK_LABEL[tier]) }",
        "eyebrow label",
    )

    # 5b. Sample used by the panel preview while the WoW preset is active.
    text = replace_once(
        text,
        "const PREVIEW = {\n"
        "    ...SAMPLES.unlock,\n"
        "    name: 'Achievement Unlocked',\n"
        "    description: 'Preview of your theme',\n"
        "};\n",
        "const PREVIEW = {\n"
        "    ...SAMPLES.unlock,\n"
        "    name: 'Achievement Unlocked',\n"
        "    description: 'Preview of your theme',\n"
        "};\n"
        "const WOW_PREVIEW = {\n"
        "    ...SAMPLES.unlock,\n"
        "    id: 'sample_wow',\n"
        "    name: '声名远扬',\n"
        "    description: '在艾泽拉斯完成一项伟业，名号传遍四方',\n"
        "    globalPercent: 10,\n"
        "};\n",
        "WOW_PREVIEW",
    )

    # 6. Panel preview sample follows the WoW preset.
    text = replace_once(
        text,
        'achievement: PREVIEW, settings: settings, mode: "preview"',
        'achievement: settings.preset === \'wow\' ? WOW_PREVIEW : PREVIEW, settings: settings, mode: "preview"',
        "panel preview",
    )

    # 7. Editing a color keeps the WoW preset active (it stays 'custom' otherwise).
    for field in ("primaryColor", "secondaryColor", "accentColor", "textColor", "descColor"):
        text = replace_once(
            text,
            f"update({{ {field}: color, preset: 'custom' }});",
            f"update({{ {field}: color, preset: settings.preset === 'wow' ? 'wow' : 'custom' }});",
            f"color handler {field}",
        )

    # 7b. Make WoW the out-of-the-box default (fresh installs have no settings.json).
    text = replace_once(
        text,
        "const DEFAULT_SETTINGS = {\n"
        "    preset: 'xbox',\n"
        "    duration: 6000,\n"
        "    ignoreReducedMotion: false,\n"
        "    position: 'default',\n"
        "    sound: 'default',\n"
        "    soundVolume: 100,\n"
        "    ...PRESETS.xbox,\n"
        "};",
        "const DEFAULT_SETTINGS = {\n"
        "    preset: 'wow',\n"
        "    duration: 6000,\n"
        "    ignoreReducedMotion: false,\n"
        "    position: 'default',\n"
        "    sound: 'default',\n"
        "    soundVolume: 100,\n"
        "    ...PRESETS.wow,\n"
        "};",
        "bundle DEFAULT_SETTINGS",
    )

    main_py = BUILD / "main.py"
    main_raw = main_py.read_bytes()
    main_nl = "\r\n" if b"\r\n" in main_raw else "\n"
    main = main_raw.decode("utf-8").replace("\r\n", "\n")
    main = replace_once(main, '"preset": "xbox",', '"preset": "wow",', "main.py preset")
    for old, new in (
        ('"primaryColor": "#107C10",', '"primaryColor": "#3a1c08",'),
        ('"secondaryColor": "#0e6b0e",', '"secondaryColor": "#7a3d12",'),
        ('"accentColor": "#52b043",', '"accentColor": "#f0c96a",'),
        ('"textColor": "#ffffff",', '"textColor": "#fff3d6",'),
        ('"descColor": "#a0d9a0",', '"descColor": "#f2d79a",'),
        ('"borderRadius": 12,', '"borderRadius": 4,'),
        ('"iconBorder": True,', '"iconBorder": False,'),
        ('"iconShape": "circle",', '"iconShape": "square",'),
        ('"rarityEffects": True,', '"rarityEffects": False,'),
        ('"entranceStyle": "unfold",', '"entranceStyle": "slide",'),
    ):
        main = replace_once(main, old, new, "main.py " + old)
    main_py.write_bytes(main.replace("\n", main_nl).encode("utf-8"))

    # 7c. Chinese localization of the panel, dropdown labels, demo samples and
    # audio status line (see localize_zh.py for the full table).
    import localize_zh

    text = localize_zh.apply(text)
    localize_zh.localize_plugin_json(BUILD / "plugin.json")

    # Sanity: bundle must still be valid-ish and contain the new bits.
    for needle in ("'wow'", "ac-wow", "WOW_CSS", "WOW_PREVIEW", "ac-wow-fx", "获得成就",
                    "data:image/png;base64,", 'children: "恢复默认设置"',
                    'title: "测试弹窗"', 'title: "音效"'):
        if needle not in text:
            raise SystemExit(f"missing expected marker after patch: {needle}")
    for stale in ('title: "Reset"', 'children: "Reset to Default"', 'label: "Preset"',
                  "aucun son joué", "label: 'Gold' }"):
        if stale in text:
            raise SystemExit(f"untranslated string left in bundle: {stale}")

    bundle_path.write_bytes(text.replace("\n", newline).encode("utf-8"))

    # 8. Repackage as a Decky-installable ZIP (same layout as the release zip).
    DIST.mkdir(exist_ok=True)
    zip_path = DIST / "achievement-customizer-wow.zip"
    files = sorted(p for p in BUILD.rglob("*") if p.is_file())
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for folder in sorted({p.parent for p in files} | {BUILD / "py_modules"}):
            rel = folder.relative_to(BUILD.parent).as_posix() + "/"
            zf.writestr(zipfile.ZipInfo(rel), b"")
        for p in files:
            zf.write(p, p.relative_to(BUILD.parent).as_posix())
    print("patched bundle:", bundle_path)
    print("zip:", zip_path, zip_path.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
