# Steam 成就魔兽定制版

**简体中文** | [English](README.en.md)

![License](https://img.shields.io/badge/license-BSD--3--Clause-blue)
![Platform](https://img.shields.io/badge/platform-Decky%20Loader-1a9fff)
![Version](https://img.shields.io/badge/version-1.0.0-blueviolet)
![Price](https://img.shields.io/badge/%E4%BB%B7%E6%A0%BC-%E5%85%8D%E8%B4%B9%C2%B7%E9%9D%9E%E5%95%86%E7%94%A8-brightgreen)

给 **Steam Deck** 上的 **Decky Loader** 使用的成就弹窗插件：把 Steam 原生的成就通知，换成《魔兽世界》正式服风格的成就提示条 —— 全中文界面，装好即用。

## 截图

![魔兽风成就弹窗：解锁 / 进度 / 长标题 / 扫光峰值](docs/preview.png)

*成就弹窗（由修改后的真实插件代码离线渲染，2x）：左上 普通解锁 · 右上 进度条 + 扫光峰值 · 左下 长英文标题 · 右下 稀有成就*

![中文设置面板：预览 / 测试弹窗 / 音效 / 主题 / 颜色 / 样式 / 特效 / 位置与时长 / 重置](docs/panel.png)

*设置面板（离线模拟 Decky 面板渲染）：预览、测试弹窗、音效、主题、颜色、样式、特效、位置与时长、重置，全部中文化*

---

## ⚠️ 重要声明（请先读）

### 1. 适用范围：仅适用于 Decky Loader

- 本项目是一个 **Decky Loader 插件**（`plugin.json` 中 `api_version` 为 2），面向 Steam Deck / SteamOS 的 Steam 游戏模式，**必须通过 Decky Loader 加载**（侧边栏 → 插件商店 / 开发者模式 → 从 ZIP 安装）。
- 它不是独立软件，不能单独运行，也不支持 Windows 桌面版 Steam、手机 Steam App 或其它平台。
- 安装后在 Decky 侧边栏与快捷面板里显示为 **「成就定制器」**（本仓库/项目的名字是「Steam 成就魔兽定制版」）。

### 2. 非商用、永久免费，请勿再收费

- 本项目（含源码、构建脚本、成品 ZIP、预览图与说明文档）**完全免费**，**禁止任何形式的商业使用**。
- 任何人不得将其用于：**付费售卖、付费下载、付费代装/远程安装、付费群/会员/赞助解锁、捆绑销售、课程收费、倒卖成品包**等。
- 如果你是通过付费渠道拿到它的，说明有人违反许可在倒卖；请立即申请退款，本项目与上游作者均不对这类交易负责。
- 欢迎自由分享本仓库链接，但请保留原作者署名与本声明，不要把内嵌的暴雪贴图和成品包改头换面据为己有后收费。

### 3. 来自 Fork 的开源项目

| | |
|---|---|
| **上游原项目** | [AG69075/SteamOS-plugin-achievements-customizer](https://github.com/AG69075/SteamOS-plugin-achievements-customizer)（SteamOS-plugin-achievements-customizer） |
| **上游版本** | v1.4.2（commit `ec64c63`，Release 1.4.2） |
| **本项目版本** | v1.0.0（本仓库维护的独立版本号，与上游版本号无关；首次公开发布） |
| **上游作者** | bloodshine |
| **上游许可** | BSD-3-Clause，原始版权归 bloodshine 与 Steam Deck Homebrew 所有（见 [LICENSE](LICENSE)） |
| **本项目做了什么** | 在上游原版基础上新增：「WoW（魔兽风）」1:1 复刻预设（默认主题）、界面全面中文化、构建脚本 `build_wow.py`、中文化替换表 `localize_zh.py`、离线渲染测试 `test_bundle.js`、说明文档 |
| **本项目许可** | 同样以 BSD-3-Clause 发布，修改部分的版权归本项目维护者所有；上游原版代码原样保留在 `release/Achievement Customizer/` 目录中，未作改动 |

> 本仓库**不是**上游官方仓库，上游作者也未必知晓或认可本项目的改动；上游的问题请反馈给上游，本项目的改动问题请反馈到本仓库。

### 4. 与暴雪娱乐、Valve、Decky 无关

- 《魔兽世界》及其美术素材、界面文本的版权归 **Blizzard Entertainment** 所有。本插件是爱好者自制的 Steam Deck 主题，**不是暴雪官方产品，也未获暴雪认可或授权**。
- 主题内嵌的底框、图标框、盾牌、发光与扫光贴图，来自《魔兽世界》正式服客户端的成就提示条图集（`achievementtoast`，FileDataID 4035524）；布局与动效参数参考了暴雪的界面源码。**仅供个人学习交流与自用**，不得用于任何商业用途；若权利人提出要求，本项目会立即移除相关素材与成品包。
- 本插件不是 Valve 官方功能，也不是 Decky Loader 官方插件；用它替换 Steam 原生通知属于非官方修改，Steam 客户端更新后可能失效。
- 本项目**不含任何游戏本体的破解、修改或绕过内容**，不读取游戏内存，只根据 Steam 提供的成就通知数据（成就名、图标、全球解锁百分比）绘制弹窗。

### 5. 按原样提供

本软件按「原样」提供，不附带任何明示或暗示的担保，包括但不限于适销性与特定用途适用性（详见 LICENSE）。安装与使用全部由你自行承担风险。

---

## 功能特性

- **魔兽风 1:1 复刻（默认主题）**
  - 310×101 的正式服原始底框整图铺底：银灰细边、四角镂空金藤、半透明暖色内衬。
  - 52×52 成就图标 + 74×74 官方图标框（按游戏内 OVERLAY 层级盖在图标上）。
  - 小标题「获得成就 / 成就进度」与成就名使用楷体，居中排版，最多两行，超出部分底部裁切（对应官方 `maxLines=2`）。
  - 右侧金翼盾牌显示该成就的**全球解锁百分比**（两位有效数字，如 `10`、`4.7`）。
  - 解锁瞬间中央发光团闪烁 + 从左向右的斜向扫光，时长与位移照搬官方（0.76s / 0.85s / 240px）。
  - 进度型成就自动切换为「小一号标题 + 金色进度条 + 计数」；无图标成就显示黑底金色奖章兜底图标。
  - 自动适配 Steam 的普通通知窗（90px 高，缩放 0.89）与紧凑窗（80px 高，缩放 0.79）。
- **全中文界面**：Decky 侧边栏 / 面板标题、分区标题、所有控件与下拉选项、示例成就、音效调试状态行都已中文化；旧的英文设置值内部键名不变，升级无损。
- **保留上游全部能力**：多套预设（鎏金、午夜、晴空、夜空、像素白昼 / 黑夜 / 樱花 / 万圣、自定义）、图标形状与描边、弹窗形状、横幅样式（渐变 / 纯色 / 毛玻璃）、7 种入场动画（展开、落下、滑入、弹出、弹跳、淡入、翻转、复古）、装饰元素、扫光与辉光强度、稀有度特效、9 个弹窗位置、显示时长、5 种音效与音量、测试弹窗、恢复默认设置。
- **可离线验证**：`test_bundle.js` 用真实的插件组件在 Node 中渲染 5 种成就状态 + 紧凑模式 + 中文面板，输出 HTML 供浏览器截图核对。

## 安装（Steam Deck）

1. 从本仓库的 `dist/` 下载 `achievement-customizer-wow.zip`，或到 [Releases](https://github.com/jmac1990cn/Steam-Achievement-WoW/releases/latest) 页面下载最新版附件（`git clone` 后运行 `python build_wow.py` 也可自行生成）。
2. 把 zip 拷进 Deck 的「下载」文件夹。
3. Steam 键 → **Decky** → 齿轮（设置）→ 通用 → 打开**开发者模式** → Decky 设置 → **Developer** → **Install Plugin from ZIP File**，选择该 zip 安装。
4. 若之前装过旧版或上游原版：**先在 Decky 里卸载旧插件，再安装这个 zip**（插件设置按插件目录保存，卸载不会丢）。
5. **停用或卸载 Finally Achievement Plugin** 等其它成就弹窗插件，避免双重弹窗。
6. 打开 **Steam 键 → 设置 → 通知 →「我解锁了一个成就时」**，确认开启「显示通知」与「播放声音」—— 本插件是在 Steam 原生通知的位置接管显示，Steam 自身的成就通知开关必须打开。
7. 进入游戏解锁成就测试；也可以在面板底部「测试弹窗」里预览。

## 使用说明

- Steam 键 → Decky → **成就定制器**，打开面板。
- 顶部「预览」会实时显示当前主题效果；「测试弹窗」会通过 Steam 自己的通知系统发 4 条示例通知（成就 / 稀有 / 极稀有 / 进度）。
- **主题** 下拉里的 `WoW (魔兽风)` 是默认预设；改成其它预设即可换风格，随时可以切回 `WoW (魔兽风)` 或点「恢复默认设置」。
- 在魔兽风下修改颜色不会跳回「自定义」预设，修改会保存在当前预设里。
- 「显示时长」等选项对所有预设生效；面板已全部中文化。
- 音效可以选 Steam 默认、钟铃、闪烁、Xbox 稀有成就等，并带调试状态行「音频：上下文 … · 最近播放：…」。

## 注意事项

- **不要用 URL 方式更新此插件**（Decky 的 "Update" / 从仓库 URL 重装会还原成上游原版或覆盖修改）。上游发新版后，需要把主题改动重新套到新版本上（见「从源码构建」）。
- 魔兽风主题的贴图是内嵌在 `dist/index.js` 的 CSS 里的，安装后无需联网加载图片；但**面板里的「预设」切到别的主题后弹窗就不再是魔兽风**，记得切回来。
- 主题是对 Steam 通知窗口的视觉重绘，Steam 客户端大版本更新后若通知 DOM 结构变化，可能需要调整 `wow/wow.css`。
- 面板预览的示例成就固定为「声名远扬 / 10」，用于展示盾牌数字位。
- 本仓库的 `docs/preview.png` 是用修改后的真实插件代码离线渲染的效果图，不代表最终屏幕上的实际像素（会受游戏背景、屏幕缩放影响）。
- 发现 bug 或想微调：欢迎提 Issue。改样式只需编辑 `wow/wow.css` 后重新运行 `python build_wow.py`。

## 项目结构

```
.
├─ dist/
│  └─ achievement-customizer-wow.zip   # 可直接安装的成品插件包（含内嵌贴图）
├─ release/
│  └─ Achievement Customizer/          # 上游 v1.4.2 原版（未改动，构建输入）
├─ wow/
│  ├─ wow.css                          # 魔兽风主题样式（__ART:name__ 占位符由构建脚本内联为 base64 PNG）
│  ├─ art/                             # wow-glow.png / wow-shine.png（发光与扫光，已转成白色带 alpha）
│  │                                   # 以及 v1–v3 的自绘 SVG 备用素材
│  ├─ gen_art.py                       # 早期自绘 SVG 的生成脚本（备用，不参与当前构建）
│  ├─ make_glow_alpha.py               # 把 ADD 光效贴图转为白色带 alpha 的 PNG
│  └─ original/
│     ├─ SOURCES.md                    # 素材出处、图集坐标、官方布局与动效参数
│     └─ retail/                       # 正式服图集 achievementtoast 的原样裁切（底框/图标框/盾牌/光效）
├─ docs/
│  ├─ preview.png                      # 弹窗效果图（离线渲染，2x）
│  ├─ panel.png                        # 中文设置面板截图（离线模拟 Decky 面板）
│  └─ 魔兽风主题说明.md                 # 主题细节说明（素材来源、改动、复现步骤）
├─ build_wow.py                        # 打补丁 + 内联贴图 + 套用中文化 + 打包 zip
├─ localize_zh.py                      # 中文文案替换表（逐条校验匹配次数）
├─ test_bundle.js                      # 离线测试：用真实组件渲染弹窗与中文面板
├─ README.md / README.en.md            # 中文 / 英文说明
└─ LICENSE                             # BSD-3-Clause（上游版权声明）
```

`build/`、`wow/rendered*.html`、`wow/showcase.html` 是构建 / 测试生成物，已写入 `.gitignore`，不会入库。

## 从源码构建

环境：Python 3.9+（需 `Pillow`，仅在重新生成光效贴图时用到）、Node.js 18+（仅测试用到）。

```bash
# 1. 重新打包（生成 build/ 与 dist/achievement-customizer-wow.zip）
python build_wow.py

# 2. 语法检查 + 离线渲染测试（输出 wow/rendered.html 等供浏览器查看）
node --check "build/Achievement Customizer/dist/index.js"
node test_bundle.js

# 3.（可选）重新生成发光 / 扫光贴图
python wow/make_glow_alpha.py
```

构建脚本做的事情（全部是精确字符串替换，匹配不上会直接报错退出，不会悄悄漏改）：

0. 复制 `release/Achievement Customizer/` 到 `build/Achievement Customizer/`；
1. 把构建产物 `package.json` 的版本号改为 `1.0.0`（`VERSION` 常量），简介、仓库链接、关键词换成这个 Fork 的信息（`release/` 里的上游原版 `package.json` 保持 1.4.2 不动）；
2. 在打包后的 `dist/index.js` 中注册 `wow` 预设、下拉选项、`WOW_CSS` 样式表、预览示例 `WOW_PREVIEW`、发光扫光层 `ac-wow-fx`、小标题「获得成就 / 成就进度」；
3. 把 `wow/wow.css` 里的 `__ART:frame__` 等占位符替换为 `wow/` 下 PNG 的 base64 data URI；
4. 把默认预设与 `main.py` 的初始设置改成魔兽风；
5. 通过 `localize_zh.py` 把面板文案、下拉选项、示例成就、音效状态行翻成中文，并同步 `plugin.json` 的名称与简介；
6. 按 Decky 发布包的目录结构重新打包为 `dist/achievement-customizer-wow.zip`。

> 重新生成 zip 后记得同步更新仓库里的 `dist/achievement-customizer-wow.zip` 并提交。

## 素材来源与致谢

| 来源 | 用途 | 说明 |
|---|---|---|
| [AG69075/SteamOS-plugin-achievements-customizer](https://github.com/AG69075/SteamOS-plugin-achievements-customizer)（bloodshine） | 整个插件的底座：通知接管、设置面板、多主题与动效框架 | BSD-3-Clause，本项目的 Fork 来源 |
| 《魔兽世界》正式服客户端图集 `achievementtoast`（FileDataID 4035524） | 底框、图标框、盾牌、发光、扫光贴图 | 版权归 Blizzard Entertainment，仅限个人自用，勿商用 |
| [Gethe/wow-ui-source](https://github.com/Gethe/wow-ui-source)（`live` 分支） | `AlertFrameSystems.lua/.xml` 的尺寸、锚点、动效时长；字体定义 | 仅作布局参考，未包含其代码 |
| 本项目手绘 SVG（`wow/art/*.svg`、`wow/gen_art.py`） | v1–v3 的角托、扣饰、纹章盾备用素材 | 自绘，随项目以 BSD-3-Clause 提供 |

详细坐标与参数见 [`wow/original/SOURCES.md`](wow/original/SOURCES.md) 与 [`docs/魔兽风主题说明.md`](docs/魔兽风主题说明.md)。

## 更新日志

- **v1.0.0（当前，主题第 4 版 / v4）**
  - 主题改为《魔兽世界》正式服 1:1 复刻：改用正式服图集合成 310×101 卡片，图标框、盾牌、发光、扫光全部换成官方原图；文字改为楷体、两行裁切、盾牌数字按官方积分锚点定位。
  - 界面全面中文化（面板标题、分区、控件、选项、示例成就、音效状态行），插件在 Decky 中显示为「成就定制器」。
  - 新增 `localize_zh.py`、`test_bundle.js` 面板渲染检查、`docs/` 说明文档与截图、英文版说明。
  - 插件版本号改为独立的 `1.0.0`（上游保持 `1.4.2`，不再沿用上游版本号）。
- **主题 v3 及更早**：自绘金铜框 + LS: Toasts 卷藤角饰（已不再使用）。

## 许可

BSD-3-Clause，见 [LICENSE](LICENSE)。使用、修改、再分发请保留上游版权声明与免责声明，并保留本项目的非商用声明；**任何情况下都不得将本项目或其衍生物用于收费**。
