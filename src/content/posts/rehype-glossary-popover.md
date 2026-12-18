---
author: Jordan Bar
pubDatetime: 2026-12-17T10:00:00-08:00
draft: false
title: "Your Astro Blog Has an Acronym Problem"
tags:
  - software
  - astro
  - open-source
description: A build-time Rehype plugin that turns one central glossary into hover and focus popovers across a whole site, with pluggable sources and no client-side JavaScript.
---

Posts on technical blogs such as this one jump between CAD, electronics, and backend work, so almost every reader hits an acronym from someone else's field. **`rehype-glossary-popover`** keeps the definitions in one file and attaches them to matching words at build time. Hover, tap, or tab on PETG or HDMI in this sentence to see it live: the first definition comes from a local JSON file, the second from Wikipedia, and more backends are planned.

## Architecture

The plugin runs as Markdown is compiled to HTML. It asks each source for its terms, merges them, and inlines each definition directly into the markup, so the browser receives plain HTML and CSS with no script to load. If two sources define the same term, the first one listed wins.

A `source` is defined as a _name_ and a _load()_ function that returns terms, so you can add a new backend without changing how terms are matched. Four Source adapters ship with the package:

| Source            | Reads from                                            |
| ----------------- | ----------------------------------------------------- |
| `fileSource`      | A local JSON or YAML file                             |
| `objectSource`    | A plain object in your config                         |
| `wikipediaSource` | The first sentence of each term's Wikipedia summary   |
| `fetchSource`     | Any async lookup you write, cached on disk for 7 days |

This is the Astro 7 setup on this site, trimmed to the relevant parts:

```ts
// astro.config.ts
import { unified } from "@astrojs/markdown-remark";
import rehypeGlossary, {
  fileSource,
  wikipediaSource,
} from "rehype-glossary-popover";

export default defineConfig({
  markdown: {
    processor: unified({
      rehypePlugins: [
        [
          rehypeGlossary,
          {
            sources: [
              fileSource("./src/data/glossary.json"),
              wikipediaSource(["HDMI", "OpenSCAD"]),
            ],
          },
        ],
      ],
    }),
  },
});
```

Then import `rehype-glossary-popover/styles.css` in your global stylesheet and override variables such as `--glossary-bg` and `--glossary-accent` to match your theme.

By default, only the first mention of a term in each post gets a popover. Headings, links, and code are left alone.

## Unborked

- **The popover closed before you could click its link:** A small gap separates the word from the popover, and crossing it ended the hover. An invisible `::after` strip now bridges the gap, so the popover stays open on the way to "Learn more".
- **"The next step" became a CAD file format:** Matching ignores case by default, so the everyday word "step" picked up the definition for STEP files. Setting `"caseSensitive": true` on that entry fixed it. Do the same for any acronym that is also an ordinary word.
- **Remote definitions and links needed sanitization:** Definitions can come from a remote source, so they are inserted as escaped text, and links must be `http`, `https`, or site-relative. Anything else is dropped. Use `0.1.5` or later.

## Links & Takeaways

- **Source & Files:** [github.com/ayashjorden/rehype-glossary-popover](https://github.com/ayashjorden/rehype-glossary-popover) (MIT), or `pnpm add rehype-glossary-popover`.
- **Write your own definitions first:** Local entries can say why a term matters in your posts. Wikipedia is a good fallback for widely known terms.
- **Let an agent do the first pass:** The package includes a `glossary-setup` skill that has a coding agent scan your repo for terms and wire up the plugin.
- **Adapters wanted:** MDN, Wiktionary, and Notion sources are all open for contributions.
