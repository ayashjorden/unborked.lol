# Blog Migration & Rebranding Handover Snapshot

## 1. Current State & Pain Points
* **Current Domain:** `powerupsolderon.com` (redirecting to Google Blogger).
* **Current Content Mix:** Electronics, tinkering, homelab, gaming, and food recipes.
* **Key Frustrations:**
  * **Publishing Friction:** Blogger lacks native Markdown support, creating friction when formatting code, diagrams, and technical write-ups.
  * **Identity Crisis:** The domain name `powerupsolderon.com` is overly specific to electronics/gaming and clashes with food recipes.
  * **Look & Feel:** Unsatisfied with the current Blogger theme, structure, and overall presentation.
  * **Publishing Cadence:** Slow publishing rate (partially driven by editor friction and lack of motivation with the current setup).

---

## 2. Agreed-Upon Strategy & Architecture
To minimize cost ($0 hosting), eliminate design fatigue, and align with an engineering workflow, the target architecture is a **static site powered by Markdown and Git**.

### Content & Branding Split
* **Food Recipes:** Decouple from the main tech blog. Either move to a separate platform/domain or re-introduce later under a broader umbrella brand (e.g., "The Mess Hall").
* **Domain Candidates:** Shifting away from `powerupsolderon.com` toward a broader umbrella like **`dadsfortress`** (e.g., `.com`, `.tech`, `.build`, `.gg`, or `.dev`) to comfortably house electronics, tinkering, homelab, and gaming.

### Technical Stack
* **Static Site Generator:** **Astro**
* **Theme:** **AstroPaper** (open-source, developer-focused, zero-design-required template with built-in dark/light mode, search, tagging, and Shiki syntax highlighting).
* **Authoring Workflow:** Pure Markdown (`.md`) files written locally in an IDE (VS Code, Neovim, etc.).
* **Hosting & CI/CD:** **GitHub Pages** paired with standard **GitHub Actions** (`actions/deploy-pages`) for automated builds on `git push`.
* **Comments (Optional):** **Giscus** (uses GitHub Discussions as a free, ad-free, static-compatible backend) or **Utterances**.

---

## 3. Actionable Next Steps

### Phase 1: Export & Local Proof of Concept
1. **Export Blogger Content:**
   * Navigate to Blogger Dashboard $\rightarrow$ **Settings** $\rightarrow$ **Manage blog** $\rightarrow$ **Back up content** $\rightarrow$ **Download** (retrieves the `.xml` archive).
2. **Initialize AstroPaper:**
   * Fork or clone the [AstroPaper repository](https://github.com/satnaing/astro-paper).
   * Run `npm install` and `npm run dev` locally to verify the out-of-the-box look and feel.
3. **Test Migration:**
   * Convert one existing electronics/tinkering post from the Blogger export into a Markdown file (manually or via a tool like `blogger-to-markdown` / custom Go script) and drop it into `src/content/blog/`.

### Phase 2: Deployment Pipeline
4. **Configure GitHub Pages:**
   * Push the Astro project to a new GitHub repository.
   * Add the standard Astro GitHub Actions deployment workflow (`.github/workflows/deploy.yml`).
   * Verify the live build on the default `*.github.io` subdomain.

### Phase 3: Rebrand & Cutover
5. **Finalize Domain:**
   * Lock in the new domain name (e.g., `dadsfortress.*`) and purchase via a registrar.
6. **DNS Cutover:**
   * Point the new custom domain's DNS records to GitHub Pages and enable HTTPS in the repository settings.
   * (Optional) Set up 301 redirects from `powerupsolderon.com` to the new domain to preserve any existing links/SEO.
