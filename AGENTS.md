# Writing for unborked.lol

These rules apply to any prose an agent writes or edits in this repo: posts, captions, alt text, descriptions, titles. The goal is that it reads like Jordan wrote it at the bench, not like a model wrote it.

## Don't write like a model

- **No clipped fragments for rhythm.** "The waiting is cut." "No kit required." "That's the whole trick." Write the full sentence or leave it out.
- **No reassurance or meta notes.** Don't tell the reader something is real, honest, unedited or tested ("using a real agent", "no cherry-picking"). If it matters, show it.
- **Few em dashes.** Use a comma, parentheses or a new sentence. One per post is plenty.
- **No "not X, but Y" or "it's not just X, it's Y".** Say what the thing is.
- **No triplets by reflex.** Don't group things in threes for cadence. List as many as there are.
- **No bolded lead-ins on every bullet.** Bold a term only when a reader scanning the page needs to find it.
- **No "Punchy Phrase: Explanatory Subtitle" titles by default.** A plain, specific title is better.
- **No rhetorical-question headings** ("Why Skip the Kit?"). Use a heading that states the point.
- **Banned words:** delve, seamless, robust, leverage, elevate, unlock, game-changer, crucial, journey, tapestry, testament, effortless, supercharge.

## Captions and alt text

- A caption is optional. Add one only when it says something the image and the surrounding paragraph don't, such as where the photo was taken, a measurement, or what went wrong.
- When there is a caption, write it as a plain description: "The microscope post, edited twice with a local agent." Not a tagline.
- Alt text describes what's in the image for someone who can't see it. It isn't a caption and isn't marketing.

## Sounding like a person

- First person, past tense for what happened: "I printed", "it cracked", "I switched to build123d".
- Specific beats polished. An exact number, an error message or a mistake is worth more than a smooth sentence.
- Uneven is fine. Not every paragraph needs a closing line.
- If a sentence would fit on any blog, cut it or make it specific to this build.

## 3D CAD Renders and Models

- **OpenSCAD PNG background (light + dark themes):** Render at `2x` resolution (`2400x1800`) with `--colorscheme Tomorrow` (`#f8f8f8` canvas), key the flat `#f8f8f8` background to `alpha = 0`, and downsample with Lanczos to `1200x900` RGBA PNG so one image adapts cleanly to both `#f3f2ee` (light) and `#111315` (dark) with roughly 15–20% margin/bleed around the full subject.
- **GLB interactive previews:** Build multi-part `.glb` files via `scripts/stl_to_glb.py` for `<ModelViewer>`, which uses a transparent canvas over `bg-muted/30` so it adapts to both light and dark themes.
- **Part color order:** Use `#2ca8a0` (teal) for the primary printed part and `#c85a17` (ultra-orange) for the second/mating printed part, matching `src/styles/theme.css`. For assemblies with 3–6+ distinct printed parts (such as `cup_gimble`), extend with `Tomorrow` accents: `#4271ae` (slate blue), `#718c00` (olive), `#8959a8` (purple), and `#eab700` (ochre).
- **Non-printed hardware:** Color reference shafts, posts, and magnets `#8e969e` (neutral metallic gray), and fasteners (bolts, nuts) `#4f565e` (dark steel). Never render multi-part assemblies from a single merged STL if parts have different roles.
- **Cutaway faces:** On single-part `#2ca8a0` cutaways, color the cut plane `#c85a17`. On multi-part assembly cutaways, subtract per part using a darker shade of each part's color (`#238c85`, `#a84910`, `#757d85`, `#3b4148`) so mating parts and hardware stay distinct.
