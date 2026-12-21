# Extracted Archives: style guide

The single style guide for the project: website, zine, boards, slides, maps, diagrams, Blender renders and any image used anywhere. The zine (Extracted Archives, Dec 2026) is the reference for how print should look; this website follows the same rules.

Aim: techno naturalism. Biological matter shown quietly and realistically; the machine reading it shown in one signal colour. White space, maps and data first, bare minimum text.

## Writing rules

These apply to every title, label, caption, slide and board.

- No eyebrow labels above titles.
- No em dashes. Use a comma, a colon or a full stop.
- No dots or symbols between words in titles or labels (no middle dots, bullets or slashes as decoration). Use a comma or a line break.
- No line dividers.
- One level of headings at most below the title. If a page needs more, split it.
- No letter spacing (tracking 0) anywhere.
- Plain words. Short captions. Every figure, fact and category has a bracketed source tag, e.g. `[IPSM 2024]`, that resolves to a full reference. No inferred or undocumented categories.

## Colour

The rule: anything peat or land is dark blue-green, anything data or tech is chartreuse. Everything else is paper, ink and grey.

| Name | Hex | Use |
|---|---|---|
| Chartreuse | #C2EC5A | Data and tech: campuses, grid, data elements, terminal text on dark, the one highlight in a render |
| Deep peat | #0F3436 | Peat and land graphics, bog-side panels, shadow tint in renders and photos |
| Night green | #142629 | Data-side dark panels, photo overlays for data images |
| Ink | #1B1D1C | Text, linework, outlines around chartreuse, website ground |
| Paper | #F4F4F1 | Page ground, highlights in duotones, caption bars, text on dark |
| Rule grey | #B9BCB8 | Grids, empty cells, fold ticks, secondary text on dark |
| Grey text | #5E6360 | Source tags, credits, row headings, secondary text on paper |

Chartreuse on paper is 1.2:1, so on paper it is only ever a fill or a line with an ink outline, never text. It is out of the CMYK range and prints duller; proof before a print run. Keep it to about 1% of any page or frame.

## Type

| Job | Face | Size guide |
|---|---|---|
| Titles and headers | Slight Chance Mono Regular (DJR, Adobe Fonts) | Zine covers 44 to 50 px; page and board headers 24 px; slide titles 40 to 60 pt; board titles 72 pt and up |
| Captions, subtitles, labels, legends, tags, data | IBM Plex Mono Regular | 7 to 9.5 px in graphics; 8.5 to 10 pt on pages; 14 to 18 pt on slides |
| Body text and list items | Crimson Pro (Light for running text) | 9 to 11 pt print; 18 to 24 pt slides |
| Terminal lines on dark panels | IBM Plex Mono, chartreuse | Led by a solid chartreuse block |

Slight Chance Mono is the project's voice: every title and header uses it, always in capitals, never italic, never bold. Do not substitute it in a final output. Share Tech Mono is allowed only as a screen placeholder in previews. Place graphics in InDesign as PDF so the fonts travel with them.

## Website

Files: `index.html` is the site, `presentation.html` is the scrolling presentation. Styles are in `assets/css/site.css`, scripts in `assets/js/`, and media new to the site in `assets/media/`. Photos, maps and videos shared with the presentation stay in `media/`. Fonts load from Adobe Fonts (kit `dop6ymn`, Slight Chance Mono) and Google Fonts (IBM Plex Mono, Crimson Pro).

Type roles, set once in `site.css` as `--title`, `--mono` and `--body`:

| Role | Face | Where |
|---|---|---|
| Titles and headers | Slight Chance Mono, capitals | Page titles (h1 to h3), map layer names, storyboard step headings, zoom levels, bibliography section headings, "Next" links |
| Captions and subtitles | IBM Plex Mono | The line under each heading (`.lead`), map layer descriptions and sources, storyboard captions, source tags, timeline years, buttons, menu tabs |
| Body | Crimson Pro Light | Running text, descriptions, bibliography notes |

Diagrams on the site use three levels of text, set by class so every diagram matches:

| Class | Level | Face and size | Use |
|---|---|---|---|
| `d1` | 1 | Slight Chance Mono, 19 px or more, paper | Axis titles, the diagram's own title, main nodes |
| `d2` | 2 | Slight Chance Mono, 15 to 19 px, paper | The project's outputs and secondary nodes |
| `d3` | 3 | IBM Plex Mono, 12 px, rule grey, sentence case | Axis steps, arrow words, precedent names, notes. `d3 l` makes it chartreuse |

Keep one level 1, a few level 2, and everything else level 3. If a diagram looks busy, move labels down a level before adding anything. Repeated labels become one caption below the diagram. On the site, project outputs are chartreuse dots and precedents are hollow grey dots.

## Blender renders

Every model render must look like it came from the same camera, light and film. The model stays realistic (true materials, real scale, real light); the grade is what ties it to the project.

Scene setup, shared by every file:
- Colour management: AgX view transform, look "Medium Low Contrast". Exposure 0, gamma 1.
- Light: one overcast HDRI (soft, low contrast, Irish sky), rotated so light falls from the upper left. No coloured lights. Sun, if used, at low strength and low angle.
- Camera: 50 mm for perspective views, orthographic for sections and plans. Eye level 1.6 m for human views. Same aspect ratio within a set.
- Materials: realistic peat, water, moss, soil and concrete. Data and tech elements (servers, cables, sensors) may carry a small chartreuse emissive (#C2EC5A, strength 2 to 5) as the one signal in the frame. Nothing else glows.
- World background: render transparent or paper #F4F4F1 for cutaway and section views; full environment for landscape views.

The grade, built once as a node group (call it `EA_grade`) and appended into every .blend, so all renders share it:
1. Render Layers into Color Balance (Lift Gamma Gain). Lift tinted toward deep peat: R 0.97, G 1.00, B 1.01, so shadows cool to dark blue-green. Gamma 1.00 neutral. Gain neutral or a touch warm (R 1.01).
2. Hue Saturation Value: saturation 0.82, value 1.00. Keeps realism but mutes colour toward the palette.
3. Grain: a Texture node with a fine Noise texture (size about 0.25), mixed with Mix set to Overlay, factor 0.04 to 0.06. Fine and monochrome, never blotchy.
4. Optional Glare (Fog Glow, threshold 1.0) only when the frame has a chartreuse emissive. Otherwise no glare or bloom.
5. Composite out. Save renders as 16-bit PNG or EXR, then export 8-bit for layouts.

If grading outside Blender instead (Photoshop Camera Raw or Lightroom), use the same values for every render: Color Grading, Shadows hue 185, saturation 20; Midtones neutral; Highlights neutral; Blending 50, Balance minus 20. Saturation minus 15. Grain amount 15, size 15, roughness 50. Do not mix the Blender grade and the Camera Raw grade on the same image.

Check a new render against an existing one side by side before using it: shadow tone, grain and saturation should match.

## Images and photographs

Every image that is not a render takes one of two treatments, chosen by what it shows.

Black and white: archive and historical photos (NLI and similar), people, protest and documentary images. Fully greyscale, contrast about 0.95, blacks at ink #1B1D1C, whites at paper #F4F4F1. No sepia, no warm tint. Archive photos always stay black and white.

Colour overlay, by side of the project:
- Bog and land images (bogs, peat cutting, landscape, soil): a duotone of deep peat #0F3436 in the shadows to paper #F4F4F1 in the highlights.
- Data and infrastructure images (servers, data centres, grid, cables): greyscale under a night green #142629 overlay at about 60 percent, as on the zine's server cover. Chartreuse may mark one subject with a small glow, never as a full tint.

The same grain as the renders (fine, monochrome, about 4 percent) can sit on photos so renders and photos match on a spread. Every photo carries its credit and licence in its caption and in the project's photo credits file; CC BY-SA images keep that licence when edited.

## Maps and diagrams

- Ground paper or transparent. Coast and outlines in ink 0.7 to 0.8 px; borders dashed.
- No labels, leaders or glows on the map itself. A north point top right. The legend sits bottom left, left aligned, in IBM Plex Mono. Credits go in a separate text frame, not inside the map.
- Peat as a dot field on a 2.5 km grid, dot area by share of peat: raised solid deep peat, blanket deep peat at 45 percent, fen a paper dot with a deep peat ring, other peat soils a thin ring, Northern Ireland survey as squares.
- Data centres as fixed-size chartreuse squares with an ink outline. Grid as chartreuse lines in three weights (400 kV 2.8 px, 220 and 275 kV 1.7 px, 110 kV 1.0 px).
- Matrices: one shared scale stated on a scale bar, a 4 by 4 grid, every label on the same left edge, a single header line at the top (title in capitals, legend swatches, source tag).
- Periodic table and other category charts: categories shown by outline colour (deep peat, chartreuse), with a chartreuse fill and deep peat outline only where both sides meet. Unused cells as empty rule grey outlines.
- Diagrams use the same palette and fonts, with the three text levels above. Thin lines, square ends, no shadows, no rounded cards, no gradients.

## Layout

- Lots of white space: about 85 percent paper, 10 percent ink, 4 percent deep peat, 1 percent chartreuse.
- A strict grid; content aligns to a shared left edge.
- Dark panels (deep peat for the bog side, night green for the data side) are used for covers and section openings only, with paper or chartreuse text.
- Fold marks and crop ticks in rule grey at the edges only; no lines drawn across a page.
- Print: PDF/X-4, images at 240 ppi effective or more, proof chartreuse first.

## Checklist before anything leaves the project

- Titles and headers in Slight Chance Mono capitals, captions and labels in IBM Plex Mono, body in Crimson Pro, no tracking.
- Diagrams use three text levels at most.
- Colours only from the palette; chartreuse never as text on paper.
- Renders use `EA_grade`; photos are black and white or the overlay for their side; grain matches.
- No eyebrows, em dashes, decorative dots or dividers, no stacked subheadings.
- Every fact and figure has a source tag and a full reference.
