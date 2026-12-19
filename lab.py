#!/usr/bin/env python3
"""Build effects-lab.html: numbered hover effects tested on a single letter.

Usage:  python3 lab.py [LETTER]      (default A)
"""
import json
import pathlib
import sys

from build import CHAR_W, SHADOW_OFFSETS, coverage_grid

HERE = pathlib.Path(__file__).parent
COLS, ROWS = 46, 26


def letter_data(letter):
    vis_rows = ROWS * 1.15
    grid = coverage_grid([letter], COLS, ROWS, 0, vis_rows, 1.0)
    lit = [[v >= 0.5 for v in row] for row in grid]
    fill, k = "HANNAZOON", 0
    chars, kinds = [], []
    for r in range(ROWS):
        cs, ks = [], []
        for c in range(COLS):
            if lit[r][c]:
                cs.append(fill[k % len(fill)]); ks.append("i"); k += 1
            elif any(r - dr >= 0 and c - dc >= 0 and lit[r - dr][c - dc] for dr, dc in SHADOW_OFFSETS):
                cs.append("/"); ks.append("m")
            else:
                cs.append(". "[(r + c) % 2]); ks.append("f")
        chars.append("".join(cs)); kinds.append("".join(ks))
    small = coverage_grid([letter], 18, 10, 0, 10 * 1.15, 1.0)
    pts = [(r, c) for r, row in enumerate(small) for c, v in enumerate(row) if v >= 0.5]
    r0, c0 = min(r for r, _ in pts), min(c for _, c in pts)
    mini = [[r - r0, c - c0, fill[i % len(fill)]] for i, (r, c) in enumerate(pts)]
    return {"cols": COLS, "rows": ROWS, "ch": chars, "k": kinds, "charW": CHAR_W, "letter": letter, "mini": mini}


PAGE = r"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Effects lab</title>
<style>
body{margin:0;background:#fff;color:#111;font-family:"Times New Roman",Times,serif}
header{max-width:72rem;margin:0 auto;padding:2rem 1.25rem 0}
h1{font-size:1.5rem;margin:0 0 .25rem}
header p{margin:.25rem 0;font-size:1.1rem}
.grid{max-width:72rem;margin:0 auto;padding:1.5rem 1.25rem 4rem;display:grid;grid-template-columns:repeat(auto-fill,minmax(20rem,1fr));gap:2rem 1.5rem}
figure{margin:0}
figcaption{font-size:1.05rem;margin-bottom:.5rem}
figcaption b{font-size:1.3rem;margin-right:.3rem}
figcaption span{display:block;color:#555;font-size:.95rem}
pre{-webkit-touch-callout:none;margin:0;font-family:ui-monospace,"SF Mono",Menlo,Consolas,"DejaVu Sans Mono",monospace;font-size:12px;line-height:1;cursor:crosshair;user-select:none;outline:1px solid #eee;display:inline-block;overflow:hidden}
pre .row{display:block;white-space:pre}
pre span span{display:inline-block;transition:transform .15s ease-out}
.i{color:#111;font-weight:700}.m{color:#9a9a9a}.f{color:#cfcfcf}.lo{color:#c8c8c8;font-weight:700}.acc{color:#0000ee;font-weight:700}.acm{color:#7a7af0}
.waving .row{animation:wave 1.2s ease-in-out infinite}
/* colours */
.c0,.q0{color:#e6194b}.c1,.q1{color:#f58231}.c2,.q2{color:#e0b000}.c3,.q3{color:#3cb44b}.c4,.q4{color:#4363d8}.c5,.q5{color:#911eb4}.c6,.q6{color:#f032e6}.c7,.q7{color:#00a5c8}
.c0,.c1,.c2,.c3,.c4,.c5,.c6,.c7{font-weight:700}
.fixed span span{width:1ch;text-align:center;vertical-align:top}
.free span span{transition:none}
a{color:#0000ee}a:visited{color:#551a8b}
a:focus-visible,button:focus-visible{outline:3px solid #0000ee;outline-offset:2px}
button{font:inherit;font-size:1rem;background:#fff;color:#111;border:1px solid #111;border-radius:0;padding:.2rem .6rem;cursor:pointer;display:inline-flex;align-items:center;gap:.4rem}
button[aria-pressed="true"]{background:#111;color:#fff}
.controls{display:flex;gap:.5rem;margin:0 0 .5rem}
.controls button{min-width:2.4rem;min-height:2.4rem;justify-content:center}
.controls svg{width:1.3rem;height:1.3rem}
dialog{max-width:28rem;border:1px solid #111;padding:1.25rem 1.5rem;font-size:1.05rem;line-height:1.4}
dialog::backdrop{background:rgba(255,255,255,.8)}
dialog h2{margin:0 0 .5rem;font-size:1.3rem}
details{margin:.75rem 0;font-size:1.1rem;max-width:44rem}summary{cursor:pointer;color:#0000ee;text-decoration:underline}
details ol{padding-left:1.4rem;margin:.5rem 0}details li{margin:.35rem 0}details p{font-size:1.1rem}
.nav{margin:0 0 1rem}
.empty{box-sizing:border-box;width:20rem;height:19.5rem;max-width:100%;display:flex;align-items:center;justify-content:center;text-align:center;border:1px dashed #9a9a9a;padding:1rem;font-size:1.1rem}
.empty p{margin:0}
@keyframes wave{0%,100%{transform:translateX(0)}50%{transform:translateX(1.2ch)}}
</style>
</head>
<body>
<header id="top">
<p class="nav"><a href="https://hannazoon.com/">hannazoon.com</a></p>
<h1>Effects lab</h1>
<p>Small experiments with the characters on my homepage, each on its own letter of the alphabet: effect 1 on A, effect 2 on B, and so on. Hover for a small effect. Press and hold for a bigger one, which fades away when you let go. On a touch screen, press and hold. First comes the sound layer, which isn't numbered: turn on its speaker and type, and it plays along with all the visual effects.</p>
<p>The sound layer and effects 7, 9, 10 and 14 are inspired by <a href="https://www.thewayofcode.com/">The Way of Code</a>, Rick Rubin's take on the Tao Te Ching, made with Anthropic and Claude, where every chapter comes with a small generative artwork. Thank you to Rick Rubin for the inspiration.</p>
<details id="contribute">
<summary>Add your own effect</summary>
<p>There's room for 26 visual effects, one for each letter of the alphabet, the free numbers are waiting for yours. You don't need to write the code yourself: an AI assistant such as Claude can write it for you, and you send it in as a pull request on GitHub.</p>
<ol>
<li>Sign in to <a href="https://github.com/">GitHub</a> (a free account is enough), open the <a href="https://github.com/Hannazzzzz/hannazoon">source code</a> and click Fork to make your own copy.</li>
<li>Give your AI assistant the file <code>lab.py</code>, which builds this page, and describe your idea, for example: <q>Add a new effect to lab.py with the first free number. On hover, the letter … When pressed and held, … Use the ctl helper and the existing colours, like the other panels.</q></li>
<li>Try it: run <code>python3 lab.py A</code> and open <code>effects-lab.html</code> in a browser. Ask the assistant to adjust it until you like it.</li>
<li>Put the new <code>lab.py</code> in your fork and open a pull request (Contribute, then Open pull request). Say in a line what your effect does.</li>
</ol>
<p>An assistant that can use GitHub itself, such as Claude Code, can do all four steps for you: ask it to fork the repository, add the effect and open a pull request. I look at every pull request, and if your effect fits, it goes live here with its number.</p>
</details>
<p><button type="button" id="motion" aria-pressed="true">Animations on</button></p>
</header>
<main class="grid" id="grid"></main>
<dialog id="about-piano" aria-labelledby="about-piano-title">
<h2 id="about-piano-title">Play the letters</h2>
<p>Type any letter from A to Z. Each one plays the tone of its key on a 90s phone keypad, so letters on the same key sound the same. Hold a key for a longer tone. Try typing HANNAZOON.</p>
<p>Sound is off to start with. Turn it on with the speaker button.</p>
<p>On a phone or tablet, press and hold the letter instead.</p>
<p>Inspired by Rick Rubin's <a href="https://www.thewayofcode.com/">The Way of Code</a>. Want to explore more? Try the other experiments in the <a href="https://hannazoon.com/lab/">effects lab</a>, or take the <a href="https://github.com/Hannazzzzz/hannazoon">code on GitHub</a> and make your own.</p>
<form method="dialog"><button>Close</button></form>
</dialog>
<script>
// Character data for each letter A to Z (rows, columns and character width are the same for all of them).
// Each panel gets the data for its own letter as D: effect 1 is drawn on A, effect 2 on B, and so on.
const ALL = __DATA__, SOUND = __SOUND__, D = ALL[SOUND];
const letterOf = n => n === "sound" ? SOUND : String.fromCharCode(64 + n);
// The page shows the sound layer ("sound", not numbered) first, then visual effects 1 to SLOTS in number order;
// a free number gets an empty box asking for a contribution.
// Drafts are numbered 0 and not shown: give one a free number to show it.
const SLOTS = 26, FIGS = [];
const CONTRIBUTE = "#contribute";
const POOL = "HANNAZOON#@%&*+=?";
const rnd = s => s[Math.floor(Math.random() * s.length)];

function panel(n, title, desc, fx) {
  if (!(n === "sound" || n >= 1 && n <= SLOTS) || FIGS[n]) return;
  const D = ALL[letterOf(n)];
  const fig = FIGS[n] = document.createElement("figure");
  fig.innerHTML = `<figcaption><b>${n === "sound" ? "Sound layer" : n}</b>${title}<span>${desc}</span></figcaption>`;
  const pre = document.createElement("pre");
  pre.setAttribute("aria-hidden", "true");
  const cells = [];
  for (let r = 0; r < D.rows; r++) {
    const row = document.createElement("span"); row.className = "row";
    row.style.animationDelay = (-r * 0.06) + "s";
    const line = [];
    for (let c = 0; c < D.cols; c++) {
      const el = document.createElement("span");
      const cell = {el, r, c, ch: D.ch[r][c], k: D.k[r][c], on: D.k[r][c] === "i", cc: null, ck: null};
      line.push(cell); row.appendChild(el);
    }
    cells.push(line); pre.appendChild(row);
  }
  fig.appendChild(pre);
  const P = {pre, cells, all: cells.flat(), rows: cells.map((_, r) => pre.children[r])};
  P.letter = P.all.filter(x => x.on);
  P.reset = () => P.all.forEach(x => { set(x, x.ch, x.k); x.el.style.transform = ""; x.tf = ""; });
  P.pos = e => { const b = pre.getBoundingClientRect();
    return {c: (e.clientX - b.left) / b.width * D.cols, r: (e.clientY - b.top) / b.height * D.rows}; };
  P.reset();
  PANELS.push(P);
  fx(P, D);
}
function set(x, ch, k) {
  if (x.cc !== ch) { x.el.textContent = ch; x.cc = ch; }
  if (x.ck !== k) { x.el.className = k; x.ck = k; }
}
const dist = (x, p) => Math.hypot((x.c + .5 - p.c) * D.charW, x.r + .5 - p.r);
function animate(fn) {          // fn(elapsed ms) returns true to keep going
  let t0 = null, id;
  const step = t => { if (t0 === null) t0 = t; if (fn(t - t0) !== false) id = requestAnimationFrame(step); };
  id = requestAnimationFrame(step);
  return () => cancelAnimationFrame(id);
}
const RM = matchMedia("(prefers-reduced-motion: reduce)");
let motion = !RM.matches;
const PANELS = [];
// Event handlers only run while animations are on; leaving always runs, so effects can tidy up.
const on = (P, ev, f) => P.pre.addEventListener(ev, e => { if (motion || ev === "pointerleave") f(e); });
const hash = (r, c) => { const v = Math.sin(r * 12.9898 + c * 78.233) * 43758.5453; return v - Math.floor(v); };
const tex = x => x.k === "i" ? ". "[(x.r + x.c) % 2] : x.ch;    // what lies under a letter cell
// Effects that run by themselves: start when on screen and animations are on, stop otherwise.
function always(P, frame) {
  let stop = null, visible = false, last = 0;
  P.start = () => { if (!stop && visible && motion) stop = animate(() => {
    const now = performance.now(); if (now - last >= 33) { last = now; frame(now); } }); };
  P.stop = () => { if (stop) { stop(); stop = null; } P.reset(); };
  new IntersectionObserver(es => { visible = es[0].isIntersecting; visible ? P.start() : P.stop(); }).observe(P.pre);
}

// Colours: c0 to c7 (bold) and q0 to q7 (normal weight).
const col = n => "c" + (((Math.floor(n) % 8) + 8) % 8), rc = () => "c" + Math.floor(Math.random() * 8);
const clamp = v => Math.min(1, Math.max(0, v));
// Input and animation for one panel. Hover (mouse or pen only) gives S.hp and S.hov (0 to 1).
// Press and hold (any pointer, touch included) gives S.held, S.pp and S.amp, which rises quickly
// while held and fades away after release. frame(now, S) returns true while it still has something to show.
function ctl(P, frame, clear) {
  const S = {hp: null, pp: null, held: false, amp: 0, hov: 0};
  let cancel = null;
  const run = () => { if (!cancel) cancel = animate(() => { const now = performance.now();
    S.amp = S.held ? Math.min(1, S.amp + .08) : Math.max(0, S.amp - .025);
    S.hov = S.hp ? Math.min(1, S.hov + .08) : Math.max(0, S.hov - .05);
    const busy = frame(now, S);
    if (!busy && !S.hp && !S.held && !S.amp && !S.hov) { cancel = null; P.reset(); return false; } }); };
  P.stop = () => { if (cancel) cancel(); cancel = null; S.hp = S.pp = null; S.held = false; S.amp = S.hov = 0; if (clear) clear(); P.reset(); };
  const mouse = e => e.pointerType === "mouse" || e.pointerType === "pen", pre = P.pre;
  pre.addEventListener("pointermove", e => { if (!motion) return; const p = P.pos(e);
    if (mouse(e)) S.hp = p; if (S.held) S.pp = p; if (S.hp || S.held) run(); });
  pre.addEventListener("pointerleave", () => { S.hp = null; });
  pre.addEventListener("pointerdown", e => { if (!motion) return; S.held = true; S.pp = P.pos(e); if (mouse(e)) S.hp = S.pp;
    try { pre.setPointerCapture(e.pointerId); } catch (err) {} run(); });
  ["pointerup", "pointercancel", "lostpointercapture"].forEach(ev => pre.addEventListener(ev, () => { S.held = false; }));
  pre.addEventListener("contextmenu", e => e.preventDefault());
  return S;
}

// Draft: Scramble
panel(0, "Scramble", "Letters shuffle, then settle from left to right.", (P, D) => {
  let stop = () => {};
  on(P, "pointerenter", () => { stop(); stop = animate(t => {
    P.letter.forEach(x => set(x, t < 250 + x.c / D.cols * 600 ? rnd(POOL) : x.ch, "i"));
    return t < 900; }); });
  on(P, "pointerleave", () => { stop(); P.reset(); });
});

// Draft: Spotlight
panel(0, "Spotlight", "Only the area around the pointer is lit.", (P, D) => {
  on(P, "pointerenter", () => P.all.forEach(x => set(x, x.ch, x.on ? "lo" : "f")));
  on(P, "pointermove", e => { const p = P.pos(e);
    P.all.forEach(x => { const d = dist(x, p);
      set(x, x.ch, x.on ? (d < 6 ? "i" : "lo") : (d < 6 ? "m" : "f")); }); });
  on(P, "pointerleave", P.reset);
});

// 2 B: Repel
panel(2, "Repel", "Hover: characters move out of the pointer's way. Press and hold: a blast pushes everything out in coloured rings for as long as you hold; let go and it all springs back.", (P, D) => {
  P.pre.classList.add("free");
  ctl(P, (now, S) => {
    const hp = S.hp, pp = S.pp, A = S.amp;
    P.all.forEach(x => {
      let dx = 0, dy = 0, k = x.k;
      if (hp && x.ch.trim()) { const d = dist(x, hp);
        const R = 4 + .8 * Math.sin(now / 260);                  // breathes gently
        if (d < R) { const f = (R - d) / R * 8 / Math.max(d, .5) * S.hov;
          dx += (x.c + .5 - hp.c) * f; dy += (x.r + .5 - hp.r) * f; } }
      if (A > 0 && pp) { const d = dist(x, pp) || .1, push = A * (150 + 25 * Math.sin(now / 110)) / (d + 2);
        dx += (x.c + .5 - pp.c) * D.charW / d * push; dy += (x.r + .5 - pp.r) / d * push;
        if (push > 4 && x.ch.trim()) k = col(d / 2.5 - now / 90); }
      const tf = Math.abs(dx) + Math.abs(dy) > .3 ? `translate(${dx.toFixed(1)}px,${dy.toFixed(1)}px)` : "";
      if (x.tf !== tf) { x.el.style.transform = tf; x.tf = tf; }
      set(x, x.ch, k); });
    return false; });
});

// Draft: Ripple
panel(0, "Ripple", "Moving the pointer sends out rings.", (P, D) => {
  const rings = []; let running = false, last = 0;
  const loop = () => { running = true; animate(() => {
    const now = performance.now();
    while (rings.length && now - rings[0].t > 1400) rings.shift();
    P.all.forEach(x => {
      const hit = rings.some(g => Math.abs(dist(x, g) - (now - g.t) * 0.018) < 0.7);
      set(x, hit ? (x.on ? "@" : "o") : x.ch, hit ? (x.on ? "acc" : "acm") : x.k); });
    if (!rings.length) { running = false; return false; } }); };
  on(P, "pointermove", e => { const now = performance.now();
    if (now - last < 350) return; last = now;
    rings.push({...P.pos(e), t: now}); if (!running) loop(); });
});

// 3 C: Moving shadow
panel(3, "Moving shadow", "Hover: the shadow falls away from the pointer, like a light source. Press and hold: a bright light throws a long rainbow shadow; let go and it shrinks back.", (P, D) => {
  const lit = (r, c) => r >= 0 && c >= 0 && r < D.rows && c < D.cols && P.cells[r][c].on;
  let light = null;
  ctl(P, (now, S) => {
    if (S.held) light = S.pp;
    const src = S.amp > 0 && light ? light : S.hp;
    if (!src) return false;
    let dx = D.cols / 2 - src.c + Math.sin(now / 170) * 1.5, dy = D.rows / 2 - src.r + Math.cos(now / 230) * 1.5;   // a candle-like flicker
    const L = Math.hypot(dx * D.charW, dy) || 1;
    dx = dx * D.charW / L; dy = dy / L;
    const len = 3 + .6 * Math.sin(now / 210) + S.amp * 12;
    P.all.forEach(x => { if (x.on) return set(x, x.ch, x.k);
      let s = 0;
      for (let i = 1; i <= len && !s; i += .5) if (lit(Math.round(x.r - dy * i), Math.round(x.c - dx * i / D.charW))) s = i;
      if (s) set(x, "/", S.amp > .05 && s > 1.5 ? col(s - now / 120) : "m");
      else set(x, D.ch[x.r][x.c] === "/" ? ". "[(x.r + x.c) % 2] : x.ch, "f"); });
    return S.amp > 0; }, () => { light = null; });
});

// 4 D: Drip
panel(4, "Drip", "Hover: a few short drips, with drops falling. Press and hold: the letter melts in colour down to the floor; let go and it pulls itself back up.", (P, D) => {
  const edges = [];
  for (let c = 0; c < D.cols; c++) for (let r = 0; r < D.rows - 1; r++)
    if (P.cells[r][c].on && !P.cells[r + 1][c].on) { let to = r + 1; while (to < D.rows && !P.cells[to][c].on) to++;
      edges.push({r, c, room: to - r - 1}); }
  const small = edges.filter(() => Math.random() < .25).map(d => ({...d, len: Math.min(d.room, 1 + Math.floor(Math.random() * 3)), delay: Math.random() * .4, ph: Math.random()}));
  const big = edges.map(d => ({...d, len: d.room, delay: Math.random() * .35, k: rc(), ph: Math.random()}));
  let melt = 0;
  const draw = (d, q, k, now) => { const n = Math.floor(clamp((q - d.delay) / (1 - d.delay)) * d.len);
    for (let i = 1; i <= n; i++) set(P.cells[d.r + i][d.c], i === n ? "'" : "|", k);
    if (n && k !== "i") set(P.cells[d.r][d.c], P.cells[d.r][d.c].ch, k);
    const free = d.room - n;                                   // a drop keeps falling in the space below
    if (q > .6 && free > 1) set(P.cells[d.r + n + 1 + Math.floor(((now * .0012 + d.ph) % 1) * free)][d.c], ".", k); };
  ctl(P, (now, S) => {
    melt = clamp(melt + (S.held ? .02 : -.025));
    P.all.forEach(x => set(x, x.ch, x.k));
    small.forEach(d => draw(d, S.hov, "i", now));
    if (melt > 0) big.forEach(d => draw(d, melt, d.k, now));
    return melt > 0; }, () => { melt = 0; });
});

// Draft: Wave
panel(0, "Wave", "Rows sway sideways in a wave.", (P, D) => {
  on(P, "pointerenter", () => P.pre.classList.add("waving"));
  on(P, "pointerleave", () => P.pre.classList.remove("waving"));
});

// 8 H: New text
panel(8, "New text", "Hover: a hidden message shows through around the pointer. Press and hold: the whole letter retypes itself as a greeting in shifting colours; let go and it types itself back.", (P, D) => {
  const WORDS = ["HELLO!", "HEJ!", "HI THERE!", "WELCOME!", "HOLA!", "BONJOUR!"], HID = "HELLO!", L = P.letter.length;
  let typed = 0, word = WORDS[0];
  ctl(P, (now, S) => {
    if (S.held && typed === 0) word = WORDS[Math.floor(Math.random() * WORDS.length)];
    typed = clamp(typed + (S.held ? .025 : -.03));
    const n = Math.floor(typed * L), sh = Math.floor(now / 250);
    P.letter.forEach((x, i) => {
      if (S.hp && !S.held && dist(x, S.hp) < 3.2) return set(x, HID[(i + sh) % HID.length], col(i));
      i < n ? set(x, word[i % word.length], col(i / word.length + now / 300)) : set(x, x.ch, "i"); });
    return typed > 0; }, () => { typed = 0; });
});

// 5 E: Glitch
panel(5, "Glitch", "Hover: a few characters near the pointer flicker in colour. Press and hold: heavy glitch, with rows jumping and colours splitting; let go and it calms down.", (P, D) => {
  let last = 0;
  ctl(P, (now, S) => {
    if (now - last < 70) return true; last = now;
    P.all.forEach(x => set(x, x.ch, x.k)); P.rows.forEach(row => row.style.transform = "");
    if (S.hp) P.letter.forEach(x => { if (dist(x, S.hp) < 5 && Math.random() < .12 * S.hov) set(x, rnd("#%&$@"), rc()); });
    for (let i = 0; i < Math.round(7 * S.amp); i++) { const r = Math.floor(Math.random() * D.rows), k = rc();
      P.rows[r].style.transform = `translateX(${((Math.random() * 8 - 4) * S.amp).toFixed(1)}ch)`;
      P.cells[r].forEach(x => { if (x.on) set(x, Math.random() < .4 ? rnd("#%&$@") : x.ch, k);
        else if (Math.random() < .15) set(x, rnd("#%&$@=+"), k); }); }
    return S.amp > 0; }, () => P.rows.forEach(row => row.style.transform = ""));
});

// 1 A: Crumble
panel(1, "Crumble", "Hover: characters near the pointer come loose and wobble. Press and hold: the letter falls into a coloured pile that shimmers while you hold; let go and it builds itself up again.", (P, D) => {
  const cols = {};
  P.letter.forEach(x => (cols[x.c] = cols[x.c] || []).push(x));
  Object.values(cols).forEach(list => list.sort((a, b) => b.r - a.r)
    .forEach((x, i) => { x.dest = D.rows - 1 - i; x.delay = Math.random() * .4; x.sag = 0; }));
  let p = 0;
  ctl(P, (now, S) => {
    p = clamp(p + (S.held ? .022 : -.022));
    let busy = p > 0;
    P.all.forEach(x => p > 0 && x.on ? set(x, ". "[(x.r + x.c) % 2], "f") : set(x, x.ch, x.k));
    P.letter.forEach(x => {
      x.sag += ((S.hp && p === 0 && dist(x, S.hp) < 2.5 ? 1 : 0) - x.sag) * .15;
      if (x.sag > .02) busy = true; else x.sag = 0;
      const turn = x.sag * ((x.c % 2 ? 25 : -25) + Math.sin(now / 150 + x.c) * 10);
      const tf = x.sag && p === 0 ? `translateY(${(x.sag * 9).toFixed(1)}px) rotate(${turn.toFixed(0)}deg)` : "";
      if (x.tf !== tf) { x.el.style.transform = tf; x.tf = tf; }
      if (p === 0 && x.sag > .3) set(x, x.ch, col(x.c));
      if (p > 0) { let q = clamp((p - x.delay) / (1 - x.delay)); q = q * q;
        set(P.cells[Math.round(x.r + (x.dest - x.r) * q)][x.c], x.ch, col(x.c + now / 200)); } });
    return busy; }, () => { p = 0; P.letter.forEach(x => x.sag = 0); });
});

// Draft: Colour sweep
panel(0, "Colour sweep", "A band of blue passes across the letter.", (P, D) => {
  let stop = () => {};
  on(P, "pointerenter", () => { stop(); stop = animate(t => { const pos = -6 + t * 0.06;
    P.letter.forEach(x => set(x, x.ch, Math.abs(x.c * D.charW + x.r * .5 - pos) < 2.5 ? "acc" : "i"));
    return pos < D.cols * D.charW + D.rows; }); });
  on(P, "pointerleave", () => { stop(); P.reset(); });
});

// Draft: Magnify
panel(0, "Magnify", "Characters near the pointer grow, like a magnifying glass.", (P, D) => {
  on(P, "pointermove", e => { const p = P.pos(e);
    P.all.forEach(x => { const d = dist(x, p), R = 5;
      x.el.style.transform = d < R ? `scale(${(1 + (R - d) / R * 1.4).toFixed(2)})` : ""; }); });
  on(P, "pointerleave", P.reset);
});

// Draft: Negative
panel(0, "Negative", "A wipe swaps letter and background.", (P, D) => {
  let p = 0, dir = 0, stop = () => {}, k = 0;
  const neg = P.all.map(x => x.on ? " " : "HANNAZOON"[(k++) % 9]);
  const run = () => { stop(); stop = animate(() => {
    p = Math.min(1, Math.max(0, p + dir * 0.04)); const edge = p * (D.cols + 4) - 2;
    P.all.forEach((x, i) => x.c < edge ? set(x, neg[i], x.on ? "f" : "i") : set(x, x.ch, x.k));
    return dir > 0 ? p < 1 : p > 0; }); };
  on(P, "pointerenter", () => { dir = 1; run(); });
  on(P, "pointerleave", () => { dir = -1; run(); });
});

// 6 F: Swirl
panel(6, "Swirl", "Hover: a small whirlpool turns around the pointer. Press and hold: a big coloured whirlpool spins and pulls the letter in; let go and it calms down.", (P, D) => {
  const SW = ["-", "\\", "|", "/"];
  let cp = null;
  const swirl = (x, p, d, now, speed) => {
    const th = Math.atan2(x.r + .5 - p.r, (x.c + .5 - p.c) * D.charW);
    const a = th + Math.PI / 2 + d * .15 - now * .003 * speed;
    return {arm: Math.sin(2 * th + d * .7 - now * .006 * speed), ch: SW[((Math.round(a / (Math.PI / 4)) % 4) + 4) % 4]}; };
  ctl(P, (now, S) => {
    if (S.held) cp = S.pp;
    const R = 24 * S.amp;
    P.all.forEach(x => {
      if (R > .5 && cp) { const d = dist(x, cp); if (d < R) { const s = swirl(x, cp, d, now, 2.5);
        return s.arm < -.5 && !x.on ? set(x, " ", "f") : set(x, s.ch, col(d / 2.2 + (s.arm > 0 ? 0 : 4))); } }
      if (S.hp && !x.on) { const d = dist(x, S.hp); if (d < 5) { const s = swirl(x, S.hp, d, now, 1);
        return s.arm < -.3 ? set(x, " ", "f") : set(x, s.ch, "m"); } }
      set(x, x.ch, x.k); });
    return false; }, () => { cp = null; });
});
// ---- Inspired by The Way of Code (Rick Rubin, with Anthropic and Claude) ----

// 7 G: Breathing (chapter 52)
panel(7, "Breathing", "Hover: the background starts to breathe in and out from the centre, with colour around the pointer. Press and hold: deep breaths ripple out in colour for as long as you hold. Inspired by The Way of Code, chapter 52.", (P, D) => {
  const RAMP = [" ", ".", ":", "+"], cr = D.rows / 2, cc = D.cols / 2;
  const bg = P.all.filter(x => x.k === "f");
  bg.forEach(x => { x.h = hash(x.r, x.c); x.d = dist(x, {r: cr, c: cc}); });
  let lastPulse = 0; const deep = [];
  ctl(P, (now, S) => {
    if (S.held && now - lastPulse > 380) { deep.push({...S.pp, t: now}); lastPulse = now; }
    while (deep.length && now - deep[0].t > 2600) deep.shift();
    const e = Math.max(S.hov, S.amp);                       // how much of the background breathes: it fades in and out
    bg.forEach(x => {
      let v = 0.45 + 0.4 * Math.sin(now / 1400 - x.d * 0.12), k = "f", ring = false;
      if (S.hp && dist(x, S.hp) < 6) k = "q" + (Math.floor(x.d * .3 + now / 700) % 8);
      for (const g of deep) { const a = now - g.t, off = Math.abs(dist(x, g) - a * .014);
        if (off < 3) { v += (1 - a / 2600) * .9 * (1 - off / 3); k = col(dist(x, g) / 3); ring = true; } }
      if (!ring && x.h >= e) return set(x, x.ch, x.k);
      const i = Math.floor(Math.min(3.99, Math.max(0, v * 3.2 + (x.h - .5) * 1.4)));
      set(x, RAMP[i], k); });
    return deep.length > 0; }, () => { deep.length = 0; });
});

// Draft: Water around stones (chapter 8)
panel(0, "Water around stones", "The background flows like a stream and parts around the letter. Runs by itself. Inspired by The Way of Code, chapter 8.", (P, D) => {
  const W = D.charW, stones = P.letter.map(x => [(x.c + .5) * W, x.r + .5]);
  const S = 0.19, E = 0.6, SP = 1.6;
  const psi = (X, Y) => { let v = Y; for (const [a, b] of stones) { const dx = X - a, dy = Y - b; v -= S * dy / (dx * dx + dy * dy + E); } return v; };
  const water = P.all.filter(x => x.k === "f");
  water.forEach(x => {
    const X = (x.c + .5) * W, Y = x.r + .5, h = 0.25;
    const v = psi(X, Y), gx = (psi(X + h, Y) - psi(X - h, Y)) / (2 * h), gy = (psi(X, Y + h) - psi(X, Y - h)) / (2 * h);
    const g = Math.hypot(gx, gy) || 1e-6;
    x.line = Math.abs(v - Math.round(v / SP) * SP) / g < 0.5;          // close to a streamline
    const slope = -gx / (gy || 1e-6);                                    // direction of the flow
    x.wch = Math.abs(slope) < 0.35 ? "~" : slope > 0 ? "\\" : "/";
    x.X = X; x.speed = Math.min(2.5, g);                                 // water runs faster where it squeezes past
    x.h = hash(x.r, x.c);
  });
  always(P, now => water.forEach(x => {
    if (!x.line) return set(x, " ", "f");
    const ph = ((x.X * 0.5 - now * 0.0016 * x.speed + x.h * 0.3) % 1 + 1) % 1;
    set(x, ph < 0.6 ? x.wch : " ", ph < 0.3 ? "m" : "f"); }));
});

// 9 I: Ink drop
panel(9, "Ink drop", "Hover: small ripples spread from the pointer. Press and hold: drops of coloured ink keep falling and stain the characters; let go and the stains fade.", (P, D) => {
  const drops = [], stain = P.all.map(() => null); let lastH = 0, lastP = 0, ink = 0;
  ctl(P, (now, S) => {
    if (S.hp && !S.held && now - lastH > 450) { lastH = now; drops.push({...S.hp, t: now, v: .006, life: 800, small: true}); }
    if (S.held && now - lastP > 280) { lastP = now; drops.push({...S.pp, t: now, v: .011, life: 2400, k: col(ink++)}); }
    for (let j = drops.length - 1; j >= 0; j--) if (now - drops[j].t > drops[j].life) drops.splice(j, 1);
    let busy = drops.length > 0;
    P.all.forEach((x, i) => {
      let best = null;
      for (const g of drops) { const age = now - g.t, R = age * g.v, a = 1 - age / g.life, d = dist(x, g);
        if (Math.abs(d - R) < .8) best = g.small ? {ch: ".", k: "m"} : {ch: a > .6 ? "O" : a > .3 ? "o" : ".", k: g.k};
        if (!g.small && d < R && (!stain[i] || stain[i].t < g.t)) stain[i] = {k: g.k, t: g.t, at: now}; }
      if (best) return set(x, best.ch, best.k);
      const s = stain[i];
      if (s && now - s.at < 2600) { busy = true;
        return set(x, x.on ? x.ch : now - s.at < 1300 ? ":" : ".", x.on ? s.k : s.k.replace("c", "q")); }
      stain[i] = null; set(x, x.ch, x.k); });
    return busy; }, () => { drops.length = 0; stain.fill(null); });
});

// Draft: Settling dust
panel(0, "Settling dust", "The characters drift down like dust and settle into the letter. Move the pointer onto it to replay.", (P, D) => {
  let stop = () => {};
  const run = () => { stop();
    P.letter.forEach(x => { x.r0 = -2 - Math.random() * D.rows; x.c0 = x.c + (Math.random() - .5) * 14;
      x.delay = Math.random() * 900; x.dur = 1300 + Math.random() * 700; x.wob = Math.random() * 6; });
    stop = animate(t => { let moving = false;
      P.all.forEach(x => set(x, tex(x), x.on ? "f" : x.k));
      P.letter.forEach(x => {
        const q = Math.min(1, Math.max(0, (t - x.delay) / x.dur)), e = 1 - Math.pow(1 - q, 3);
        if (q < 1) moving = true;
        const r = Math.round(x.r0 + (x.r - x.r0) * e);
        const c = Math.round(x.c0 + (x.c - x.c0) * e + Math.sin(t / 300 + x.wob) * 1.5 * (1 - e));
        if (r >= 0 && r < D.rows && c >= 0 && c < D.cols) set(P.cells[r][c], x.ch, q < 1 ? "m" : "i"); });
      if (!moving) { P.reset(); return false; } }); };
  on(P, "pointerenter", run);
});

// Draft: Interference (chapter 56)
panel(0, "Interference", "Waves spread from two points and overlap. Move the pointer to move one of them. Runs by itself. Inspired by The Way of Code, chapter 56.", (P, D) => {
  const RAMP = [" ", " ", ".", ":", "-", "=", "+"], A = {c: 9, r: 7}, B = {c: 36, r: 19};
  const bg = P.all.filter(x => !x.on);
  on(P, "pointermove", e => Object.assign(B, P.pos(e)));
  always(P, now => bg.forEach(x => {
    const v = Math.cos(dist(x, A) * 1.1 - now * 0.003) + Math.cos(dist(x, B) * 1.1 - now * 0.003);
    const i = Math.min(6, Math.floor((v + 2) / 4 * 7));
    set(x, RAMP[i], i >= 5 ? "m" : "f"); }));
});

// 14 N: Scatter and settle (chapter 22)
panel(14, "Scatter and settle", "Hover: characters scatter a little around the pointer and find their place again. Press and hold: the letter bursts apart into a coloured cloud for as long as you hold; let go and it slowly settles. Inspired by The Way of Code, chapter 22.", (P, D) => {
  P.pre.classList.add("free");
  const CW = 7.2, RH = 12;                      // one character in pixels (12px text)
  P.letter.forEach(x => { x.ox = x.oy = x.vx = x.vy = 0; x.col = "i"; });
  let lastH = 0;
  ctl(P, (now, S) => { let busy = false;
    if (S.hp && !S.held && now - lastH > 90) { lastH = now;      // keep scattering a little around the pointer
      P.letter.forEach(x => { const d = dist(x, S.hp);
        if (d < 3 && Math.abs(x.ox) + Math.abs(x.oy) < 4) {
          const a = Math.atan2((x.r + .5 - S.hp.r) * RH, (x.c + .5 - S.hp.c) * CW) + (Math.random() - .5) * 1.2, f = 1 + Math.random() * 2;
          x.vx += Math.cos(a) * f; x.vy += Math.sin(a) * f; } }); }
    P.letter.forEach(x => {
      if (S.amp > 0 && S.pp) { const dx = (x.c + .5 - S.pp.c) * CW, dy = (x.r + .5 - S.pp.r) * RH, d = Math.hypot(dx, dy) || 1;
        const f = S.amp * .8 / (1 + d / 60);
        x.vx += dx / d * f + (Math.random() - .5) * S.amp; x.vy += dy / d * f + (Math.random() - .5) * S.amp; }
      x.vx = (x.vx - x.ox * 0.012) * 0.92; x.vy = (x.vy - x.oy * 0.012) * 0.92;
      x.ox += x.vx; x.oy += x.vy;
      if (Math.abs(x.ox) + Math.abs(x.oy) > 0.3 || Math.abs(x.vx) + Math.abs(x.vy) > 0.05) busy = true;
      else { x.ox = x.oy = x.vx = x.vy = 0; x.col = "i"; }
      const tf = x.ox || x.oy ? `translate(${x.ox.toFixed(1)}px,${x.oy.toFixed(1)}px)` : "";
      if (x.tf !== tf) { x.el.style.transform = tf; x.tf = tf; }
      if (Math.abs(x.ox) + Math.abs(x.oy) > 3 && x.col === "i") x.col = rc();
      set(x, x.ch, Math.abs(x.ox) + Math.abs(x.oy) > 3 ? x.col : "i"); });
    return busy; }, () => P.letter.forEach(x => { x.ox = x.oy = x.vx = x.vy = 0; x.col = "i"; }));
});

// 10 J: Glow (chapter 75)
panel(10, "Glow", "Hover: the characters, letter included, grow denser under the pointer and fade slowly behind it. Press and hold: a bloom of coloured light that grows while you hold and fades when you let go. Inspired by The Way of Code, chapter 75.", (P, D) => {
  P.pre.classList.add("fixed");
  const RAMP = ["·", "+", "*", "※", "◊", "○", "●"];
  P.all.forEach(x => { x.g = 0; x.ci = -1; x.h = hash(x.r, x.c); });
  ctl(P, (now, S) => { let busy = false;
    const R = 6 + 12 * S.amp;
    P.all.forEach(x => {
      if (S.hp && !S.held) x.g = Math.max(x.g, Math.min(.7, (1 - dist(x, S.hp) / 4.5) * 1.1) * S.hov * (.8 + .2 * Math.sin(now / 180 + x.h * 6)));   // twinkles
      if (S.held && S.pp) { const d = dist(x, S.pp);
        if (d < R) { x.g = Math.max(x.g, Math.min(1, 1.15 - d / R) * S.amp); x.ci = ((Math.floor(d / 2 - now / 120) % 8) + 8) % 8; } }
      x.g *= x.ci >= 0 ? 0.975 : 0.95;
      if (x.g > 0.02) busy = true; else x.ci = -1;
      const i = Math.floor(x.g * 7 + (x.h - .5) * 0.8);
      if (i < 0 || x.g < 0.08) return set(x, x.ch, x.k);
      set(x, RAMP[Math.min(6, i)], x.ci >= 0 ? "c" + x.ci : x.on ? (x.g > .45 ? "acc" : "i") : x.g > .45 ? "m" : "f"); });
    return busy; }, () => P.all.forEach(x => { x.g = 0; x.ci = -1; }));
});

// Draft: Bending rows (chapter 78)
panel(0, "Bending rows", "Click to send a wave through the rows. They bend like water and settle again. Inspired by The Way of Code, chapter 78.", (P, D) => {
  const waves = []; let running = false;
  const loop = () => { running = true; animate(() => {
    const now = performance.now();
    while (waves.length && now - waves[0].t > 2000) waves.shift();
    P.rows.forEach((row, r) => { let off = 0;
      for (const w of waves) { const age = now - w.t, front = age * 0.02, A = 3.2 * (1 - age / 2000);
        off += A * Math.exp(-Math.pow(Math.abs(r + .5 - w.r) - front, 2) / 5) * Math.sin(age / 160); }
      row.style.transform = Math.abs(off) > 0.02 ? `translateX(${off.toFixed(2)}ch)` : ""; });
    if (!waves.length) { running = false; return false; } }); };
  on(P, "pointerdown", e => { waves.push({...P.pos(e), t: performance.now()}); if (!running) loop(); });
});

// Sound layer: Keypad (chapter 15). Not numbered: it plays on top of the visual effects.
panel("sound", "Keypad", "A sound layer on top of the visual effects, not one of the numbered ones: sound only, so it works on all letters, whatever visual effect each letter has. Turn on the speaker and type any letter: it plays the tone of its key on a 90s phone keypad, for as long as you hold it. Letters on the same key share a tone. You can also press and hold the letter. Try typing HANNAZOON. Inspired by The Way of Code, chapter 15.", (P, D) => {
  // Sound: the standard phone keypad tones (DTMF). Letters sit on the keys as on a 90s phone (2 = ABC ... 9 = WXYZ),
  // so letters on the same key share a tone. Each key sounds two pitches at once, for as long as the key is held.
  const PAD = ["ABC", "DEF", "GHI", "JKL", "MNO", "PQRS", "TUV", "WXYZ"];
  const LOW = [697, 697, 770, 770, 770, 852, 852, 852], HIGH = [1336, 1477, 1209, 1336, 1477, 1209, 1336, 1477];
  let ctx = null, master = null, sound = false;
  const held = {};
  function play(L) {                                   // start the tone; release(L) stops it
    if (!sound || !ctx || held[L]) return;
    const k = PAD.findIndex(keys => keys.includes(L)); if (k < 0) return;
    const t = ctx.currentTime, g = ctx.createGain();
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(0.18, t + 0.005); g.connect(master);
    const os = [LOW[k], HIGH[k]].map(f => { const o = ctx.createOscillator(); o.type = "sine"; o.frequency.value = f;
      o.connect(g); o.start(t); return o; });
    const h = held[L] = {g, os, t};
    setTimeout(() => { if (held[L] === h) release(L); }, 4000);   // never longer than 4 seconds
  }
  function release(L) {
    const h = held[L]; if (!h) return; delete held[L];
    const t = Math.max(ctx.currentTime, h.t + 0.08);                // a quick press still gives a short beep
    h.g.gain.setValueAtTime(0.18, t); h.g.gain.linearRampToValueAtTime(0.0001, t + 0.01);
    h.os.forEach(o => o.stop(t + 0.02));
  }
  const releaseAll = () => Object.keys(held).forEach(release);
  window.addEventListener("blur", releaseAll);

  // Controls: speaker (off by default) and the explainer
  const fig = P.pre.parentNode, bar = document.createElement("div"); bar.className = "controls";
  const ICON_OFF = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M17 9l5 6M22 9l-5 6"/></svg>';
  const ICON_ON = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M16.5 8.5a5 5 0 0 1 0 7M19.5 5.5a9 9 0 0 1 0 13"/></svg>';
  bar.innerHTML = `<button type="button" id="sound" aria-pressed="false" aria-label="Sound" title="Sound off">${ICON_OFF}</button>
    <button type="button" id="help" aria-haspopup="dialog" aria-label="How this works" title="How this works">?</button>`;
  fig.insertBefore(bar, P.pre);
  const sb = bar.querySelector("#sound"), dlg = document.getElementById("about-piano");
  sb.addEventListener("click", () => {
    sound = !sound;
    if (sound && !ctx) { ctx = new (window.AudioContext || window.webkitAudioContext)(); master = ctx.createGain(); master.gain.value = 0.6; master.connect(ctx.destination); }
    if (sound && ctx.state === "suspended") ctx.resume();
    sb.setAttribute("aria-pressed", sound); sb.title = sound ? "Sound on" : "Sound off"; sb.innerHTML = sound ? ICON_ON : ICON_OFF; });
  bar.querySelector("#help").addEventListener("click", () => dlg.showModal());

  // No visuals: this is the sound only, to layer with the other effects.
  // Pressing the panel plays a key: the letter plays the big letter's key; the background runs from low (left) to high (right).
  const KEYS = "ZXCVBNMASDFGHJKLQWERTYUIOP", key = c => Math.min(25, Math.floor(c / D.cols * 26));
  const holds = new Map();
  function press(id, L) { if (holds.has(id)) return; holds.set(id, L); play(L); }
  function lift(id) { const L = holds.get(id); if (L === undefined) return; holds.delete(id); release(L); }
  document.addEventListener("keydown", e => {
    if (e.metaKey || e.ctrlKey || e.altKey || e.repeat || !/^[a-z]$/i.test(e.key)) return;
    if (e.target.closest && e.target.closest("input, textarea, select, [contenteditable]")) return;
    press("k" + e.key.toUpperCase(), e.key.toUpperCase());
  });
  document.addEventListener("keyup", e => { if (/^[a-z]$/i.test(e.key)) lift("k" + e.key.toUpperCase()); });
  window.addEventListener("blur", () => [...holds.keys()].forEach(lift));
  P.pre.addEventListener("pointerdown", e => { const p = P.pos(e);
    const x = P.cells[Math.min(D.rows - 1, Math.max(0, Math.floor(p.r)))][Math.min(D.cols - 1, Math.max(0, Math.floor(p.c)))];
    press("p", x.on ? D.letter : KEYS[key(x.c)]); });
  ["pointerup", "pointercancel"].forEach(ev => document.addEventListener(ev, () => lift("p")));
  P.pre.addEventListener("contextmenu", e => e.preventDefault());
});

// 11 K: Patience
panel(11, "Patience", "Hover: the letter hops gently. Press and hold: it jumps out and bounces off the bottom of the frame, again and again, leaving a trail of coloured copies like the cards at the end of a game of patience. Let go and the trail fades away.", (P, D) => {
  const bottom = Math.max(...P.letter.map(x => x.r));
  const isL = (r, c) => r >= 0 && c >= 0 && r < D.rows && c < D.cols && P.cells[r][c].on;
  P.letter.forEach(x => x.edge = !isL(x.r - 1, x.c) || !isL(x.r + 1, x.c) || !isL(x.r, x.c - 1) || !isL(x.r, x.c + 1));
  const trail = P.all.map(() => null);
  let s = null, n = 0, fade = 0, dir = 1, nextHop = 0;   // s: the letter in flight
  const stamp = (ox, oy, fn) => P.letter.forEach(x => { const r = x.r + oy, c = x.c + ox;
    if (r >= 0 && c >= 0 && r < D.rows && c < D.cols) fn(r * D.cols + c, x); });
  // Every jump is different: direction, speed, height, bounciness and, after the first, where it starts from.
  const R = (a, b) => a + Math.random() * (b - a);
  const launch = (big, first) => { dir = Math.random() < .35 ? dir : -dir;
    s = big ? {big, x: first ? 0 : Math.round(R(-12, 12)), y: first ? 0 : Math.round(R(-6, 0)), vx: dir * R(.3, 1.1), vy: -R(.4, 1.5),
      g: R(.035, .065), bounce: R(.6, .85), f: 0, last: null}
    : {big, x: 0, y: 0, vx: 0, vy: -.4, g: .04, bounce: .45, f: 0, last: null}; };
  ctl(P, (now, S) => {
    if (S.held && !(s && s.big)) { fade = 0; launch(true, true); }
    if (!S.held && s && s.big) { s = null; fade = 1; }                 // let go: the letter is home, the trail fades
    if (!s && !S.held && S.hp && now > nextHop) launch(false);
    if (s) { s.f++;
      if (s.big && s.last && s.f % 3 === 0) { n++; const k = col(n);   // leave a copy: coloured outline, hollow inside
        stamp(s.last[0], s.last[1], (i, x) => trail[i] = x.edge ? {ch: x.ch, k} : {ch: " ", k: "f"}); }
      s.vy += s.g; s.x += s.vx; s.y += s.vy;
      const floor = s.big ? D.rows - 1 - bottom : 0;
      if (s.y > floor) { s.y = floor; s.vy = -s.vy * s.bounce;
        if (!s.big && Math.abs(s.vy) < .1) { s = null; nextHop = now + 400; } }
      if (s && s.big && Math.abs(s.x) > D.cols + 2) launch(true, false);  // gone: the next one jumps out
      if (s) s.last = [Math.round(s.x), Math.round(s.y)]; }
    fade = Math.max(0, fade - .025);
    const away = s && s.big;
    if (!away && !fade) trail.fill(null);
    P.all.forEach((x, i) => { const t = trail[i];
      if (t) return set(x, t.ch, away ? t.k : t.ch === " " ? "f" : fade > .5 ? "m" : "f");
      s && x.on ? set(x, ". "[(x.r + x.c) % 2], "f") : set(x, x.ch, x.k); });
    s ? stamp(s.last[0], s.last[1], (i, x) => set(P.all[i], x.ch, "i"))
      : fade && stamp(0, 0, (i, x) => set(P.all[i], x.ch, "i"));
    return !!s || fade > 0; }, () => { s = null; fade = 0; trail.fill(null); });
});

// 26 Z: Confetti
panel(26, "Confetti", "Hover: a small spray of confetti from the pointer. Press and hold: a ridiculous amount of confetti, with a shockwave, for as long as you hold. Let go and it all falls away.", (P, D) => {
  const BITS = "*+x~o.,'`^%#@&=:;", parts = [], buf = P.all.map(() => null), MAX = 6000;
  const add = (n, r, c, spread, up, cap = MAX) => { for (let i = 0; i < n && parts.length < cap; i++) {
    const a = -Math.PI / 2 + (Math.random() - .5) * spread, v = up * (0.4 + Math.random() * 0.8);
    parts.push({r, c, vr: Math.sin(a) * v, vc: Math.cos(a) * v * 1.6, ch: rnd(BITS), k: rc(), ph: Math.random() * 6}); } };
  ctl(P, (now, S) => {
    if (S.held) { add(45, D.rows, 1, 1.0, 1.1); add(45, D.rows, D.cols - 2, 1.0, 1.1);      // two cannons
      add(40, S.pp.r, S.pp.c, 6.3, 0.9); }                                                   // and the pointer
    else if (S.hp) add(3, S.hp.r, S.hp.c, 6.3, 0.3);
    buf.fill(null);
    for (let i = parts.length - 1; i >= 0; i--) { const q = parts[i];
      q.vr += 0.018; q.vr *= 0.985; q.vc *= 0.985; q.vc += Math.sin(now / 120 + q.ph) * 0.02;
      q.r += q.vr; q.c += q.vc;
      if (q.r > D.rows + 1 || q.c < -2 || q.c > D.cols + 2) { parts.splice(i, 1); continue; }
      const r = Math.floor(q.r), c = Math.floor(q.c);
      if (r >= 0 && c >= 0 && r < D.rows && c < D.cols && !buf[r * D.cols + c]) buf[r * D.cols + c] = q;   // newest on top
      if (Math.random() < 0.05) q.ch = rnd(BITS); }                                         // flutter
    P.all.forEach((x, i) => buf[i] ? set(x, buf[i].ch, buf[i].k) : set(x, x.ch, x.k));
    return parts.length > 0; }, () => { parts.length = 0; });
  P.pre.addEventListener("pointerdown", e => { if (!motion) return; const p = P.pos(e);
    parts.forEach(q => { const dr = q.r - p.r, dc = (q.c - p.c) * D.charW, d = Math.hypot(dr, dc) || .1;
      const k = Math.min(3, 6 / d); q.vr += dr / d * k; q.vc += dc / d * k / D.charW; });       // shockwave
    add(1500, p.r, p.c, 6.3, 1.2, MAX * 3); });
});

// 15 O: 3D
panel(15, "3D", "Hover: the letter tilts towards the pointer. Press and hold: it pops out of the page and keeps turning in 3D, with rainbow sides; let go and it turns back and settles.", (P, D) => {
  const W = D.charW, cr = D.rows / 2, cc = D.cols / 2, DEPTH = 2, F = 45;
  const pts = [];                                   // the letter as a solid block: front, sides and back
  P.letter.forEach(x => { for (let sy = 0; sy < 2; sy++) for (let sx = 0; sx < 2; sx++)
    for (let z = -DEPTH; z <= DEPTH; z += 0.5) pts.push({X: (x.c + .25 + sx * .5 - cc) * W, Y: x.r + .25 + sy * .5 - cr, Z: z,
      ch: x.ch, face: Math.abs(z) === DEPTH, li: Math.round((z + DEPTH) * 2)}); });
  const zb = new Float32Array(D.rows * D.cols), hit = P.all.map(() => null);
  let pop = 0, spin = 0, tx = 0, ty = 0;
  ctl(P, (now, S) => {
    pop = clamp(pop + (S.held ? 0.04 : -0.04));
    if (S.held) spin += 0.025 * pop;
    else spin = Math.atan2(Math.sin(spin), Math.cos(spin)) * 0.9;         // turn back to face the front
    const wob = Math.sin(now / 900) * 0.45 * pop;
    ty += ((S.hp && !S.held ? (S.hp.c - cc) / cc * .4 : 0) - ty) * .1;
    tx += ((S.hp && !S.held ? -(S.hp.r - cr) / cr * .3 : 0) - tx) * .1;
    const AY = spin + ty, AX = wob + tx;
    const s = 1 + 0.18 * Math.sin(pop * Math.PI / 2), cy = Math.cos(AY), sy = Math.sin(AY), cx = Math.cos(AX), sx = Math.sin(AX);
    zb.fill(1e9); hit.fill(null);
    for (const q of pts) {
      let x = q.X * cy + q.Z * sy, z = -q.X * sy + q.Z * cy;            // turn around the vertical axis
      const y = q.Y * cx - z * sx; z = q.Y * sx + z * cx;                // tilt
      const k = s * F / (F + z - pop * 6);                               // perspective, nearer when popped out
      const r = Math.floor(cr + y * k), c = Math.floor(cc + x * k / W);
      if (r < 0 || c < 0 || r >= D.rows || c >= D.cols) continue;
      const i = r * D.cols + c; if (z < zb[i]) { zb[i] = z; hit[i] = q; } }
    P.all.forEach((x, i) => hit[i] ? set(x, hit[i].ch, hit[i].face ? "i" : pop > .15 ? col(hit[i].li) : "m") : set(x, ". "[(x.r + x.c) % 2], "f"));
    if (!S.held && !S.hp && pop === 0 && Math.abs(spin) < 0.01 && Math.abs(tx) + Math.abs(ty) < 0.005) { spin = tx = ty = 0; return false; }
    return true; }, () => { pop = spin = tx = ty = 0; });
});

// 12 L: Centrifuge
panel(12, "Centrifuge", "Hover: the letter shakes, as if it can't wait to go. Click: it spins once around its centre. Press and hold: it spins faster and faster, and coloured letters are slung out like in a centrifuge. Let go and it slows down and comes to rest.", (P, D) => {
  P.pre.classList.add("free");
  const W = D.charW;                               // one character's width, in rows
  const rs = P.letter.map(x => x.r), cs = P.letter.map(x => x.c);
  const cr = (Math.min(...rs) + Math.max(...rs) + 1) / 2, cc = (Math.min(...cs) + Math.max(...cs) + 1) / 2;
  const SH = [[1, 1], [1, 2], [0, 1], [0, 2]];     // the drop shadow, as in build.py
  const lit = new Uint8Array(D.rows * D.cols), buf = P.all.map(() => null), parts = [];
  let th = 0, w = 0, target = null, jx = 0, jy = 0, lastJ = 0;
  P.letter.forEach(x => x.gone = 0);
  ctl(P, (now, S) => {
    // Spin: speeds up while held; after release a spring brings it to rest upright, with a small wobble.
    if (S.held) { target = null; w += (0.21 - w) * 0.07; }
    else if (w || th) { if (target === null) target = Math.ceil((th + w * 30) / (2 * Math.PI)) * 2 * Math.PI;
      w += (target - th) * 0.0016 - w * 0.065;
      if (Math.abs(target - th) < 0.004 && Math.abs(w) < 0.0005) { th = w = 0; target = null; } }
    th += w;
    // Shake on hover, fading out once it spins.
    const shake = S.hov * clamp(1 - Math.abs(w) / 0.03);
    if (now - lastJ > 40) { lastJ = now; jx = (Math.random() - .5) * 3.2 * shake; jy = (Math.random() - .5) * 2 * shake; }
    const a = th + (shake ? (Math.random() - .5) * .05 * shake : 0), ca = Math.cos(a), sa = Math.sin(a);
    // Fling: the faster it spins and the further out a character sits, the more likely it is slung out.
    // At most a third of the letter is missing at once; flung characters grow back after a second or two.
    let gone = P.letter.filter(x => x.gone > now).length;
    if (Math.abs(w) > 0.05) P.letter.forEach(x => { if (x.gone > now || gone > P.letter.length / 3) return;
      const X = (x.c + .5 - cc) * W, Y = x.r + .5 - cr, R = Math.hypot(X, Y), f = w * w * R;
      if (Math.random() < f * f * 0.12) { gone++;
        const px = X * ca - Y * sa, py = X * sa + Y * ca, out = 0.1 + Math.random() * 0.3, v = 0.55 + Math.random() * 0.3;
        parts.push({X: px, Y: py, vx: (-w * py + px / R * out) * v, vy: (w * px + py / R * out) * v, ch: x.ch, k: rc(), t: now, tr: []});
        x.gone = now + 800 + Math.random() * 1400; } });
    // Draw the turned letter: for each cell, look up which letter cell turns onto it.
    lit.fill(0);
    P.all.forEach((x, i) => { const X = (x.c + .5 - cc) * W, Y = x.r + .5 - cr;
      const r = Math.floor(cr + (-X * sa + Y * ca)), c = Math.floor(cc + (X * ca + Y * sa) / W);
      if (r >= 0 && c >= 0 && r < D.rows && c < D.cols) { const s = P.cells[r][c];
        if (s.on && s.gone <= now) { lit[i] = 1; buf[i] = s.ch; } } });
    for (let i = parts.length - 1; i >= 0; i--) { const q = parts[i];
      q.tr.unshift([q.X, q.Y]); if (q.tr.length > 4) q.tr.pop();      // a short trail behind each one
      q.vx *= 0.965; q.vy *= 0.965; q.X += q.vx; q.Y += q.vy;
      if (Math.abs(q.Y) > D.rows || Math.abs(q.X / W) > D.cols || now - q.t > 1600) parts.splice(i, 1); }
    const fly = new Array(D.rows * D.cols).fill(null);
    const put = (X, Y, v) => { const r = Math.floor(cr + Y), c = Math.floor(cc + X / W);
      if (r >= 0 && c >= 0 && r < D.rows && c < D.cols && !(fly[r * D.cols + c] && fly[r * D.cols + c].head)) fly[r * D.cols + c] = v; };
    parts.forEach(q => { const old = now - q.t > 900;                  // older ones fade to normal weight, then go
      q.tr.forEach(([X, Y], j) => j && Math.hypot(q.vx, q.vy) > .15 && put(X, Y, {ch: j < 2 ? "-" : "·", k: "q" + q.k[1]}));
      put(q.X, q.Y, {ch: q.ch, k: old ? "q" + q.k[1] : q.k, head: true}); });
    const tf = jx || jy ? `translate(${jx.toFixed(1)}px,${jy.toFixed(1)}px)` : "";
    P.all.forEach((x, i) => { let t = "";
      if (fly[i]) set(x, fly[i].ch, fly[i].k);
      else if (lit[i]) { set(x, buf[i], "i"); t = tf; }
      else if (SH.some(([dr, dc]) => x.r - dr >= 0 && x.c - dc >= 0 && lit[(x.r - dr) * D.cols + x.c - dc])) set(x, "/", "m");
      else set(x, ". "[(x.r + x.c) % 2], "f");
      if (x.tf !== t) { x.el.style.transform = t; x.tf = t; } });
    return !!(w || th || parts.length || P.letter.some(x => x.gone > now)); },
    () => { th = w = 0; target = null; parts.length = 0; P.letter.forEach(x => x.gone = 0); });
});

// Lay out the panels in number order, with an empty box for each free number.
(function layout() {
  const grid = document.getElementById("grid"), first = FIGS.find(f => f);
  if (FIGS.sound) grid.appendChild(FIGS.sound);
  for (let n = 1; n <= SLOTS; n++) {
    if (FIGS[n]) { grid.appendChild(FIGS[n]); continue; }
    const fig = document.createElement("figure");
    fig.innerHTML = `<figcaption><b>${n}</b><span>Free, for the letter ${letterOf(n)}</span></figcaption><div class="empty"><p>Please <a href="${CONTRIBUTE}" class="contribute">contribute</a> to add effects</p></div>`;
    grid.appendChild(fig);
  }
  const how = document.getElementById("contribute");          // "contribute" opens the instructions at the top
  grid.addEventListener("click", e => { if (e.target.closest(".contribute")) { e.preventDefault(); how.open = true;
    how.scrollIntoView({behavior: motion ? "smooth" : "auto"}); how.querySelector("summary").focus({preventScroll: true}); } });
  if (location.hash === "#contribute") how.open = true;
  const box = first && first.querySelector("pre");
  if (box) document.querySelectorAll(".empty").forEach(e => { e.style.width = box.offsetWidth + "px"; e.style.height = box.offsetHeight + "px"; });
})();

// Animations on/off (starts off when the device asks for reduced motion)
const mb = document.getElementById("motion");
function setMotion(v) {
  motion = v; mb.setAttribute("aria-pressed", v); mb.textContent = v ? "Animations on" : "Animations off";
  PANELS.forEach(P => { if (P.stop) P.stop();
    P.pre.classList.remove("waving"); P.rows.forEach(r => r.style.transform = ""); P.reset();
    if (v && P.start) P.start(); });
}
mb.addEventListener("click", () => setMotion(!motion));
setMotion(motion);
</script>
<img src="https://hannazoon.goatcounter.com/count?p=/lab/" alt="" width="1" height="1" style="position:absolute;left:0;bottom:0;opacity:0">
</body>
</html>
"""


def main():
    # Each effect is drawn on its own letter (1 = A ... 26 = Z). The optional argument sets the sound layer's letter.
    sound = (sys.argv[1] if len(sys.argv) > 1 else "A").upper()[:1]
    data = {}
    for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
        d = letter_data(letter)
        d.pop("mini", None)
        data[letter] = d
    page = PAGE.replace("__DATA__", json.dumps(data, separators=(",", ":"))).replace("__SOUND__", json.dumps(sound))
    (HERE / "effects-lab.html").write_text(page, encoding="utf-8")
    print(f"effects-lab.html written: effects on letters A to Z, sound layer on {sound}")


if __name__ == "__main__":
    main()
