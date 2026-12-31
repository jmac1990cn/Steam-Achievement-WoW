// Smoke-test the patched bundle off-device: load it in a VM with Decky/Steam
// stubs, render the WoW toast through the real component, and dump an HTML
// page that uses the exact CSS the plugin generates.
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const root = __dirname;
const bundlePath = path.join(root, 'build', 'Achievement Customizer', 'dist', 'index.js');
const code = fs.readFileSync(bundlePath, 'utf8').replace(/^export \{[^\n]*\};?\s*$/m, '').replace(/^import [^\n]*;?\s*$/gm, '');

const api = {
  _version: 2,
  callable: (name) => () => Promise.resolve(name === 'get_settings' ? { preset: 'wow' } : {}),
  addEventListener: () => {},
  removeEventListener: () => {},
  toaster: { toast: () => {} },
};

const windowStub = {
  __DECKY_SECRET_INTERNALS_DO_NOT_USE_OR_YOU_WILL_BE_FIRED_deckyLoaderAPIInit: { connect: () => api },
  addEventListener: () => {},
  removeEventListener: () => {},
  matchMedia: () => ({ matches: false }),
};

const sandbox = {
  window: windowStub,
  console,
  setTimeout,
  clearTimeout,
  setInterval,
  clearInterval,
  Promise,
  Date,
  Math,
  JSON,
  globalThis: {},
};
sandbox.globalThis = sandbox;
sandbox.SP_REACT = {
  useMemo: (fn) => fn(),
  useRef: () => ({ current: null }),
  useState: (init) => [typeof init === 'function' ? init() : init, () => {}],
  useLayoutEffect: () => {},
  useEffect: () => {},
  createElement: (...args) => args,
};
sandbox.SP_JSX = {
  jsx: (type, props) => ({ type, props }),
  jsxs: (type, props) => ({ type, props }),
  Fragment: 'Fragment',
};
sandbox.DFL = {};

vm.createContext(sandbox);
vm.runInContext(
  code +
    '\n;globalThis.__test = { sanitizeSettings, buildToastCss, PRESETS, PRESET_NAMES, ' +
    'DEFAULT_SETTINGS, PRESET_OPTIONS, AchievementToast, rarityTier, Panel };',
  sandbox,
  { filename: 'index.js' }
);

const T = sandbox.__test;
if (!T.PRESET_NAMES.includes('wow')) throw new Error('wow missing from PRESET_NAMES');
if (!T.PRESET_OPTIONS.some((o) => o.data === 'wow')) throw new Error('wow missing from PRESET_OPTIONS');
if (!T.PRESETS.wow) throw new Error('wow missing from PRESETS');

const wowSettings = T.sanitizeSettings({ ...T.PRESETS.wow, preset: 'wow', duration: 6000 });
if (wowSettings.preset !== 'wow') throw new Error('sanitize dropped the wow preset');

const cssNone = T.buildToastCss(wowSettings, 'none');
if (!cssNone.includes('.ac-wow .ac-card')) throw new Error('wow CSS was not appended for the wow preset');
if (cssNone.includes('__ART:')) throw new Error('unresolved art token in wow CSS');
if (!cssNone.includes('data:image/png;base64,')) throw new Error('replica art not inlined');
if (!cssNone.includes('alert-glow') && !cssNone.includes('acw-glow')) throw new Error('glow animation missing');
if (cssNone.includes('.ac-rare .ac-card')) throw new Error('unexpected rarity CSS for tier none');

// Other presets must not get the WoW sheet.
const xbox = T.sanitizeSettings({ ...T.PRESETS.xbox, preset: 'xbox' });
const cssXbox = T.buildToastCss(xbox, 'none');
if (cssXbox.includes('.ac-wow')) throw new Error('wow CSS leaked into the xbox preset');
console.log('CSS check OK  wow:', cssNone.length, 'chars  xbox:', cssXbox.length, 'chars');

// Chinese localization: panel, option lists, demo samples and QAM header.
for (const needle of ['title: "预览"', 'title: "测试弹窗"', 'title: "音效"', 'label: "预设"',
  'children: "恢复默认设置"', "children: \"成就定制器\"", "name: '成就定制器'",
  "label: '鎏金'", "label: '自定义'", "label: '圆角方形'", "label: '直角'",
  "label: '跟随 Steam 默认位置'", "label: 'Steam 默认音效'", "label: '钟铃'",
  "none: '成就已解锁'", "name: '神射手'", "'成就进度'"]) {
  if (!code.includes(needle)) throw new Error('localization missing: ' + needle);
}
for (const stale of ['title: "Preview"', 'title: "Reset"', 'children: "Reset to Default"',
  'label: "Preset"', "aucun son joué", "label: 'Gold' }", 'name: \'Collector\'']) {
  if (code.includes(stale)) throw new Error('untranslated string left: ' + stale);
}
console.log('Localization check OK');

// --- Minimal JSX -> HTML renderer (enough for the toast tree) ---------------
const STYLE_PROPS = new Set(['color', 'width', 'height', 'background', 'backgroundColor', 'display', 'alignItems', 'gap', 'fontSize', 'opacity', 'padding', 'margin']);
function esc(s) {
  return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}
function render(node) {
  if (node == null || node === false || node === true) return '';
  if (typeof node === 'string' || typeof node === 'number') return esc(node);
  if (Array.isArray(node)) return node.map(render).join('');
  if (typeof node.type === 'function') return render(node.type(node.props || {}));
  if (node.type === 'Fragment') return render(node.props.children);
  if (node.type === 'style') return `<style>${node.props.children}</style>`;
  if (typeof node.type !== 'string') return render(node.props?.children);
  const { children, ...rest } = node.props || {};
  let attrs = '';
  for (const [k, v] of Object.entries(rest)) {
    if (v == null || typeof v === 'function' || k === 'key' || k === 'ref') continue;
    if (k === 'className') attrs += ` class="${esc(v)}"`;
    else if (k === 'style' && typeof v === 'object') {
      const s = Object.entries(v)
        .filter(([prop]) => STYLE_PROPS.has(prop) || prop.startsWith('--'))
        .map(([prop, val]) => `${prop.replace(/[A-Z]/g, (m) => '-' + m.toLowerCase())}:${val}`)
        .join(';');
      attrs += ` style="${esc(s)}"`;
    } else if (k === 'children') continue;
    else if (v === true) attrs += ` ${k}`;
    else attrs += ` ${k}="${esc(v)}"`;
  }
  return `<${node.type}${attrs}>${render(children)}</${node.type}>`;
}

// --- Panel smoke render: mock the Decky UI components and check that the
// localized Quick Access panel builds without throwing, then dump a mock page.
const h = (type, props) => ({ type, props });
const frag = (children) => h('Fragment', { children });
sandbox.DFL.PanelSection = (p) => h('div', { className: 'sec', children: [h('div', { className: 'sec-title', children: p.title }), p.children] });
sandbox.DFL.PanelSectionRow = (p) => h('div', { className: 'row', children: p.children });
sandbox.DFL.ButtonItem = (p) => h('div', { className: 'btn', children: frag([h('div', { className: 'btn-label', children: p.children }), p.description ? h('div', { className: 'desc', children: p.description }) : null]) });
sandbox.DFL.DropdownItem = (p) => h('div', { className: 'field', children: frag([h('div', { className: 'lbl', children: p.label }),
  h('div', { className: 'dd', children: (p.rgOptions.find((o) => o.data === p.selectedOption) || {}).label || '' }),
  p.description ? h('div', { className: 'desc', children: p.description }) : null]) });
sandbox.DFL.ToggleField = (p) => h('div', { className: 'field', children: frag([h('div', { className: 'lbl', children: p.label }),
  p.description ? h('div', { className: 'desc', children: p.description }) : null]) });
sandbox.DFL.SliderField = (p) => h('div', { className: 'field', children: frag([h('div', { className: 'lbl', children: p.label }),
  p.description ? h('div', { className: 'desc', children: p.description }) : null,
  h('div', { className: 'desc', children: String(p.value) + (p.valueSuffix || '') })]) });
sandbox.DFL.findClassModule = () => ({});
sandbox.DFL.ColorPickerModal = () => null;
sandbox.DFL.showModal = () => {};
sandbox.DFL.staticClasses = { Title: 'title' };
async function smokePanel() {
  // Mini hooks runtime so Panel can load settings, run effects and re-render.
  const timers = [];
  let states = [];
  let effects = [];
  let idx = 0;
  const realSetInterval = sandbox.setInterval;
  const realClearInterval = sandbox.clearInterval;
  const realReact = sandbox.SP_REACT;
  sandbox.setInterval = (fn) => { timers.push(fn); return timers.length; };
  sandbox.clearInterval = () => {};
  sandbox.SP_REACT = {
    useState(init) {
      const i = idx++;
      if (!(i in states)) states[i] = typeof init === 'function' ? init() : init;
      const set = (v) => { states[i] = typeof v === 'function' ? v(states[i]) : v; };
      return [states[i], set];
    },
    useRef(init) { const i = idx++; if (!(i in states)) states[i] = { current: init }; return states[i]; },
    useMemo: (fn) => fn(),
    useLayoutEffect: (fn) => effects.push(fn),
    useEffect: (fn) => effects.push(fn),
    createElement: (...args) => args,
  };
  const renderOnce = () => { idx = 0; effects = []; return T.Panel(); };
  renderOnce();                           // first pass: loaded === false
  effects.forEach((fn) => fn());
  try {
    for (let i = 0; i < 4; i++) await Promise.resolve();
    const panelTree = renderOnce();       // second pass: settings loaded
    const panelHtml = render(panelTree);
    for (const label of ['预览', '测试弹窗', '音效', '主题', '颜色', '样式', '特效', '位置与时长', '重置',
      '恢复默认设置', '声名远扬', '成就音效', '成就', '稀有', '极稀有', '进度', '尚未播放']) {
      if (!panelHtml.includes(label)) throw new Error('panel render missing: ' + label);
    }
    for (const stale of ['Test Toasts', 'Reset to Default', 'Achievement Sound', 'Ultra Rare']) {
      if (panelHtml.includes(stale)) throw new Error('panel still shows English: ' + stale);
    }
    const panelPage = `<!doctype html><html lang="zh"><head><meta charset="utf-8"><title>Panel mock</title>
<style>
  html, body { margin: 0; background: #1b2838; }
  body { width: 360px; padding: 10px 0 16px; font-family: "Motiva Sans", "Segoe UI", "Microsoft YaHei UI", sans-serif; color: #dcdedf; }
  .title { font: 700 18px/24px inherit; padding: 8px 16px 10px; color: #fff; }
  .sec { padding: 0 16px 4px; }
  .sec-title { font: 700 12px/18px inherit; letter-spacing: .04em; color: #8f98a0; padding: 10px 0 4px; text-transform: none; }
  .row { background: rgba(0,0,0,.25); border-radius: 4px; padding: 8px 10px; margin: 0 0 6px; }
  .field, .btn { display: flex; flex-direction: column; gap: 3px; }
  .lbl, .btn-label { font-size: 14px; color: #fff; }
  .dd { align-self: flex-start; background: #316282; color: #fff; font-size: 12px; padding: 4px 26px 4px 10px; border-radius: 3px; position: relative; }
  .dd::after { content: "▾"; position: absolute; right: 8px; opacity: .8; }
  .desc { font-size: 11px; line-height: 15px; color: #8f98a0; }
  .ac-preview { position: relative !important; left: auto !important; right: auto !important; top: auto !important; translate: none !important; width: 100% !important; animation: none !important; }
  .ac-preview * { box-sizing: border-box; }
  .ac-preview .ac-card { animation: none !important; }
  .ac-preview .ac-fill { transform: none !important; animation: none !important; }
  .ac-preview .ac-wow-fx::before, .ac-preview .ac-wow-fx::after, .ac-preview .ac-icon::before { animation: none !important; }
</style></head><body><div class="title">成就定制器</div>${panelHtml}</body></html>`;
    fs.writeFileSync(path.join(root, 'wow', 'rendered-panel.html'), panelPage);
    console.log('Panel smoke OK (' + panelHtml.length + ' chars)');
  }
  finally {
    sandbox.setInterval = realSetInterval;
    sandbox.clearInterval = realClearInterval;
    sandbox.SP_REACT = realReact;
    states = [];
  }
}

const ICON = 'data:image/svg+xml;base64,' + Buffer.from(
  "<svg xmlns='http://www.w3.org/2000/svg' width='96' height='96' viewBox='0 0 96 96'><defs><linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#1d4d1a'/><stop offset='.55' stop-color='#3f9a2a'/><stop offset='1' stop-color='#a8e046'/></linearGradient></defs><rect width='96' height='96' fill='#0d2a0c'/><rect width='96' height='96' fill='url(#g)' opacity='.85'/><path d='M14 74 C30 44 52 28 84 20 C70 44 52 64 22 80 Z' fill='#c9f26a' opacity='.9'/><path d='M18 82 C40 62 60 48 82 40' stroke='#0f3a10' stroke-width='5' fill='none' stroke-linecap='round'/><path d='M34 58 L36 40 L48 50 Z M52 46 L60 30 L68 42 Z' fill='#f2ffd0' opacity='.55'/></svg>",
  'utf8'
).toString('base64');

const samples = [
  { caption: 'unlocked / 10%', a: { appId: 1, id: 'a', name: '声名远扬', description: '在艾泽拉斯完成一项伟业，名号传遍四方', image: ICON, achieved: true, globalPercent: 10 } },
  { caption: 'rare / 4.7%', a: { appId: 1, id: 'b', name: '屠龙者', description: '击败一只巨龙并活着回来', image: ICON, achieved: true, globalPercent: 4.7 } },
  { caption: 'long english title', a: { appId: 1, id: 'c', name: 'Master of the Entirely Unnecessary Grind', description: 'Unlock every collectible across all nine regions without fast travel', image: ICON, achieved: true, globalPercent: 42.5 } },
  { caption: 'progress', a: { appId: 1, id: 'd', name: '收藏家', description: '收集 10,000 金币', image: ICON, achieved: false, globalPercent: 18, progress: { min: 0, current: 3456, max: 10000 } } },
  { caption: 'no image / fallback', a: { appId: 1, id: 'e', name: '无图成就', description: '图片缺失时使用奖章图标', image: '', achieved: true, globalPercent: 0 } },
];
const compactSample = { caption: 'compact card', a: { appId: 1, id: 'f', name: '屠龙者', description: '紧凑尺寸下的排版', image: ICON, achieved: true, globalPercent: 7.5 } };

let body = '';
let lastCss = '';
let firstHtml = '';
for (const { caption, a } of samples) {
  const tree = T.AchievementToast({ achievement: a, settings: wowSettings, mode: 'preview' });
  let html = render(tree);
  if (!firstHtml) firstHtml = html;
  if (caption.startsWith('compact')) html = html.replace('class="ac-toast ac-preview ac-wow"', 'class="ac-toast ac-preview ac-wow ac-compact"');
  if (!/ac-wow/.test(html)) throw new Error('rendered toast lacks the ac-wow class');
  if (!/获得成就|成就进度/.test(html)) throw new Error('localized eyebrow missing from rendered toast');
  const styleMatch = html.match(/<style>([\s\S]*?)<\/style>/);
  if (!styleMatch) throw new Error('style tag missing from rendered toast');
  lastCss = styleMatch[1];
  body += `<div class="sample"><div class="cap">${esc(caption)}</div>${html}</div>\n`;
}

const page = `<!doctype html><html lang="zh"><head><meta charset="utf-8"><title>Rendered from patched bundle</title>
<style>
  body { margin:0; padding:18px; background: radial-gradient(120% 90% at 50% 30%, #3b2a1c 0%, #241811 55%, #120c08 100%); font-family: "Motiva Sans","Segoe UI",Arial,sans-serif; }
  .wrap { width: 332px; padding: 14px 10px 2px; background: rgba(0,0,0,.28); border-radius: 14px; }
  .sample { margin: 0 0 26px 6px; }
  .cap { font: 600 11px/16px "Segoe UI",Arial,sans-serif; letter-spacing:.08em; color: rgba(255,220,160,.55); margin: 0 0 10px 2px; text-transform: uppercase; }
  .ac-preview { position: relative !important; left: auto; right: auto; top: auto; translate: none; width: 100%; animation: none !important; }
  .ac-preview * { box-sizing: border-box; }
  .ac-preview .ac-card { animation: none !important; }
  .ac-preview .ac-fill { transform: none !important; animation: none !important; }
  .ac-preview .ac-wow-fx::before, .ac-preview .ac-wow-fx::after,
  .ac-preview .ac-icon::before { animation: none !important; }
</style></head><body><div class="wrap">${body}</div></body></html>`;

fs.writeFileSync(path.join(root, 'wow', 'rendered.html'), page);
// second page: compact variant
const t2 = T.AchievementToast({ achievement: compactSample.a, settings: wowSettings, mode: 'preview' });
let h2 = render(t2).replace('class="ac-toast ac-preview ac-wow"', 'class="ac-toast ac-preview ac-wow ac-compact"');
fs.writeFileSync(path.join(root, 'wow', 'rendered-compact.html'), page.replace(body, `<div class="sample"><div class="cap">compact</div>${h2}</div>\n`));
// third page: freeze the flash at its peak (glow + sweep) to check the animation frame
const flashCss = `<style>
  .ac-preview .ac-wow-fx::before { opacity: .62 !important; }
  .ac-preview .ac-wow-fx::after { opacity: 1 !important; translate: 95px 0 !important; }
</style>`;
const flashPage = page.replace('</head>', flashCss + '</head>')
  .replace(body, `<div class="sample"><div class="cap">flash peak (glow + sweep)</div>${firstHtml}</div>\n`);
fs.writeFileSync(path.join(root, 'wow', 'rendered-flash.html'), flashPage);

// clean showcase (no captions) for the delivered preview image: 2x2 grid of
// real component renders at native scale, bottom-left one frozen at flash peak
{
  const one = (a) => render(T.AchievementToast({ achievement: a, settings: wowSettings, mode: 'preview' }));
  const cells = [
    one(samples[0].a),
    one(samples[3].a),
    one(samples[2].a),
    one(samples[1].a),
  ];
  const cellHtml = cells.map((h, i) => `<div class="cell c${i}">${h}</div>`).join('\n');
  const showcase = `<!doctype html><html lang="zh"><head><meta charset="utf-8"><title>WoW replica showcase</title>
<style>
  html, body { margin: 0; }
  body { width: 700px; height: 420px; overflow: hidden; background:
    radial-gradient(90% 120% at 50% 0%, #4a3320 0%, #2a1b11 48%, #120b07 100%);
    font-family: "Segoe UI", Arial, sans-serif; }
  body::after { content: ""; position: absolute; inset: 0; pointer-events: none;
    box-shadow: inset 0 0 90px 24px rgba(0,0,0,.55); }
  .grid { display: grid; grid-template-columns: 340px 340px; gap: 14px 20px; padding: 44px 20px 0; }
  .cell { position: relative; height: 150px; display: flex; align-items: center; justify-content: center; }
  .ac-preview { position: relative !important; left: auto !important; right: auto !important; top: auto !important;
    translate: none !important; width: 330px !important; height: 130px !important; animation: none !important;
    display: flex; align-items: center; justify-content: center; }
  .ac-preview * { box-sizing: border-box; }
  .ac-preview .ac-card { scale: 1 !important; animation: none !important; margin: 0 auto !important; }
  .ac-preview .ac-fill { transform: none !important; animation: none !important; }
  .ac-preview .ac-wow-fx::before, .ac-preview .ac-wow-fx::after,
  .ac-preview .ac-icon::before { animation: none !important; }
  .c1 .ac-wow-fx::before { opacity: .62 !important; }
  .c1 .ac-wow-fx::after { opacity: 1 !important; translate: 95px 0 !important; }
</style></head><body><div class="grid">${cellHtml}</div></body></html>`;
  fs.writeFileSync(path.join(root, 'wow', 'showcase.html'), showcase);
}
console.log('rendered.html written; samples:', samples.length, ' css:', lastCss.length, 'chars');
smokePanel().catch((error) => { console.error(error); process.exitCode = 1; });
