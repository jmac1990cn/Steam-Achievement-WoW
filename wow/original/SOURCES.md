# 魔兽世界成就弹窗原始素材（当前版：正式服图集）

现在主题里的弹窗素材来自《魔兽世界》正式服（Midnight 12.1.7）成就提示条所用的图集
`achievementtoast`（FileDataID **4035524**，1024×1024，位于 CASC
`interface/achievementframe/achievementtoast.blp`），按 DB2 图集表
`UiTextureAtlasMember` 给出的区域原样裁切。布局取自暴雪正式服界面源码
`Blizzard_FrameXML/Mainline/AlertFrameSystems.lua` 与同名 `.xml`。

> 版权归暴雪娱乐所有。仅用于本机自用、非商用的 Steam Deck 主题；禁止任何商业用途或付费分发，
> 如权利人提出要求请立即移除。需要对外分发且不接受该素材时，可改用自绘替代方案（旧版自绘 SVG 仍在 `wow/art/`）。

## 1. 正式服图集裁切结果（`retail/`）

| 文件 | 图集成员名 | 图集坐标 (x, y) | 尺寸 | 作用 |
|---|---|---|---|---|
| `modern-alert-background.png` | `ui-achievement-alert-background` | (640, 174) | 310×101 | **弹窗底框**：银灰金属细边 + 上下金色卷叶藤蔓 + 半透明暖色内衬；比 300 宽的提示框左右各宽 5px |
| `modern-iconframe.png` | `ui-achievement-iconframe` | (110, 518) | 74×74 | 左侧图标金属方框，画在图标**之上**（OVERLAY） |
| `modern-shield-2.png` | `ui-achievement-shield-2` | (110, 710) | 62×55 | 右侧带金翼的盾牌（有积分成就用） |
| `modern-glow-glow.png` | `ui-achievement-glow-glow` | (1, 1) | 400×171 | 解锁瞬间的叠加发光团（ADD，黑底 = 中性） |
| `modern-shine.png` | `ui-achievement-glow-shine` | (1, 866) | 67×85 | 斜向扫光光柱（ADD） |
| `modern-bling.png` | `ui-achievement-bling` | (1, 464) | 107×107 | 图标花环，模板里有但正式服 Lua 未使用，未接入 |
| `modern-mini-background.png` | `ui-achievement-alert-background-mini` | (1, 378) | 256×84 | 进度提示条底框，仅备用 |
| `modern-mini-glow.png` | `ui-achievement-alert-background-mini-glow` | (1, 174) | 314×136 | 进度提示条发光，仅备用 |
| `achievementtoast-1024-atlas.png` | `achievementtoast` 整张图集 | — | 1024×1024 | 裁切前的原图 |

其余成员（公会版 `ui-achievement-guild-*`、`ui-achievement-shield-1`、`ui-achievement-shield-nopoints`
及去饱和版本）坐标记录在 wago.tools 导出的 `UiTextureAtlasMember.csv` 中（未随本仓库附带）。

## 2. 正式服布局（300×101，来自 live 分支源码）

`AlertFrameSystems.xml`（`AchievementAlertFrameTemplate`）与 `AlertFrameSystems.lua`
（`AchievementAlertFrame_SetUp`）：

- 整个提示框：**300×101**，锚点 `BOTTOM`，`y = 128`
- 底框 `Background`：`ui-achievement-alert-background`，居中（310×101，左右各溢出 5px）
- 小标题「获得成就」(ACHIEVEMENT_UNLOCKED)：`TOP (7, -23)`，宽 200 高 12 居中，`GameFontBlackTiny`（纯黑）
- 成就名 `Name`：锚在标题底部（top 35），155×36，居中，`maxLines=2`，`GameFontHighlight`（白色）
- 图标 `Icon`：容器 78×75，`TOPLEFT (-4, -15)`；图标贴图 52×52 居中
  → 框左上角坐标 (9, 26.5)；图标框覆盖层 74×74，`CENTER (-1, 1)` → (2, 14.5)，画在图标之上
- 盾牌 `Shield`：容器 64×64，`TOPRIGHT (-8, -15)`；盾牌贴图 `ui-achievement-shield-2` 62×55，
  `TOPRIGHT (1, -6)` → 框左上角坐标 (236, 21)；积分数值 `CENTER (2, -2)` → 框坐标 (267, 49)
- 解锁光团 `glow`：`ui-achievement-glow-glow` 400×171 居中，ADD，0.2s 淡入 / 0.5s 淡出
- 扫光 `shine`：`ui-achievement-glow-shine` 67×85，`BOTTOMLEFT (0, 8)`，0.85s 内向右平移 240px，
  0.35s 起淡出
- 动效：0.2s 淡入；停留 4.05s；再用 1.5s 淡出

插件里的卡片直接采用 310×101 这张底框（框内坐标 = 官方坐标 + 5px），所有数值都按上表定位。

## 3. 光效贴图的处理

`modern-glow-glow.png` / `modern-shine.png` 是 ADD 混合贴图：alpha 恒为 255，靠 RGB 亮度表达强弱
（黑色 = 不叠加）。浏览器里对带动画的伪元素做 `mix-blend-mode` 会被合成层隔离、变成不透明黑块，
所以 `wow/make_glow_alpha.py` 把「最亮通道」当作 alpha，重新输出为白色带透明度的 PNG
（`wow/art/wow-glow.png` 400×171、`wow/art/wow-shine.png` 67×85），再用普通混合叠在最上层。

## 4. 素材是怎么找到的

1. 先确认用户截图对应的是正式服新版提示条（细银边 + 透明缝隙 + 金翼盾），而不是 2017 年 7.3.5 的
   金铜厚框。正式服 Lua 使用 `SetAtlas("ui-achievement-...")`，由此定位到图集 `achievementtoast`。
2. wago.tools 检索：`https://wago.tools/api/files?search=achievement`（需带浏览器 UA），找到
   `interface/achievementframe/achievementtoast.blp` → FileDataID 4035524；CASC 下载
   `https://wago.tools/api/casc/4035524`（1,049,748 字节）。
3. 图集区域来自 wago.tools DB2 导出（build 12.1.7.71586）：
   `db2/UiTextureAtlasMember/csv`、`db2/UiTextureAtlas/csv`、`db2/UiTextureAtlasElement/csv`，
   保存为本地 CSV（未随仓库附带）。按成员名查坐标与宽高，直接从 1024 PNG 裁切。
4. 布局坐标来自 `Gethe/wow-ui-source` 的 `live` 分支：
   `Interface/AddOns/Blizzard_FrameXML/Mainline/AlertFrameSystems.lua`、
   `Interface/AddOns/Blizzard_FrameXML/Mainline/AlertFrameSystems.xml`；字体定义来自
   `Blizzard_Fonts_Shared/Shared/Fonts.xml`、`GameFontStyles.xml`（简中字体为 `ARKai_T.ttf`，
   小标题 9px，名字 15px）。

## 5. 7.3.5 旧版素材（仅有记录，未随仓库附带）

早期曾按 7.3.5（build 26972）的独立贴图做过一版 300×88 的金铜厚框复刻（FileDataID 130650 /
130656 / 130666 / 235410 / 235399 / 130651，文件名 `UI-Achievement-Alert-Background` 等）。
这些归档文件（BLP/PNG 裁切、解码脚本与对照图）没有放进本公开仓库；如需复刻经典旧世风格，
可按同样的办法用 wago.tools 取回对应 FileDataID 的贴图自行还原。

## 6. 目录

```
wow/original/
├─ retail/                     正式服图集裁切（当前主题使用）
└─ SOURCES.md                  本文件
```
