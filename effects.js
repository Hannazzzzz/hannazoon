// Effects on the homepage mosaic, adapted from the effects lab (hannazoon.com/lab/, built by lab.py).
// Each letter has its own effect: H New text (8), A Crumble (1), N Scatter and settle (14),
// Z Confetti (26), O 3D (15). Hover with a mouse or pen for a small effect; press and hold
// (touch too) for a bigger one, which fades away when you let go.
// Keypad (sound layer): with the speaker on, typing a letter, or pressing a letter in the mosaic, plays
// the tone of its key on a 90s phone keypad. Effect 14 and the keypad are inspired by Rick Rubin's
// The Way of Code.
//
// The page works the same without this script. It only changes decorative characters: links
// are never moved, hidden or changed. Visual effects are off when the device asks for reduced motion.
(() => {
"use strict";
const CW = 0.6;                                      // character width relative to its height
const RM = matchMedia("(prefers-reduced-motion: reduce)");
let motion = !RM.matches;
const clamp = v => Math.min(1, Math.max(0, v));
const rnd = s => s[Math.floor(Math.random() * s.length)];
const col = n => "c" + (((Math.floor(n) % 8) + 8) % 8), rc = () => "c" + Math.floor(Math.random() * 8);
const dist = (x, p) => Math.hypot((x.c + .5 - p.c) * CW, x.r + .5 - p.r);
const tex = x => ". "[(x.r + x.c) % 2];             // the dotted background under a letter cell
const SHADOW = [[1, 1], [1, 2], [0, 1], [0, 2]];     // as SHADOW_OFFSETS in build.py

// --- Sound: the keypad -------------------------------------------------------------------------
// The standard phone keypad tones (DTMF). Letters sit on the keys as on a 90s phone (2 = ABC ...
// 9 = WXYZ), so letters on the same key share a tone. A tone lasts as long as the key is held.
const PAD = ["ABC", "DEF", "GHI", "JKL", "MNO", "PQRS", "TUV", "WXYZ"];
const LOW = [697, 697, 770, 770, 770, 852, 852, 852], HIGH = [1336, 1477, 1209, 1336, 1477, 1209, 1336, 1477];
let ctx = null, master = null, sound = false;
const tones = {};
function play(L) {
  if (!sound || !ctx || tones[L]) return;
  const k = PAD.findIndex(keys => keys.includes(L)); if (k < 0) return;
  const t = ctx.currentTime, g = ctx.createGain();
  g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(0.18, t + 0.005); g.connect(master);
  const os = [LOW[k], HIGH[k]].map(f => { const o = ctx.createOscillator(); o.type = "sine"; o.frequency.value = f;
    o.connect(g); o.start(t); return o; });
  const h = tones[L] = {g, os, t};
  setTimeout(() => { if (tones[L] === h) stopTone(L); }, 4000);   // never longer than 4 seconds
}
function stopTone(L) {
  const h = tones[L]; if (!h) return; delete tones[L];
  const t = Math.max(ctx.currentTime, h.t + 0.08);                  // a quick press still gives a short beep
  h.g.gain.setValueAtTime(0.18, t); h.g.gain.linearRampToValueAtTime(0.0001, t + 0.01);
  h.os.forEach(o => o.stop(t + 0.02));
}
const holds = new Map();                                            // who is holding which tone
function press(id, L) { if (holds.has(id)) return; holds.set(id, L); play(L); }
function lift(id) { const L = holds.get(id); if (L === undefined) return; holds.delete(id); stopTone(L); }
document.addEventListener("keydown", e => {
  if (e.metaKey || e.ctrlKey || e.altKey || e.repeat || !/^[a-z]$/i.test(e.key)) return;
  if (e.target.closest && e.target.closest("input, textarea, select, [contenteditable]")) return;
  press("k" + e.key.toUpperCase(), e.key.toUpperCase());
});
document.addEventListener("keyup", e => { if (/^[a-z]$/i.test(e.key)) lift("k" + e.key.toUpperCase()); });

// Speaker button, top right (off by default)
const ICON_OFF = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M17 9l5 6M22 9l-5 6"/></svg>';
const ICON_ON = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M16.5 8.5a5 5 0 0 1 0 7M19.5 5.5a9 9 0 0 1 0 13"/></svg>';
const sb = document.createElement("button");
sb.type = "button"; sb.className = "sound"; sb.setAttribute("aria-label", "Sound");
const showSound = () => { sb.setAttribute("aria-pressed", sound); sb.title = sound ? "Sound on" : "Sound off"; sb.innerHTML = sound ? ICON_ON : ICON_OFF; };
showSound();
sb.addEventListener("click", () => {
  sound = !sound;
  if (sound && !ctx) { ctx = new (window.AudioContext || window.webkitAudioContext)();
    master = ctx.createGain(); master.gain.value = 0.6; master.connect(ctx.destination); }
  if (sound && ctx.state === "suspended") ctx.resume();
  if (!sound) [...holds.keys()].forEach(lift);
  showSound();
});
document.body.appendChild(sb);

// --- The grid ----------------------------------------------------------------------------------
// build.py writes four versions of the mosaic and CSS shows one. The visible one is split into one
// span per decorative character the first time it shows.
const M = new Map();
function hydrate(pre) {
  const grid = []; let row = [];
  for (const node of [...pre.childNodes]) {
    if (node.nodeType === 3) {                                       // text between rows: "\n"
      for (let i = 1; i < node.data.split("\n").length; i++) { grid.push(row); row = []; }
      continue;
    }
    const deco = node.tagName === "SPAN" && node.getAttribute("aria-hidden") === "true";
    const text = node.textContent, k = node.className;
    if (!deco) { for (const ch of text) row.push({r: grid.length, c: row.length, ch, k: "", el: null}); continue; }
    node.className = "fx-run"; node.textContent = "";
    for (const ch of text) { const el = document.createElement("span"); el.className = k; el.textContent = ch;
      node.appendChild(el); row.push({r: grid.length, c: row.length, ch, k, el, cc: ch, ck: k, hue: Math.random() * 8}); }
  }
  grid.push(row);
  const rows = grid.length, cols = Math.max(...grid.map(r => r.length));
  const at = (r, c) => (grid[r] && grid[r][c]) || null;
  let firstLink = rows;
  grid.forEach((line, r) => { if (r < firstLink && line.some(x => !x.el)) firstLink = r; });
  const m = {pre, grid, rows, cols, at, maxRow: Math.max(0, firstLink - 2), letters: []};
  for (const part of (pre.dataset.letters || "").split(";")) {
    if (!part) continue;
    const [ch, r0, r1, c0, c1] = part.split(","), b = {ch, r0: +r0, r1: +r1, c0: +c0, c1: +c1};
    b.cells = []; for (let r = b.r0; r < b.r1; r++) for (let c = b.c0; c < b.c1; c++) { const x = at(r, c); if (x && x.k === "i") b.cells.push(x); }
    const own = new Set();
    b.cells.forEach(x => SHADOW.forEach(([dr, dc]) => { const y = at(x.r + dr, x.c + dc); if (y && y.k === "m") own.add(y); }));
    b.shadow = [...own];
    b.sc = (b.r1 - b.r0) / 20;                                       // size compared with the lab's letter
    b.S = {hp: null, pp: null, held: false, amp: 0, hov: 0};
    const make = EFFECTS[ch]; if (!make || !b.cells.length) continue;
    b.fx = make(b, m);
    m.letters.push(b);
  }
  m.letters.sort((p, q) => (p.ch === "Z") - (q.ch === "Z"));     // confetti is drawn on top
  listen(m);
  M.set(pre, m);
  return m;
}

// --- Drawing: every frame the effects paint into a fresh layer; anything not painted goes back ---
let painted = new Map(), moved = new Map(), prevPainted = new Map(), prevMoved = new Map();
const paint = (x, ch, k) => { if (x && x.el) painted.set(x, [ch, k]); };
const move = (x, tf) => { if (x && x.el && tf) moved.set(x, tf); };
function show(x, ch, k) {
  if (x.cc !== ch) { x.el.textContent = ch; x.cc = ch; }
  if (x.ck !== k) { x.el.className = x.mv ? k + " mv" : k; x.ck = k; }
}
let running = null;
function frame() {
  const now = performance.now(); let busy = false;
  for (const m of M.values()) for (const b of m.letters) {
    const S = b.S;
    S.amp = S.held ? Math.min(1, S.amp + .08) : Math.max(0, S.amp - .025);
    S.hov = S.hp ? Math.min(1, S.hov + .08) : Math.max(0, S.hov - .05);
    const going = motion && b.fx(now, S);
    if (going || S.hp || S.held || S.amp || S.hov) busy = true;
  }
  for (const [x] of prevPainted) if (!painted.has(x)) show(x, x.ch, x.k);
  for (const [x, [ch, k]] of painted) show(x, ch, k);
  for (const [x] of prevMoved) if (!moved.has(x)) { x.el.style.transform = ""; x.tf = ""; }
  for (const [x, tf] of moved) if (x.tf !== tf) { x.el.style.transform = tf; x.tf = tf; }
  [prevPainted, painted] = [painted, prevPainted]; painted.clear();
  [prevMoved, moved] = [moved, prevMoved]; moved.clear();
  running = busy ? requestAnimationFrame(frame) : null;
}
const wake = () => { if (!running) running = requestAnimationFrame(frame); };

// --- Input -------------------------------------------------------------------------------------
function listen(m) {
  const pre = m.pre;
  const pos = e => { const b = pre.getBoundingClientRect();
    return {c: (e.clientX - b.left) / b.width * m.cols, r: (e.clientY - b.top) / b.height * m.rows}; };
  const letterAt = p => m.letters.find(b => p.r >= b.r0 - 1 && p.r < b.r1 + 1 && p.c >= b.c0 - 1 && p.c < b.c1 + 2);
  const mouse = e => e.pointerType === "mouse" || e.pointerType === "pen";
  let holding = null;
  pre.addEventListener("pointermove", e => {
    const p = pos(e), over = mouse(e) && !e.target.closest("a") ? letterAt(p) : null;
    m.letters.forEach(b => { b.S.hp = b === over ? p : null; });
    if (holding) holding.S.pp = p;
    if (over || holding) wake();
  });
  pre.addEventListener("pointerleave", () => m.letters.forEach(b => { b.S.hp = null; }));
  pre.addEventListener("pointerdown", e => {
    if (e.target.closest("a") || (e.pointerType === "mouse" && e.button !== 0)) return;
    const p = pos(e), b = letterAt(p); if (!b) return;
    holding = b; b.S.held = true; b.S.pp = p; if (mouse(e)) b.S.hp = p;
    if (b.down && motion) b.down(p);
    press("p", b.ch);
    try { pre.setPointerCapture(e.pointerId); } catch (err) {}
    wake();
  });
  const up = () => { if (holding) { holding.S.held = false; holding = null; } lift("p"); };
  ["pointerup", "pointercancel", "lostpointercapture"].forEach(ev => pre.addEventListener(ev, up));
  pre.addEventListener("contextmenu", e => { if (!e.target.closest("a")) e.preventDefault(); });
}
window.addEventListener("blur", () => { [...holds.keys()].forEach(lift); for (const m of M.values()) m.letters.forEach(b => { b.S.held = false; b.S.hp = null; }); });

// --- The effects -------------------------------------------------------------------------------
// Each takes a letter (b) and its grid (m) and returns frame(now, S), which paints this frame
// and returns true while it still has something to show. S: hp = hover point (mouse or pen),
// hov = hover strength, held / pp = press and hold point, amp = hold strength (fades after release).
const EFFECTS = {

  // 8 New text
  H(b) {
    const WORDS = ["HELLO!", "HEJ!", "HI THERE!", "WELCOME!", "HOLA!", "BONJOUR!"], HID = "HELLO!", L = b.cells.length;
    const rad = 3.2 * Math.max(b.sc, .7);
    let typed = 0, word = WORDS[0];
    return (now, S) => {
      if (S.held && typed === 0) word = rnd(WORDS);
      typed = clamp(typed + (S.held ? .025 : -.03));
      const n = Math.floor(typed * L), sh = Math.floor(now / 250);
      b.cells.forEach((x, i) => {
        if (S.hp && !S.held && dist(x, S.hp) < rad) paint(x, HID[(i + sh) % HID.length], col(x.hue + sh));
        else if (i < n) paint(x, word[i % word.length], col(x.hue + now / 300)); });
      return typed > 0; };
  },

  // 1 Crumble: the pile lands on the letter's own bottom row
  A(b, m) {
    const cols = {};
    b.cells.forEach(x => { x.mv = true; x.el.classList.add("mv"); (cols[x.c] = cols[x.c] || []).push(x); });
    Object.values(cols).forEach(list => list.sort((p, q) => q.r - p.r)
      .forEach((x, i) => { x.dest = b.r1 - 1 - i; x.delay = Math.random() * .4; x.sag = 0; }));
    const rad = 2.5 * Math.max(b.sc, .7);
    let p = 0;
    return (now, S) => {
      p = clamp(p + (S.held ? .022 : -.022));
      let busy = p > 0;
      if (p > 0) { b.cells.forEach(x => paint(x, tex(x), "f")); }
      b.cells.forEach(x => {
        x.sag += ((S.hp && p === 0 && dist(x, S.hp) < rad ? 1 : 0) - x.sag) * .15;
        if (x.sag > .02) busy = true; else x.sag = 0;
        if (x.sag && p === 0) {
          const turn = x.sag * ((x.c % 2 ? 25 : -25) + Math.sin(now / 150 + x.c) * 10);
          move(x, `translateY(${(x.sag * .75).toFixed(2)}em) rotate(${turn.toFixed(0)}deg)`);
          if (x.sag > .3) paint(x, x.ch, col(x.hue)); }
        if (p > 0) { let q = clamp((p - x.delay) / (1 - x.delay)); q = q * q;
          paint(m.at(Math.round(x.r + (x.dest - x.r) * q), x.c), x.ch, col(x.hue + now / 200)); } });
      return busy; };
  },

  // 14 Scatter and settle (inspired by The Way of Code, chapter 22). Offsets in lab pixels (12px text).
  N(b, m) {
    const CWp = 7.2, RH = 12, f0 = Math.max(b.sc, .6);
    b.cells.forEach(x => { x.mv = true; x.el.classList.add("mv"); x.ox = x.oy = x.vx = x.vy = 0; x.col = "i"; });
    let lastH = 0;
    return (now, S) => { let busy = false;
      const px = parseFloat(getComputedStyle(m.pre).fontSize) / 12;
      if (S.hp && !S.held && now - lastH > 90) { lastH = now;
        b.cells.forEach(x => { const d = dist(x, S.hp);
          if (d < 3 * Math.max(b.sc, .7) && Math.abs(x.ox) + Math.abs(x.oy) < 4) {
            const a = Math.atan2((x.r + .5 - S.hp.r) * RH, (x.c + .5 - S.hp.c) * CWp) + (Math.random() - .5) * 1.2, f = 1 + Math.random() * 2;
            x.vx += Math.cos(a) * f; x.vy += Math.sin(a) * f; } }); }
      b.cells.forEach(x => {
        if (S.amp > 0 && S.pp) { const dx = (x.c + .5 - S.pp.c) * CWp, dy = (x.r + .5 - S.pp.r) * RH, d = Math.hypot(dx, dy) || 1;
          const f = S.amp * .8 * f0 / (1 + d / 60);
          x.vx += dx / d * f + (Math.random() - .5) * S.amp * f0; x.vy += dy / d * f + (Math.random() - .5) * S.amp * f0; }
        x.vx = (x.vx - x.ox * 0.012) * 0.92; x.vy = (x.vy - x.oy * 0.012) * 0.92;
        x.ox += x.vx; x.oy += x.vy;
        // stay above the links and inside the screen
        x.oy = Math.min(Math.max(x.oy, -x.r * RH), (m.maxRow - x.r) * RH);
        x.ox = Math.min(Math.max(x.ox, -x.c * CWp), (m.cols - 1 - x.c) * CWp);
        if (Math.abs(x.ox) + Math.abs(x.oy) > 0.3 || Math.abs(x.vx) + Math.abs(x.vy) > 0.05) busy = true;
        else { x.ox = x.oy = x.vx = x.vy = 0; x.col = "i"; }
        if (x.ox || x.oy) move(x, `translate(${(x.ox * px).toFixed(1)}px,${(x.oy * px).toFixed(1)}px)`);
        if (Math.abs(x.ox) + Math.abs(x.oy) > 3) { if (x.col === "i") x.col = rc(); paint(x, x.ch, x.col); } });
      return busy; };
  },

  // 26 Confetti: cannons at the letter's lower corners; it flies over the whole mosaic, never over a link
  Z(b, m) {
    const BITS = "*+x~o.,'`^%#@&=:;", parts = [], MAX = 6000;
    const add = (n, r, c, spread, up, cap = MAX) => { for (let i = 0; i < n && parts.length < cap; i++) {
      const a = -Math.PI / 2 + (Math.random() - .5) * spread, v = up * (0.4 + Math.random() * 0.8);
      parts.push({r, c, vr: Math.sin(a) * v, vc: Math.cos(a) * v * 1.6, ch: rnd(BITS), k: rc(), ph: Math.random() * 6}); } };
    b.down = p => {                                                  // a press sends a shockwave and a burst
      parts.forEach(q => { const dr = q.r - p.r, dc = (q.c - p.c) * CW, d = Math.hypot(dr, dc) || .1;
        const k = Math.min(3, 6 / d); q.vr += dr / d * k; q.vc += dc / d * k / CW; });
      add(1500, p.r, p.c, 6.3, 1.2, MAX * 3); };
    const done = new Set();
    return (now, S) => {
      if (S.held) { add(45, b.r1, b.c0 - 1, 1.0, 1.1); add(45, b.r1, b.c1, 1.0, 1.1); add(40, S.pp.r, S.pp.c, 6.3, 0.9); }
      else if (S.hp) add(3, S.hp.r, S.hp.c, 6.3, 0.3);
      done.clear();
      for (let i = parts.length - 1; i >= 0; i--) { const q = parts[i];
        q.vr += 0.018; q.vr *= 0.985; q.vc *= 0.985; q.vc += Math.sin(now / 120 + q.ph) * 0.02;
        q.r += q.vr; q.c += q.vc;
        if (q.r > m.rows + 1 || q.c < -2 || q.c > m.cols + 2) { parts.splice(i, 1); continue; }
        const x = q.r >= 0 && q.c >= 0 ? m.at(Math.floor(q.r), Math.floor(q.c)) : null;
        if (x && x.el && !done.has(x)) { done.add(x); paint(x, q.ch, q.k); }   // newest on top
        if (Math.random() < 0.05) q.ch = rnd(BITS); }                          // flutter
      return parts.length > 0; };
  },

  // 15 3D: the letter turns around its own centre and keeps its size. Its sides are in mixed colours,
  // so a hover tilt shows a glimpse of them
  O(b, m) {
    const W = CW, cr = (b.r0 + b.r1) / 2, cc = (b.c0 + b.c1) / 2, hr = (b.r1 - b.r0) / 2, hc = (b.c1 - b.c0) / 2;
    const DEPTH = Math.max(1, Math.round(4 * b.sc) / 2), F = 45 * Math.max(b.sc, .5);
    const pts = [];                                                  // the letter as a solid block: front, sides and back
    b.cells.forEach(x => { for (let sy = 0; sy < 2; sy++) for (let sx = 0; sx < 2; sx++)
      for (let z = -DEPTH; z <= DEPTH; z += 0.5) pts.push({X: (x.c + .25 + sx * .5 - cc) * W, Y: x.r + .25 + sy * .5 - cr, Z: z,
        ch: x.ch, face: Math.abs(z) === DEPTH, k: rc()}); });
    const zb = new Map(), hit = new Map();
    let pop = 0, spin = 0, tx = 0, ty = 0;
    return (now, S) => {
      pop = clamp(pop + (S.held ? 0.04 : -0.04));
      if (S.held) spin += 0.025 * pop;
      else spin = Math.atan2(Math.sin(spin), Math.cos(spin)) * 0.9;            // turn back to face the front
      const wob = Math.sin(now / 900) * 0.45 * pop;
      ty += ((S.hp && !S.held ? clamp((S.hp.c - cc) / hc / 2 + .5) * 2 - 1 : 0) * .55 - ty) * .1;
      tx += ((S.hp && !S.held ? -(clamp((S.hp.r - cr) / hr / 2 + .5) * 2 - 1) : 0) * .4 - tx) * .1;
      if (!S.held && !S.hp && pop === 0 && Math.abs(spin) < 0.01 && Math.abs(tx) + Math.abs(ty) < 0.005) { spin = tx = ty = 0; return false; }
      const AY = spin + ty, AX = wob + tx;
      const cy = Math.cos(AY), sy = Math.sin(AY), cx = Math.cos(AX), sx = Math.sin(AX);
      zb.clear(); hit.clear();
      for (const q of pts) {
        let x = q.X * cy + q.Z * sy, z = -q.X * sy + q.Z * cy;                  // turn around the vertical axis
        const y = q.Y * cx - z * sx; z = q.Y * sx + z * cx;                      // tilt
        const k = (F - DEPTH) / (F + z);                                         // perspective; the front face keeps its size
        const r = Math.floor(cr + y * k), c = Math.floor(cc + x * k / W);
        if (r < 0 || c < 0 || r > m.maxRow || c >= m.cols) continue;
        const i = r * m.cols + c; if (!zb.has(i) || z < zb.get(i)) { zb.set(i, z); hit.set(i, q); } }
      b.cells.forEach(x => paint(x, tex(x), "f")); b.shadow.forEach(x => paint(x, tex(x), "f"));
      for (const [i, q] of hit) paint(m.at(Math.floor(i / m.cols), i % m.cols), q.ch, q.face ? "i" : q.k);
      return true; };
  },
};

// --- Start: hydrate the visible mosaic now, and another one if the screen changes shape ----------
function visible() {
  for (const pre of document.querySelectorAll("pre.mosaic")) if (getComputedStyle(pre).display !== "none") return pre;
  return null;
}
function check() { const pre = visible(); if (pre && !M.has(pre)) hydrate(pre); }
check();
addEventListener("resize", check);
RM.addEventListener("change", () => { motion = !RM.matches; if (!motion) { for (const m of M.values()) m.letters.forEach(b => { b.S.hp = null; b.S.held = false; b.S.amp = b.S.hov = 0; }); } wake(); });
})();
