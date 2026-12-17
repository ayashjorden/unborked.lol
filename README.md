# unborked.lol

Hardware builds, homelab experiments, software notes, and occasional recipes — ideas worth borrowing.

Built with [Astro](https://astro.build/) and [AstroPaper](https://github.com/satnaing/astro-paper), managed via `mise`, `hk`, and `Pkl`.

## Local Development

```sh
mise run install   # Install dependencies with pnpm
mise run dev       # Start local dev server at http://localhost:4321
mise run build     # Type-check, build static site, and index with Pagefind
mise run preview   # Preview production build
mise run gen       # Regenerate .github/workflows/*.yml from Pkl templates
mise run lint      # Run hk check (editorconfig, mise, pkl, eslint, prettier, etc.)
mise run fix       # Auto-fix formatting and lint issues
```

## Licensing

- **Content (`src/content/`, `src/assets/`, `public/`):** All Rights Reserved — see [CONTENT_LICENSE](CONTENT_LICENSE).
- **Theme & Template Code:** MIT License — see [LICENSE](LICENSE).
