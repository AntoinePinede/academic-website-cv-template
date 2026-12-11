# Academic website from a single CV file

A free, open-source template for a personal academic website in which **your CV is the single source of truth**.

You edit exactly one content file, `cv/cv-private.md`. On every push, GitHub Actions automatically:

- regenerates the **About** page (education, experience, academic service, skills) from your CV,
- regenerates the **Research** page (publication cards grouped by year, keyword tags, abstract toggles, work in progress) from your CV,
- rebuilds the **public CV PDF** (your CV minus personal data) and serves it from the navbar,
- publishes everything to GitHub Pages.

The full version of your CV, **including personal data, never appears on the website**: it stays in your repository and renders on demand as a *private* PDF for job applications.

No hosting fees, no website builder, no coding in your day-to-day routine: updating the site is literally *edit one file, push*. You never touch HTML.

**See it in action:**

- **A real site built with this pipeline:** [antoinepinede.github.io](https://antoinepinede.github.io/) — the author's own website, which this template is the public, reusable version of.
- **The dummy site this very repository produces:** [antoinepinede.github.io/academic-website-cv-template](https://antoinepinede.github.io/academic-website-cv-template/) — built automatically from this template's own files by the same pipeline you will use. It is exactly what your site looks like right after *Use this template*, before you add your CV (placeholder "Your Name" homepage and fictional "Alex J. Doe" CV).

## Contents

- [Credits & inspiration](#credits--inspiration)
- [Part 0 — What you need](#part-0--what-you-need)
- [Part 1 — Create your site from this template](#part-1--create-your-site-from-this-template)
- [Part 2 — Add your CV](#part-2--add-your-cv)
- [Part 3 — Personalize the pages](#part-3--personalize-the-pages)
- [Part 4 — Publish](#part-4--publish)
- [Part 5 — The everyday editing routine](#part-5--the-everyday-editing-routine)
- [Part 6 — Be findable on Google](#part-6--be-findable-on-google)
- [Part 7 — The private CV for applications](#part-7--the-private-cv-for-applications)
- [How the pipeline works](#how-the-pipeline-works)
- [Repository structure](#repository-structure)
- [Troubleshooting](#troubleshooting)
- [License](#license)

## Credits & inspiration

This template is the public, reusable version of a personal website project, and it stands on three open resources. None of their files are redistributed here (two of the three carry no license, so their content is all-rights-reserved): only links and inspiration.

- **Building instructions:** [alburycatalina/Personal-Research-Website](https://github.com/alburycatalina/Personal-Research-Website) — a beginner-friendly guide to a Quarto + GitHub Pages academic site ([example site](https://alburycatalina.github.io/)), which scaffolded the original private site this template comes from.
- **Section design inspiration:** [FChia11/gradstudent-quarto](https://github.com/FChia11/gradstudent-quarto) — the source of [francescachiaradia.com](https://francescachiaradia.com/), whose section layout inspired the terminal-style design (self-written here; its own stylesheet is not copied).
- **CV structure inspiration:** [emily-j-f/ecr-academic-cv](https://github.com/emily-j-f/ecr-academic-cv) — an early-career academic CV template that inspired the CV section organization.

The terminal-inspired styling, the CV-to-website pipeline (scripts, workflows, marker system), and this README were written specifically for this template and are released under the [MIT license](LICENSE).

## Part 0 — What you need

- a computer with a browser, and about 60–90 minutes for the initial setup;
- an email address;
- your CV in any format (PDF, DOCX, or plain text);
- nothing else: everything happens in your browser on github.com. You do not need to install anything (installing [Quarto](https://quarto.org/) locally is optional, for previewing before you push).

If you do not have a GitHub account yet, [create one now](https://github.com/signup) and confirm your email address (GitHub requires the confirmation before you can publish a site). Pick a username you are happy to see in your site's URL: it will be `https://yourname.github.io`.

**Public or private repository?** In Part 1 you will choose the visibility of your site's repository:

- **Public** (works on the free GitHub plan): the published site is public anyway, and academic CVs usually are too. But note: with a public repository, *everything in the repository* is visible to the world, including the lines between the `PRIVATE` markers (which never appear on the site itself, but are readable in the source). Also, *workflow run artifacts are downloadable by anyone signed into GitHub*, which affects the private-CV workflow of Part 7. Choose this only if your CV contains nothing you would not already publish.
- **Private** (requires a paid plan, e.g. GitHub Pro, currently about $4/month): the repository contents are visible only to you, while the published site stays public. Your CV's personal data (address, phone, referees) is then never exposed in the source. This is what the original site built on this pipeline does.

The GitHub Pages *website* itself is always public on the internet, whatever you choose.

## Part 1 — Create your site from this template

1. On this repository's page, click the green **`< > Use this template`** button (top right), then **Create a new repository**.
2. **Owner:** your account. **Repository name:** `yourname.github.io` (for example `janedoe.github.io`). This special name gives you the clean URL `https://yourname.github.io/`. (Any other name works too, but the site will then live at `https://yourname.github.io/repository-name/`, and you must set that path in `site-url` in `_quarto.yml`.)
3. Choose **Public** or **Private** (see Part 0). Leave "Include all branches" unchecked. Click **Create repository**.
4. Open the **Actions** tab of your new repository once. If GitHub shows a green button asking you to enable workflows ("I understand my workflows, go ahead and enable them"), click it. This one-time click allows the site to build itself.

You now have your own copy of every file. Nothing is personal yet: the site currently describes a fictional "Alex J. Doe". The next two parts make it yours.

## Part 2 — Add your CV

Two routes to the same result: pick one.

### Route A — with an AI assistant (recommended, ~15 minutes)

1. Open [for-ai/PROMPT.md](for-ai/PROMPT.md) and copy its entire content.
2. Open your AI assistant (Vibe, ChatGPT, Claude, Copilot…), paste the prompt, and provide your CV along with it (paste the text or attach the file).
3. The AI returns a completed `cv/cv-private.md` plus a short list of personalization edits. **Review it before using it:** check that your personal data (address, phone, referees, birth date) is wrapped in `PRIVATE` markers, that every publication is present, and that your name is bold (`**Yourname, A.**`) in each reference.
4. In your repository, open `cv/cv-private.md`, click the pencil icon, select all, paste the AI's version, and **Commit changes**.

**Shortcut if your AI is connected to GitHub.** Some AI assistants can be connected to your GitHub account (a "GitHub connector", as in Vibe). If yours is, you do not need to copy anything by hand: give the AI the same prompt together with your CV and the address of your repository, and it can create and commit all the files for you — the converted CV, the personalization edits, everything. The connector is a convenience, not a requirement: without it, any AI assistant works, and you transfer its output yourself as described in step 4. Either way, review the result (see step 3).

### Route B — by hand (~45–90 minutes)

Open `cv/cv-private.md` and replace the dummy content ("Alex J. Doe", University of Example) with your own, section by section. The file's comment header and [cv/README.md](cv/README.md) document everything, including the marker system summarized below.

### The marker system in one table

Every block of your CV is classified by invisible HTML-comment markers, which decide where each piece is allowed to appear:

| Marker | Meaning | Public site | Public PDF | Private PDF |
| --- | --- | :-: | :-: | :-: |
| *(none)* | normal public content | ✔ | ✔ | ✔ |
| `<!--PRIVATE-->` | personal data (address, phone, referees…) | ✖ | ✖ | ✔ |
| `<!--PUBLIC-->` | public content kept out of the application PDF (e.g. "References available upon request") | ✔ | ✔ | ✖ |
| `<!--WEB-->` | website-only lines (publication-list subheadings) | ✔ | ✖ | ✖ |
| `<!--PDF-->` | PDF-only lines | ✖ | ✔ | ✔ |
| `web-meta` comment | website metadata for a publication (keyword tags, presented-at chip, abstract toggle) | ✔ | ✖ | ✖ |

The pipeline **fails loudly** on unbalanced markers: a malformed edit breaks the build visibly instead of leaking personal data silently.

## Part 3 — Personalize the pages

Six small edits, all in the GitHub web UI (open the file → pencil icon → edit → *Commit changes*). Search for the placeholders to replace:

| File | What to replace |
| --- | --- |
| `_quarto.yml` | `Your Name`, the one-line `description`, `site-url` (e.g. `https://yourname.github.io/`), the footer line |
| `index.qmd` | name, subtitle, the five icon links (GitHub, ORCID, LinkedIn, Google Scholar, email), the keywords line, the bio (2–4 sentences), the first news entries |
| `templates/research-head.md` | your 3–4 research keywords and your research statement (2–3 paragraphs) |
| `scripts/generate_site.py` | `NAME_VARIANTS` (every form your name takes in references, e.g. `("Doe, A.", "Doe, A. J.")`) and `LINKS` (institutions to auto-link on the About page) |
| `.github/workflows/publish.yml` | `OWNER: "Your Name"` (the CV PDF footer) |
| `scripts/make_private_cv.sh` | `OWNER="Your Name"` (same, for the private PDF) |

The styling (`styles.css`), the page templates' headings and the workflows' logic can also be customized later, but none of it is required: the defaults produce a complete, coherent site.

To use a real photo instead of the placeholder: upload a JPG/PNG under `assets/images/` via the GitHub web UI (binary files cannot be added by editing text), then change the `about.image` path in `index.qmd`.

### Make the design your own (all optional)

Nothing below is required — the defaults produce a complete, coherent site. But once the repository is yours, so is every line in it, and you are free to rework the design entirely. All the files are plain text, so you can ask your AI assistant to restyle things for you: paste the relevant file into the chat and say what you want changed.

- **Colors** — everything lives in `styles.css`. The default is a green, terminal-inspired palette: search for the hex codes (`#16a34a`, `#166534`, …) and replace them with yours to change the site's accent color throughout.
- **Fonts** — the Google Fonts are loaded in `header.html` and applied in `styles.css` (search for `font-family`).
- **Overall theme** — `format.html.theme.light` in `_quarto.yml` accepts any [Bootswatch theme](https://bootswatch.com/) (`cosmo`, `litera`, `morph`, …), which changes the general look in one line.
- **Navbar tabs** — the tab list is `navbar.right` in `_quarto.yml`. To add a page (e.g. a Teaching page): create `teaching.qmd` at the repository root, add it to the `render:` list at the top of `_quarto.yml`, and add its entry to the navbar.
- **Photo in link previews** — this is the one visible extra most people want. When someone shares your site's link on LinkedIn, X or in a messaging app, the preview card shows a thumbnail image only if the site provides one. Upload a JPG/PNG photo under `assets/images/` via the GitHub web UI (binary files cannot be added by editing text), then set `open-graph.image:` to its path in `_quarto.yml` (and, for the homepage hero, the `about.image` path in `index.qmd`). Until you do, shared links show a clean title and description but no picture.

### Add a favicon (optional)

The favicon is the small square icon next to the site title in the browser tab, in bookmark lists, and next to your URL in Google search results. The template ships without one, so browsers show a generic page icon until you add yours. An SVG favicon is a plain-text file, so unlike a photo it can be created directly in the GitHub web UI, in two small edits:

1. Create the file `assets/images/favicon.svg` (**Add file → Create new file**). The simplest option is an initials monogram; replace `YN` with your initials and the two colors with yours (`#0f172a` is the dark background of the terminal-style design, `#16a34a` its accent green):

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <rect width="64" height="64" rx="13" fill="#0f172a"/>
  <text x="32" y="44" text-anchor="middle" font-family="'JetBrains Mono', Menlo, monospace" font-size="30" font-weight="700" fill="#16a34a">YN</text>
</svg>
```

2. In `_quarto.yml`, add one line under `website:` and commit:

```yaml
website:
  favicon: assets/images/favicon.svg
```

After the next green run, every built page carries the icon, and the monogram appears in the browser tab (hard-refresh to bypass the cache). Google picks it up automatically the next time it crawls the site, no Search Console step needed. One limitation: SVG favicons work in Chrome, Edge and Firefox, but Safari keeps showing its default tab icon unless you also add a PNG favicon later.
## Part 4 — Publish

1. If you have not pushed anything since Part 1, trigger the first build: **Actions** tab → **Quarto Publish** (left sidebar) → **Run workflow** → **Run workflow** button. Otherwise your last commit already started a build.
2. Wait until the run shows a green check (first run: 4–6 minutes; later runs are faster).
3. Now tell GitHub where the site lives. Go to **Settings** → **Pages** → *Build and deployment* → **Source**: select **Deploy from a branch**; **Branch**: select `gh-pages` and folder `/ (root)`; **Save**. The `gh-pages` option only appears after the first green run, because that run is what creates the branch (see the note below).
4. Wait a few minutes, then visit `https://yourname.github.io/`. Hard-refresh (Ctrl+F5 / Cmd+Shift+R) if you see nothing the first time.

**What is this `gh-pages` branch?** Your repository has two branches that matter. `main` holds your files; `gh-pages` holds the *rendered website* — the HTML pages Quarto produces — and nothing else. The workflow overwrites `gh-pages` from scratch on every successful run; you never look at it, let alone edit it. The first successful run creates the branch automatically (this is a known Quarto quirk: its publish action refuses to run if the branch does not already exist, so the workflow creates it for you); GitHub Pages then simply serves whatever is on that branch. If you ever delete the branch, the next run recreates it.

The navbar **CV** tab opens your public CV PDF; **Research** and **About** are generated from your CV. Congratulations, you have an academic website.

## Part 5 — The everyday editing routine

This is the whole point of the template. After the initial setup, your life is:

1. Edit `cv/cv-private.md` (a new publication, a new position, anything CV-related).
2. Push (i.e. *Commit changes* in the web UI).

That is it. The About page, the Research page and the public CV PDF regenerate and the site updates within a few minutes. There is nothing else to maintain.

Optional, curated step: for news-worthy events (new paper, new job, award), add a one-line entry to the news feed at the top of `index.qmd`. This is manual by design, because the news feed is a selection, not everything in the CV.

Adding a new paper is exactly one block in `cv/cv-private.md`: the reference bullet under `### PUBLISHED PAPERS` (with your name in bold), plus an optional `web-meta` comment if you want keyword tags, a "presented at" chip, or an abstract toggle on the Research page. The paper then appears on the website and in both CV PDFs automatically.

## Part 6 — Be findable on Google

Your site is live, but Google does not know it yet. Three steps, once:

1. **Verify ownership.** Go to [Google Search Console](https://search.google.com/search-console/), sign in with your Google account, add a property of type **URL prefix** (`https://yourname.github.io/`), and choose the **HTML tag** verification method. Google gives you a `<meta name="google-site-verification" ...>` tag: open `header.html` in your repository, replace the commented placeholder line with that exact tag, commit, wait for the workflow to finish (a few minutes), then click **Verify** in Search Console. Do not remove the tag afterwards: it must stay on all pages to keep your site verified.
2. **Submit the sitemap.** In Search Console, open **Sitemaps**, enter `sitemap.xml` (the full URL is `https://yourname.github.io/sitemap.xml`; Quarto generates the file automatically on every build), and submit. This tells Google the site exists and lists its pages.
3. **Request indexing.** In Search Console's search bar (URL inspection), paste your site's URL and click **Request indexing**. Google then typically indexes the site within a few days to a few weeks; you can follow queries, clicks and your average position under **Performance**.

A few more things that shape how your site appears around the internet:

- **Link previews:** `_quarto.yml` sets site-wide Open Graph and Twitter Card metadata, so LinkedIn, X and messaging apps show a proper title and description instead of raw text. Once you have a real photo, setting `open-graph.image` in `_quarto.yml` adds a thumbnail to every shared link.
- **Favicon (optional):** the little icon next to your URL in Google search results and in the browser tab. Two small edits and an initials monogram; see the end of Part 3.
- **Optional, custom domain:** if you want `yourname.com` instead of `yourname.github.io`, buy the domain and set it under **Settings** → **Pages** → **Custom domain** (then redo the Search Console verification for the new URL).

## Part 7 — The private CV for applications

The pipeline also produces the *opposite* of the public CV: the full version **including** personal data, for job and grant applications. It is never published, not even in your repository.

Whenever `cv/cv-private.md` changes, the workflow **Personal CV (private artifact)** runs automatically. Open the **Actions** tab → the latest *Personal CV (private artifact)* run → scroll down to **Artifacts** → download `CV_Private` (a zip containing the PDF). The artifact expires after 7 days; a fresh one is produced by the next run.

**Careful if your repository is public.** GitHub lets *anyone signed in* download the artifacts of a public repository's workflow runs — not only you. So this workflow is only truly private if your **repository is private**. If your repository is public, keep genuinely personal data out of it entirely: leave the `PRIVATE` blocks empty of anything sensitive (or move that data to a local copy of the CV outside GitHub), and render the application PDF locally with Quarto instead of relying on the artifact.

If you prefer rendering it locally (requires [Quarto](https://quarto.org/) with TinyTeX): `bash scripts/make_private_cv.sh`, and keep the resulting PDF to yourself.

## How the pipeline works

```mermaid
flowchart LR
    A["cv/cv-private.md<br>(single source of truth)"] -->|push to main| B["GitHub Actions<br>publish workflow"]
    B --> C["generate_site.py"]
    C --> D["about.qmd"]
    C --> E["research.qmd"]
    B --> F["public CV PDF<br>(CV minus PRIVATE data)"]
    B --> G["Quarto build"]
    D --> G
    E --> G
    G --> H["gh-pages branch"]
    H --> I["https://yourname.github.io"]
    A -->|push to main| J["Personal CV workflow<br>(private artifact)"]
    J --> K["CV_Private.pdf<br>never published"]
```

Everything under the hood, in one paragraph: your CV file carries invisible markers; a Python script derives the About and Research pages from it; a workflow builds the public PDF by stripping the marked personal data, renders the site with [Quarto](https://quarto.org/), and pushes it to the `gh-pages` branch, which GitHub Pages serves; a second workflow renders the private PDF and attaches it to the Actions run as a private artifact.

## Repository structure

| Path | Purpose |
| --- | --- |
| `cv/cv-private.md` | **Your CV — the single source of truth.** The only content file to edit |
| `cv/README.md` | Guide: the markers, the section mapping, the editing routine |
| `for-ai/PROMPT.md` | Ready-made prompt to convert your existing CV with an AI assistant |
| `index.qmd` | Home page: bio and news feed — the only hand-written page |
| `templates/` | Static furniture of the generated pages (Research intro, About front matter) |
| `scripts/generate_site.py` | Generates `about.qmd` and `research.qmd` from the CV (run in CI) |
| `scripts/make_private_cv.sh` | Renders the private CV PDF (locally, or as a private Actions artifact) |
| `_quarto.yml` | Site configuration: navbar, theme, link-preview metadata |
| `styles.css` | Custom styling (terminal-inspired sections, publication cards, chips) |
| `header.html` | Fonts, the Google Search Console tag (paste yours, Part 6), small fixes |
| `.github/workflows/publish.yml` | On every push: generate, build the public PDF, publish to `gh-pages` |
| `.github/workflows/personal-cv.yml` | On CV change: render the private PDF as a private artifact |
| `downloads/` | The generated public CV PDF, served from the navbar |
| `assets/images/` | Site images: the optional favicon (Part 3) and your photo (binaries via the GitHub web UI) |
| `.quartoignore` | Keeps `cv/` out of the site build |
| `.gitignore` | Keeps generated files and the private PDF out of git |

`about.qmd` and `research.qmd` are generated at build time and are **not** committed to the repository; do not create or edit them by hand.

## Troubleshooting

- **The site did not update after a push.** Open the **Actions** tab: the latest *Quarto Publish* run must show a green check. If it shows a red X, open the run and read the failed step (the most common cause is an unbalanced marker in `cv/cv-private.md`; the error message names the marker). If Actions shows a banner about enabling workflows, click it. If everything is green, hard-refresh your browser (Ctrl+F5 / Cmd+Shift+R).
- **404 at `https://yourname.github.io/`.** Check **Settings** → **Pages**: the source must be *Deploy from a branch*, branch `gh-pages`, folder `/ (root)`. Also check that a `gh-pages` branch exists (it is created by the first successful workflow run).
- **"ERROR: Unable to publish to GitHub Pages (the remote origin does not have a branch named 'gh-pages')".** The publish action needs the `gh-pages` branch to exist before it can publish. The template's workflow creates it automatically on the first run, so you should never see this — but if you do, either the *Ensure gh-pages branch exists (first run only)* step is missing from your copy of `.github/workflows/publish.yml` (re-copy it from this template), or the branch was deleted after a failed run: just push any commit and the next run recreates it, then check the run is green.
- **The CV tab opens an error page.** The public PDF is built by the workflow; make sure the latest run is green, then hard-refresh.
- **"ERROR: unbalanced … markers".** One of your marker blocks in `cv/cv-private.md` is missing its closing line, or a marker is not alone on its line. Fix the pair and push again.
- **The About or Research page looks empty or wrong.** The CV section headings must be spelled exactly as in [cv/README.md](cv/README.md) (e.g. `## EDUCATION`, `### PUBLISHED PAPERS` inside a `WEB` block). Renaming a heading detaches it from the generator.
- **You want to preview before pushing.** Optional: install [Quarto](https://quarto.org/), then run `python3 scripts/generate_site.py` and `quarto preview` in the repository folder. Not required: pushing and watching the Actions run works fine.

## License

The code and documentation of this template are released under the [MIT license](LICENSE). The template's inspiration sources are credited [above](#credits--inspiration); their own files are not redistributed here.

If this template helped you build your academic website, a credit or a link back to this repository is appreciated (see `CITATION.cff`), and so is telling your colleagues: send them the repository link, they only need their CV and 90 minutes.
