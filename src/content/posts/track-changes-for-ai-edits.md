---
author: Jordan Bar
pubDatetime: 2026-12-20T20:00:00-08:00
draft: false
title: "Accept, Refine, Revert: Arguing With My Agent in astro dev"
tags:
  - software
  - astro
  - open-source
description: I got tired of hopping between editor and browser to judge my agent's rewrites, so I put the original and a revert button right on the page.
---

Getting an agent to rewrite a sentence is easy. Deciding whether the new one is better is the slow part, and I was hopping between my editor and browser. **`astro-dev-ai-annotate`** moves that workflow onto the page: select text in your running Astro site, say what's wrong with it, and judge the results as if you're a reader.

![Selecting a sentence on the page, asking an agent to change it, refining the result, then accepting it](../../assets/images/projects/astro-dev-ai-annotate/review-loop.gif)

_Two rounds on an old recipe post, using a real agent. The waiting is cut._

## Architecture

The plugin is an Astro dev toolbar app plus a small middleware on the dev server. None of it ends up in the built site.

Ask an agent what it changed and you get its version of the story. The plugin doesn't ask: the server snapshots the project's text files before the agent runs, then compares them when it's done. Every modified block of lines lights up right on the page. Hover over it to see the original and three buttons:

- **Accept** clears the highlight.
- **Refine** asks for another edit. The agent also gets the earlier text and your last request, so "closer to the original" means something to it.
- **Revert** restores that one change, and refuses if you have edited those lines since.

It works with a local CLI agent, a webhook, or any OpenAI-compatible API:

```ts
// astro.config.ts
import astroDevAiAnnotate, { commandRelay } from "astro-dev-ai-annotate";

export default defineConfig({
  integrations: [
    astroDevAiAnnotate({ relay: commandRelay({ preset: "claude" }) }),
  ],
});
```

Refine exists because the first rewrite is rarely the one I keep. Take this post's title. It started as "Track Changes for AI Edits, Without Leaving astro dev", and the next round gave me "Seamless Track Changes for AI Edits in astro dev", which sounded even more like AI. It took a few more rounds to get to the one at the top of the page.

## Unborked

- **The page reloaded and lost the result:** Saving a post mid-edit triggers a full reload, leaving the agent's reply with nowhere to land and the card without a revert button. Now the page checks the server on load for anything it missed.
- **Accepting a follow-up edit brought back the previous one:** Every revision used to be tracked separately, so clearing the newest highlight just uncovered the older one underneath. Refined edits now link back to the versions they replaced, and accepting the latest clears the whole chain.
- **The Send button moved out from under the pointer:** Pressing the mouse collapsed the queue, which shifted the layout before the click finished. Collapsing on `click` instead of `mousedown` fixed it.

Two limits remain. Revert history lives in memory, so restarting the dev server loses it. Changes are also tracked by line, so a one-word edit to a one-line paragraph shows the whole paragraph as the original.

## Links & Takeaways

- **Source & Files:** [github.com/ayashjorden/astro-dev-ai-annotate](https://github.com/ayashjorden/astro-dev-ai-annotate) (AGPL-3.0), or `pnpm add -D astro-dev-ai-annotate`. Refine needs `0.2.0` or later.
- **Review where the work will be read:** A sentence that looks fine in a diff can still be wrong under its heading.
- **Commit before you let an agent in:** Per-change revert is convenient, but Git is the safety net.
