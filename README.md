# extracted-archives
Sem2: Final

Extracted Archives is a scroll-through presentation website for the CDP colloquium final review (GSAPP, Columbia). It reads Ireland's bogs and data centres as two archives steeped in extraction, and follows the order of the final review deck.

## What is in the site

1. Opening: the intact bog glitches into a walk down a data centre server hall, then into the archive. The two videos move with the scroll.
2. Introduction: the bog render with species labels.
3. The data centre equivalent: the server hall mock-up.
4. Two archives: intact bog, labelled bog, glitch, servers, labelled servers.
5. System diagram.
6. Positioning: modes of design and computation, over the server elevation render.
7. Storyboard: hover or tap any image for its source and link.
8. Extraction: the servers-into-bog render.
9. Prototypes walk-through: archive timeline (live, drag sideways), archive receipts, vertical section (Planetary Media film), shared elements (table to ring diagram).
10. Prototype archive: earlier prototypes in a sideways gallery, each linking to its live page.
11. Footer link to `loop.html`: the bog to server hall video, full screen and looping (`media/poster_loop.mp4`).

## Files

```
index.html                 the site (built, do not edit by hand)
loop.html                  full screen bog to server hall loop, for the screen beside the poster
media/                     videos and images the site uses
media/sb/                  storyboard images
media/timeline/            the horizontal archive timeline (p5.js) and its photos
src/template.html          page template: edit this
src/build.py               builds index.html from the template
src/diag.svg.txt           system diagram (SVG)
src/map.svg.txt            positioning map (SVG)
tools/server-hall/         three.js scene used to render the server hall mock-up
.nojekyll                  lets GitHub Pages serve the files as they are
```

## Edit and rebuild

Edit `src/template.html` (or the storyboard data and opening scripts in `src/build.py`), then run:

```
python src/build.py
```

This writes `index.html` in the repository root.

## View it locally

The opening scrubs video with the scroll, which needs a server that supports byte ranges. Python's built-in server does not, so use:

```
npx http-server -p 8080
```

and open http://localhost:8080. Opening `index.html` straight from the folder will not play the opening.

## Publish with GitHub Pages

Settings, Pages, Deploy from a branch, `main`, folder `/ (root)`. The site then runs at `https://meganlynnesm.github.io/extracted-archives/`.

## Fonts

- Titles: Slight Chance Mono (DJR, Adobe Fonts). The CSS asks for `'Slight Chance Mono'` and `'slight-chance-mono'` first and falls back to Share Tech Mono.
- Titles use Slight Chance through the Adobe Fonts web project `dop6ymn` (linked in the `<head>` of `src/template.html` and `media/timeline/index.html`, CSS name `slight-chance`). If the titles fall back to Share Tech Mono on GitHub Pages, add the Pages domain to the web project on fonts.adobe.com. Do not commit the font files: the Adobe Fonts licence does not allow it.
- Labels: IBM Plex Mono. Body: Crimson Pro. Both load from Google Fonts.
- All titles are set in capitals with no letter spacing.

## Media and sources

- Blender renders (bog intact, labelled bog, server elevation, servers into bog, annotated servers) and the Planetary Media film: Megan Mackin.
- Server hall mock-up: rendered in three.js for this project (`tools/server-hall`). Material textures from ambientCG (CC0): Sheet Metal 001 and 002, Metal 012, Painted Metal 004, Corrugated Steel 005.
- Storyboard and timeline photographs: each image's source and link is shown in the site (storyboard popups and timeline captions).
- Data: CSO Data Centres Metered Electricity 2025; OpenStreetMap via Overpass (ODbL); Molloy and O'Connell 2020 (Glenulra pollen); Rosca et al. 2018 (Liffey Head Bog metals); CEDaCI 2019 and 2020; USGS.

## Server hall tool

```
cd tools/server-hall
npm install three@0.160.0
npx http-server -p 8765
python cap3.py 1920 frames 192
```

`hall3.html` is the scene; `cap3.py` renders frames with Playwright and Chrome. The loop is 8 seconds at 24 fps.
