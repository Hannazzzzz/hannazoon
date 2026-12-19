# hannazoon.com

```
 . . . . . . . . . . . . . . . . . . . . . . . . . . . .
. . . . . . . . . . . . . . . . . . . . . . . . . . . .
 . .HA// NN//. . A// . .ZO// ON//.HA// NN//. . A// . . .
. . ZO//.ON// . HAN// . NAZ//OO// NHA//NN// . AZO// . .
 . .ONHANNA//. .ZOO//. .NHAN/NA//.ZOON/HA//. .NNA//. . .
. . ZO///ON// .HA/NN//. AZ/OONH// AN/NAZO// .ON/HA//. .
 . .NN// AZ//.OONHANN//.AZ//OON//.HA//NNA//.ZOONHAN//. .
. . NA//.ZO//ON/////HA//NN//.AZ// OO//.NH//AN/////NA//.
 . . /// .///.///. . /// /// .///. /// .///.///. . /// .
. . . . . . . . . . . . . . . . . . . . . . . . . . . .
 . . . .ZOONHA// .NNAZOO// . .NHANNA// .ZO// ON//. . . .
. . . . .///HA//.NN////AZ// .OO////NH// ANN//AZ// . . .
 . . . . . OO///NH///. .AN//NA///. .ZO//ONHA/NN//. . . .
. . . . . AZ/// OO//. . NH//AN//. . NA//ZO/ONHA// . . .
 . . . . NN/// . AZ//. OO/// NH//. AN///NA//ZOO//. . . .
. . . . NHANNA//. ZOONHA/// . NNAZOO/// NH//.AN// . . .
 . . . . /////// . /////// . . /////// . /// .///. . . .
. . . . . . . . . . . . . . . . . . . . . . . . . . . .
 . . . . . . . . . . . . . . . . . . . . . . . . . . . .
```

Hanna Zoon's homepage: one screen filled with characters, her name drawn as a mosaic in Futura-style capitals, and her links woven into the same grid of text.

Live at **https://hannazoon.com**.

## Why it isn't just an HTML file

It could have been one hand-written `index.html`. It's two small files instead, on purpose.

**The content is Gemtext.** Everything the page says lives in [`site.gmi`](site.gmi), about a dozen lines in Gemtext, the markup of the [Gemini protocol](https://geminiprotocol.net/) (2019): a small, text-first alternative to the web, and nothing to do with Google's AI of the same name. Gemtext has one rule per line, and a link is literally `=> URL label`, so the file already reads like a list of links. It is also the whole editing interface: Hanna tells Claude what the site should say, Claude changes a line of Gemtext, and nothing else can break.

**The letters can't be typed, they have to be computed.** [`build.py`](build.py) draws every capital from geometric shapes (rectangles, circles and parallelograms) and checks, character by character, whether that cell's centre falls inside a letter. Stroke widths are snapped to whole characters: stems are 3 characters wide, bars 2 rows tall, and every diagonal exactly 3 characters on every row. So every corner is square, every O is symmetrical and repeated letters are identical. The letters are then filled with `HANNAZOON` on repeat, with a `/` drop shadow on a dotted background.

**It fits any screen without JavaScript.** The build writes four versions of the mosaic (tall phone, portrait, landscape and ultrawide), and plain CSS shows the one that matches the screen's shape. A small script, [`effects.js`](effects.js), adds the letter effects on top (see below); without it the page looks and works the same, just without the effects.

**Keeping content and design apart keeps accessibility safe.** The design, the font and all the accessibility work live in `build.py`; the words live in `site.gmi`. Updating a link can't remove a focus outline or put the decoration back in front of a screen reader.

`build.py` is about 500 lines of Python using only the standard library: no packages, no framework and nothing in the page that calls out to another site.

## Accessibility

- Every decorative character is `aria-hidden`. Screen readers hear one heading, "Hanna Zoon", and then the links.
- The links are real `<a>` elements sitting in the grid, in classic blue, turning purple once visited, with a visible focus outline.
- No sideways scrolling, a minimum text size, and support for Windows high-contrast mode.
- On the homepage, the letters only move when you hover over them or press them, and never when the device asks for reduced motion. The effects only change decorative characters: links never move and are never covered. Sound is off until you turn it on.
- The effects lab has an Animations on/off button, and starts with animations off when the device asks for reduced motion.

## Effects lab

[hannazoon.com/lab](https://hannazoon.com/lab/) is a sketchbook of effects for the characters on the homepage, each on its own letter of the alphabet (effect 1 on A, effect 2 on B, and so on). Hover for a small effect; press and hold for a bigger one, which fades away when you let go. There's confetti, a letter that turns in 3D, one that spins like a centrifuge, and a 90s phone keypad you can play by typing.

Five of the effects live on the homepage too, one per letter: H types a greeting (8, New text), A crumbles (1), N scatters and settles (14), Z throws confetti (26) and O turns in 3D (15): in the lab each is drawn on its own letter too. Hover for a small effect, press and hold for a bigger one. Turn on the speaker in the top right and type, or press a letter, to hear its keypad tone: the lab's sound layer, which isn't numbered and works on all letters on top of their own effect. The code is in [`effects.js`](effects.js).

The sound layer and effects 7, 9, 10 and 14 are inspired by Rick Rubin's [The Way of Code](https://www.thewayofcode.com/). Thank you to him for the inspiration.

**Make your own:** the lab is built by [`lab.py`](lab.py). Copy a `panel(...)` block, give it a free number from 1 to 26 (the free ones show as empty boxes), change a few values, and run `python3 lab.py` (each effect is drawn on the letter matching its number; an optional letter argument sets the sound layer's letter). Then open `effects-lab.html` in a browser. Pull requests with new effects are welcome, also ones written with an AI assistant: "Add your own effect" at the top of the lab explains how.

## How to update the site

All content changes happen in `site.gmi`. After every commit to `main`, the [deploy workflow](.github/workflows/deploy.yml) runs `python3 build.py` and `python3 lab.py A` and publishes the homepage and the lab, usually within a minute or two.

### On github.com (easiest, works from a phone)

1. Open [`site.gmi`](site.gmi) and click the pencil icon.
2. Make the change (examples below).
3. Click **Commit changes**, and commit straight to `main`.
4. Wait a minute, then reload https://hannazoon.com. If nothing changed, check the **Actions** tab: a red cross means the build failed, and the log says why.

### With Claude

Tell Claude what the site should say ("add my Mastodon", "rename Blog to Writing"). Claude updates `site.gmi`, checks the result, and either commits it on github.com in the browser (with your permission) or gives you the new file to paste in.

### On your computer, with git

```
git clone https://github.com/Hannazzzzz/hannazoon.git
cd hannazoon
# edit site.gmi
python3 build.py          # writes index.html; open it in a browser to check
git commit -am "Update links"
git push
```

### Common changes

- **Add a link:** add a line `=> https://example.com Label`. Links appear in the order listed.
- **Rename a link:** change the text after the address.
- **Remove a link:** delete its line.
- **Change the name in the mosaic:** change the first `# ` line. Letters A to Z use the Futura-style capitals; numbers and punctuation fall back to a simple pixel font.
- **Change the mosaic's characters:** edit the ` ```mosaic ` block, for example `fill: HELLO` or `texture: "/ "`.
- **Change the design, the font or the colours:** that's in `build.py`, not `site.gmi`.

### Gemtext cheat sheet

```
# Hanna Zoon          the first heading becomes the mosaic
=> https://... Label  a link (links sit side by side and wrap)
Plain text            a paragraph
## Heading            a section heading
* Item                a bullet
```

A ` ```mosaic ` block sets the characters: `fill` (the letters, used in turn), `shadow` and `texture` (the background pattern).

## Files

- `site.gmi`: the content
- `build.py`: turns it into `index.html` (generated, so not kept in the repository)
- `effects.js`: the letter effects and keypad sound on the homepage, added into the page by `build.py`
- `lab.py`: builds the effects lab, `effects-lab.html`, published at `/lab/` (also generated)
- `.github/workflows/deploy.yml`: builds and publishes on every push
- `LICENSE`: the MIT licence for the code

## Licence

The code is under the [MIT licence](LICENSE): use, change and share it freely, keeping the copyright notice. The name and words on the site are Hanna Zoon's.

The lab's effects inspired by *The Way of Code* (each says so in its description, including some unpublished drafts in `lab.py`), and their homepage versions in `effects.js`, are original code written for the character grid, inspired by the themes of *The Way of Code*. No code or words are copied from it: its concept and words are © Rick Rubin, and its website and art © Anthropic.

Made by Hanna Zoon with Claude.
