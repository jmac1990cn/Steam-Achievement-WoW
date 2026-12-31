"""Chinese localization for the Achievement Customizer bundle.

Applied by build_wow.py after the WoW preset patches. Every entry is
(old, new, expected_count); the build fails loudly if upstream renames a
string and a replacement no longer matches.
"""
import json
import pathlib


def _pairs():
    return [
        # ---- dropdown label lists -------------------------------------------
        ("label: 'Xbox' }", "label: 'Xbox' }", 1),  # brand names stay as-is
        ("{ data: 'playstation', label: 'PlayStation' }",
         "{ data: 'playstation', label: 'PlayStation' }", 1),
        ("{ data: 'steam', label: 'Steam' }",
         "{ data: 'steam', label: 'Steam' }", 1),
        ("{ data: 'nintendo', label: 'Nintendo' }",
         "{ data: 'nintendo', label: 'Nintendo' }", 1),
        ("label: 'Gold' }", "label: '鎏金' }", 1),
        ("label: 'Midnight' }", "label: '午夜' }", 1),
        ("label: 'Sky Day' }", "label: '晴空' }", 2),  # preset + decoration
        ("label: 'Sky Night' }", "label: '夜空' }", 2),
        ("label: 'Pixel Day' }", "label: '像素白昼' }", 1),
        ("label: 'Pixel Night' }", "label: '像素黑夜' }", 1),
        ("{ data: 'pixel-sakura', label: 'Cherry Blossom' },",
         "{ data: 'pixel-sakura', label: '樱花' },", 1),
        ("{ data: 'pixel-halloween', label: 'Halloween' },",
         "{ data: 'pixel-halloween', label: '万圣节' },", 1),
        ("label: 'Custom' }", "label: '自定义' }", 1),

        # position options: "Steam Default" also appears in SOUND_OPTIONS
        ("const POSITION_OPTIONS = [\n    { data: 'default', label: 'Steam Default' },",
         "const POSITION_OPTIONS = [\n    { data: 'default', label: '跟随 Steam 默认位置' },", 1),
        ("{ data: 'top-left', label: 'Top Left' }", "{ data: 'top-left', label: '左上角' }", 1),
        ("{ data: 'top-center', label: 'Top Center' }", "{ data: 'top-center', label: '顶部居中' }", 1),
        ("{ data: 'top-right', label: 'Top Right' }", "{ data: 'top-right', label: '右上角' }", 1),
        ("{ data: 'middle-left', label: 'Middle Left' }", "{ data: 'middle-left', label: '左侧居中' }", 1),
        ("{ data: 'middle-center', label: 'Middle Center' }", "{ data: 'middle-center', label: '屏幕中央' }", 1),
        ("{ data: 'middle-right', label: 'Middle Right' }", "{ data: 'middle-right', label: '右侧居中' }", 1),
        ("{ data: 'bottom-left', label: 'Bottom Left' }", "{ data: 'bottom-left', label: '左下角' }", 1),
        ("{ data: 'bottom-center', label: 'Bottom Center' }", "{ data: 'bottom-center', label: '底部居中' }", 1),
        ("{ data: 'bottom-right', label: 'Bottom Right' }", "{ data: 'bottom-right', label: '右下角' }", 1),

        # icon shape / toast shape share 'Rounded' and 'Square'
        ("{ data: 'circle', label: 'Circle' }", "{ data: 'circle', label: '圆形' }", 1),
        ("{ data: 'rounded', label: 'Rounded' }", "{ data: 'rounded', label: '圆角方形' }", 1),
        ("{ data: 'square', label: 'Square' }", "{ data: 'square', label: '正方形' }", 1),
        ("{ data: 0, label: 'Square' }", "{ data: 0, label: '直角' }", 1),
        ("{ data: 8, label: 'Rounded' }", "{ data: 8, label: '小圆角' }", 1),
        ("{ data: 16, label: 'Very Rounded' }", "{ data: 16, label: '大圆角' }", 1),
        ("{ data: 24, label: 'Pill' }", "{ data: 24, label: '胶囊形' }", 1),

        # banner style
        ("{ data: 'gradient', label: 'Gradient' }", "{ data: 'gradient', label: '渐变' }", 1),
        ("{ data: 'solid', label: 'Solid' }", "{ data: 'solid', label: '纯色' }", 1),
        ("{ data: 'glass', label: 'Glass (Blur)' }", "{ data: 'glass', label: '毛玻璃（模糊）' }", 1),

        # entrance animations
        ("{ data: 'unfold', label: 'Unfold (Xbox)' }", "{ data: 'unfold', label: '展开（Xbox）' }", 1),
        ("{ data: 'drop', label: 'Drop (PlayStation)' }", "{ data: 'drop', label: '落下（PlayStation）' }", 1),
        ("{ data: 'slide', label: 'Slide In' }", "{ data: 'slide', label: '滑入' }", 1),
        ("{ data: 'pop', label: 'Pop' }", "{ data: 'pop', label: '弹出' }", 1),
        ("{ data: 'bounce', label: 'Bounce' }", "{ data: 'bounce', label: '弹跳' }", 1),
        ("{ data: 'fade', label: 'Fade' }", "{ data: 'fade', label: '淡入' }", 1),
        ("{ data: 'flip', label: 'Flip' }", "{ data: 'flip', label: '翻转' }", 1),
        ("{ data: 'retro', label: 'Retro (16-bit)' }", "{ data: 'retro', label: '复古（16 位）' }", 1),

        # decorations
        ("{ data: 'none', label: 'None' }", "{ data: 'none', label: '无' }", 1),
        ("{ data: 'sparkles', label: 'Sparkles' }", "{ data: 'sparkles', label: '星光' }", 1),
        ("{ data: 'pixel-day', label: 'Pixel Day (16-bit)' }",
         "{ data: 'pixel-day', label: '像素白昼（16 位）' }", 1),
        ("{ data: 'pixel-night', label: 'Pixel Night (16-bit)' }",
         "{ data: 'pixel-night', label: '像素黑夜（16 位）' }", 1),
        ("{ data: 'pixel-sakura', label: 'Cherry Blossom (16-bit)' }",
         "{ data: 'pixel-sakura', label: '像素樱花（16 位）' }", 1),
        ("{ data: 'pixel-halloween', label: 'Halloween (16-bit)' }",
         "{ data: 'pixel-halloween', label: '像素万圣（16 位）' }", 1),

        # sounds
        ("const SOUND_OPTIONS = [\n    { data: 'default', label: 'Steam Default' },",
         "const SOUND_OPTIONS = [\n    { data: 'default', label: 'Steam 默认音效' },", 1),
        ("{ data: 'playstation', label: 'PlayStation Style' }",
         "{ data: 'playstation', label: 'PlayStation 风格' }", 1),
        ("{ data: 'xbox', label: 'Xbox Style' }", "{ data: 'xbox', label: 'Xbox 风格' }", 1),
        ("{ data: 'switch', label: 'Switch Style' }", "{ data: 'switch', label: 'Switch 风格' }", 1),
        ("{ data: 'epic', label: 'Epic Style' }", "{ data: 'epic', label: 'Epic 风格' }", 1),
        ("{ data: 'gog', label: 'GOG Style' }", "{ data: 'gog', label: 'GOG 风格' }", 1),
        ("{ data: 'chime', label: 'Chime' }", "{ data: 'chime', label: '钟铃' }", 1),
        ("{ data: 'sparkle', label: 'Sparkle' }", "{ data: 'sparkle', label: '闪烁' }", 1),
        ("{ data: 'xbox-rare', label: 'Xbox Rare Achievement' }",
         "{ data: 'xbox-rare', label: 'Xbox 稀有成就' }", 1),

        # ---- toast eyebrow labels -------------------------------------------
        ("    none: 'Achievement unlocked',\n    uncommon: 'Uncommon unlock',\n"
         "    rare: 'Rare achievement',\n    ultra: 'Ultra rare unlock',",
         "    none: '成就已解锁',\n    uncommon: '解锁人数较少',\n"
         "    rare: '稀有成就',\n    ultra: '极稀有成就',", 1),
        ("'Achievement progress'", "'成就进度'", 1),

        # ---- demo / test samples --------------------------------------------
        ("name: 'Master of the Entirely Unnecessary Grind',",
         "name: '毫无必要的漫长刷取大师',", 1),
        ("description: 'Unlock every collectible across all nine regions without fast travel',",
         "description: '解锁全部九个地区的所有收藏品，且全程不使用快速旅行',", 1),
        ("name: 'Sharpshooter',", "name: '神射手',", 1),
        ("description: 'Land 50 consecutive headshots without missing a single shot',",
         "description: '连续 50 次爆头，一枪不落',", 1),
        ("name: 'Diamond Hands',", "name: '钻石之手',", 1),
        ("description: 'Finish the campaign on Nightmare without dying once',",
         "description: '不死一次通关噩梦难度战役',", 1),
        ("name: 'Collector',", "name: '收藏家',", 1),
        ("description: 'Collect 10,000 gold',", "description: '收集 10,000 金币',", 1),
        ("name: 'Achievement Unlocked',", "name: '成就已解锁',", 1),
        ("description: 'Preview of your theme',", "description: '主题效果预览',", 1),
        ("label: 'Achievement',", "label: '成就',", 1),
        ("label: 'Rare',", "label: '稀有',", 1),
        ("label: 'Ultra Rare',", "label: '极稀有',", 1),
        ("label: 'Progress',", "label: '进度',", 1),
        ("description: 'Long title and description to check truncation',",
         "description: '长标题与长描述，用来检查截断',", 1),
        ("description: 'Under 10% of players'", "description: '全球解锁率低于 10%'", 1),
        ("description: 'Under 1% of players'", "description: '全球解锁率低于 1%'", 1),
        ("description: 'Partial progress toward an achievement',",
         "description: '成就的部分进度与进度条',", 1),

        # ---- panel sections, controls and captions --------------------------
        ('title: "Preview"', 'title: "预览"', 1),
        ('title: "Test Toasts"', 'title: "测试弹窗"', 1),
        ('children: "Test toasts go through Steam\'s own notification system. '
         'If nothing shows up, check Steam Settings \\u203A Notifications \\u203A Achievement Unlocked."',
         'children: "测试弹窗走的是 Steam 自带的通知系统。如果没有弹出，请检查 Steam 设置 \\u203A 通知 \\u203A 达成成就。"', 1),
        ('title: "Sound"', 'title: "音效"', 1),
        ('label: "Achievement Sound", description: "Plays when you unlock. Preview plays on selection. '
         'Steam\'s own sound is muted when a custom one is chosen."',
         'label: "成就音效", description: "解锁时播放，选中即试听；启用自定义音效后会静音 Steam 自带音效。"', 1),
        ('label: "Volume", description: "Loudness of the custom achievement sound"',
         'label: "音量", description: "自定义成就音效的响度"', 1),
        ('title: "Theme"', 'title: "主题"', 1),
        ('label: "Preset"', 'label: "预设"', 1),
        ('title: "Colors"', 'title: "颜色"', 1),
        ('label: "Primary"', 'label: "主色"', 1),
        ('label: "Secondary"', 'label: "副色"', 1),
        ('label: "Accent / Glow"', 'label: "强调色 / 光晕"', 1),
        ('label: "Title Text"', 'label: "标题文字"', 1),
        ('label: "Description Text"', 'label: "描述文字"', 1),
        ('title: "Style"', 'title: "样式"', 1),
        ('label: "Banner Style"', 'label: "横幅样式"', 1),
        ('label: "Icon Shape"', 'label: "图标形状"', 1),
        ('label: "Icon Border"', 'label: "图标描边"', 1),
        ('label: "Toast Shape"', 'label: "弹窗形状"', 1),
        ('label: "Decorations", description: "Animated overlay behind the toast text"',
         'label: "装饰", description: "弹窗文字背后的动态装饰层"', 1),
        ('title: "Effects"', 'title: "特效"', 1),
        ('label: "Animate anyway", description: "Steam\'s Reduce Motion is on, so toasts use simple fades. '
         'Turn this on for full animations."',
         'label: "仍然启用动画", description: "Steam 已开启「减少动态效果」，弹窗目前只做简单淡入淡出。打开此项可强制使用完整动画。"', 1),
        ('label: "Entrance Animation", description: "Animate the toast as it appears"',
         'label: "入场动画", description: "弹窗出现时播放入场动画"', 1),
        ('label: "Entrance Style"', 'label: "入场样式"', 1),
        ('label: "Shine Sweep", description: "Light sweeps across the toast on arrival"',
         'label: "扫光", description: "弹窗出现时有一道光线扫过"', 1),
        ('label: "Glow Effect"', 'label: "辉光效果"', 1),
        ('label: "Glow Intensity"', 'label: "辉光强度"', 1),
        ('label: "Rarity Effects", description: "Gold for rare, diamond for ultra rare unlocks"',
         'label: "稀有度特效", description: "稀有成就显示金色，极稀有成就显示钻石色"', 1),
        ('title: "Position & Timing"', 'title: "位置与时长"', 1),
        ('label: "Toast Position", description: "Where achievement toasts appear on screen"',
         'label: "弹窗位置", description: "成就弹窗在屏幕上的位置"', 1),
        ('label: "Display Duration"', 'label: "显示时长"', 1),
        ('title: "Reset"', 'title: "重置"', 1),
        ('children: "Reset to Default"', 'children: "恢复默认设置"', 1),

        # ---- Quick Access panel header --------------------------------------
        ("        name: 'Achievement Customizer',\n        titleView: (SP_JSX.jsx(\"div\", "
         "{ className: DFL.staticClasses.Title, children: \"Achievement Customizer\" })),",
         "        name: '成就定制器',\n        titleView: (SP_JSX.jsx(\"div\", "
         "{ className: DFL.staticClasses.Title, children: \"成就定制器\" })),", 1),

        # ---- audio status line (was partly French) --------------------------
        ("let lastAudioPath = 'aucun son joué';", "let lastAudioPath = '尚未播放';", 1),
        ("return `Audio: contexte ${audioContext?.state ?? 'absent'} t="
         "${audioContext ? audioContext.currentTime.toFixed(1) : '-'}s · dernier son: ${lastAudioPath}`;",
         "return `音频：上下文 ${audioContext?.state ?? '未创建'} t="
         "${audioContext ? audioContext.currentTime.toFixed(1) : '-'}s · 最近播放：${lastAudioPath}`;", 1),
        ("lastAudioPath = `Web Audio (direct) [${lastAudioPath.startsWith('TOAST') ? 'depuis le TOAST' : 'depuis le menu'}] "
         "vol=${volume} gain=${masterBus ? masterBus.gain.value : '?'} t=${context.currentTime.toFixed(2)} "
         "à ${new Date().toLocaleTimeString()}`;",
         "lastAudioPath = `Web Audio（直接）[${lastAudioPath.startsWith('TOAST') ? '来自弹窗' : '来自面板'}] "
         "vol=${volume} gain=${masterBus ? masterBus.gain.value : '?'} t=${context.currentTime.toFixed(2)} "
         "@ ${new Date().toLocaleTimeString()}`;", 1),
        ("lastAudioPath = `repli Steam (contexte ${context.state})`;",
         "lastAudioPath = `改用 Steam 音频播放（上下文 ${context.state}）`;", 1),
        ("lastAudioPath = `Web Audio différé (contexte ${context.state})`;",
         "lastAudioPath = `Web Audio 延迟播放（上下文 ${context.state}）`;", 1),
        ("lastAudioPath = 'Web Audio (après reprise)';",
         "lastAudioPath = 'Web Audio（恢复后播放）';", 1),
    ]


# Entries whose old text equals the new text are no-ops kept for documentation.
def apply(text):
    for old, new, expected in _pairs():
        if old == new:
            continue
        count = text.count(old)
        if count != expected:
            raise SystemExit(f"[zh] expected {expected} match(es) for {old[:70]!r}, found {count}")
        text = text.replace(old, new)
    return text


PLUGIN_NAME = "成就定制器"
PLUGIN_DESC = (
    "给 Steam Deck 的成就通知换上主机风格的界面与动画：Xbox 展开、PlayStation 落下等六种入场与"
    "对应退场、稀有度光效、像素主题（白昼、黑夜、樱花、万圣）、魔兽风 1:1 复刻，以及完整的配色控制。"
)


def localize_plugin_json(path: pathlib.Path):
    data = json.loads(path.read_text(encoding="utf-8"))
    data["name"] = PLUGIN_NAME
    publish = data.setdefault("publish", {})
    publish["description"] = PLUGIN_DESC
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
