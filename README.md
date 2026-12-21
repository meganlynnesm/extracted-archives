# extracted-archives
Sem2: Final

Extracted Archives is the project website for the CDP colloquium (GSAPP, Columbia). It reads Ireland's bogs and data centres as two archives steeped in extraction.

The site has two pages:

- `index.html`: the project website, with a landing video and tabs for each part of the project.
- `presentation.html`: the scroll-through presentation made for the final review, following the order of the review deck.

Live at `https://meganlynnesm.github.io/extracted-archives/`.

## The website (`index.html`)

A landing page with the bog video playing behind the title. The menu button opens a row of tabs:

1. Project: the project in one sentence, with the full description underneath.
2. Methodology: computational and design modes, the modes of design and computation diagram, then precedents.
3. Sequence: the storyboard, then the system diagram.
4. Concept: map series with layers you can switch on and off, the archive timeline, archive receipts, the vertical section and shared elements.
5. Data: still to come.
6. Bibliography: books, articles, essays, reports and 104 news headlines, with filters for the news.
7. Presentation: opens `presentation.html`.

The website is plain HTML, CSS and JavaScript with no build step. Edit `index.html` and the files in `assets/` directly.

## The presentation (`presentation.html`)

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
11. Zine: the Extracted Archives zine as a book to flip through (side A, 12 pages in reading order), and side B flat. Pages cut from `PM_final_zine.pdf` into `assets/media/zine/`.
12. Footer link to `loop.html`: the bog to server hall video, full screen and looping (`media/poster_loop.mp4`).

## Files

```
index.html                 the website (edit by hand)
presentation.html          the scroll presentation (built, do not edit by hand)
loop.html                  full screen bog to server hall loop, for the screen beside the poster
STYLE.md                   project style guide: colour, type, diagrams, renders, images
assets/css/site.css        website styles
assets/js/                 website scripts: menu and tabs, storyboard, map layers, news filters
assets/media/              images used only by the website, and its copy of the archive timeline
media/                     videos and images shared by both pages
media/sb/                  storyboard images
media/maps/                map layers
media/timeline/            the presentation's archive timeline (p5.js) and its photos
src/template.html          presentation template: edit this
src/build.py               builds presentation.html from the template
src/diag.svg.txt           system diagram (SVG)
src/map.svg.txt            positioning map (SVG)
tools/server-hall/         three.js scene used to render the server hall mock-up
.nojekyll                  lets GitHub Pages serve the files as they are
```

## Edit and rebuild the presentation

Edit `src/template.html` (or the storyboard data and opening scripts in `src/build.py`), then run:

```
python src/build.py
```

This writes `presentation.html` in the repository root. It does not touch `index.html`.

## View it locally

The presentation scrubs video with the scroll, which needs a server that supports byte ranges. Python's built-in server does not, so use:

```
npx http-server -p 8080
```

and open http://localhost:8080 for the website or http://localhost:8080/presentation.html for the presentation. Opening the files straight from the folder will not play the videos properly.

## Publish with GitHub Pages

Settings, Pages, Deploy from a branch, `main`, folder `/ (root)`.

## Fonts

See `STYLE.md` for the full rules.

- Titles and headers: Slight Chance Mono (DJR, Adobe Fonts), always in capitals, through the Adobe Fonts web project `dop6ymn` (CSS name `slight-chance`), falling back to Share Tech Mono. If titles fall back on GitHub Pages, add the Pages domain to the web project on fonts.adobe.com. Do not commit the font files: the Adobe Fonts licence does not allow it.
- Captions, subtitles and labels: IBM Plex Mono. Body: Crimson Pro. Both load from Google Fonts.
- No letter spacing anywhere.

## Media and sources

- Blender renders (bog intact, labelled bog, server elevation, servers into bog, annotated servers) and the Planetary Media film: Megan Mackin.
- Server hall mock-up: rendered in three.js for this project (`tools/server-hall`). Material textures from ambientCG (CC0): Sheet Metal 001 and 002, Metal 012, Painted Metal 004, Corrugated Steel 005.
- Storyboard and timeline photographs: each image's source and link is shown in the site (storyboard popups and timeline captions).
- Map layers: Irish Peat Soils Map (Gilet et al. 2024) and NI peatland survey 1988; CORINE Land Cover 2018 (EPA; UKCEH, OGL); OpenStreetMap contributors (ODbL), Nov and Dec 2026; Atlas of Data Centre Politics, Oct 2026.
- Data: CSO Data Centres Metered Electricity 2025; OpenStreetMap via Overpass (ODbL); O'Connell, Molloy and Jennings 2020 (Glenulra pollen); Rosca et al. 2018 (Liffey Head Bog metals); CEDaCI 2019 and 2020; USGS; Viegand Maagøe 2024 (Nordic Council of Ministers, server materials). The full list with notes is on the website's Data tab.
- Bibliography: the full list with notes is on the website's Bibliography tab.

## Server hall tool

```
cd tools/server-hall
npm install three@0.160.0
npx http-server -p 8765
python cap3.py 1920 frames 192
```

`hall3.html` is the scene; `cap3.py` renders frames with Playwright and Chrome. The loop is 8 seconds at 24 fps.
