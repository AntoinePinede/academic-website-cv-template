# The CV file (source of truth)

`cv-private.md` in this folder is the **only** content file you should edit for the CV, the About page and the Research page. It is your full academic CV in markdown, including personal data. Everything the website shows from it is generated automatically. Nothing you write here is ever lost or duplicated: the pipeline only decides, line by line, which output each piece belongs to.

## What is generated from this file

| Generated output | Content taken from the CV | Produced by |
| --- | --- | --- |
| Public CV PDF (`downloads/CV_Public.pdf`) | the whole CV, minus `PRIVATE` blocks, `WEB` blocks and `web-meta` comments | the publish workflow, on every push |
| About page (`about.qmd`) | Education, Professional Experience, Academic service, Community engagement, Skills & Languages (institution names auto-linked) | `scripts/generate_site.py`, run in CI |
| Research page (`research.qmd`) | the publication and working-paper lists, plus the per-paper `web-meta` comments | `scripts/generate_site.py`, run in CI |
| Private PDF (`cv/CV_Private.pdf`, never published) | the whole CV, minus `PUBLIC` blocks | `scripts/make_private_cv.sh`, locally or as a private Actions artifact |

The Home page (`index.qmd`: bio and news feed) is the only page still edited by hand, because the news feed is curated.

## The markers

Each marker is an HTML comment on its own line, wrapping a block of lines. Never nest blocks; always close what you open. The pipeline fails loudly on unbalanced markers, so a malformed edit breaks the build visibly instead of leaking data silently.

1. `<!--PRIVATE-->` … `<!--/PRIVATE-->` — personal data: street address, phone, birth date, nationality, non-academic jobs, referee contact details. Stripped from every public output; kept in the private PDF only.
2. `<!--PUBLIC-->` … `<!--/PUBLIC-->` — public content that must not appear in the private PDF (e.g. "References available upon request"). Kept on the website and in the public PDF.
3. `<!--WEB-->` … `<!--/WEB-->` — website-only lines (e.g. the publication-list subheadings). Stripped from both PDFs; the Research page generator reads through them.
4. `<!--PDF-->` … `<!--/PDF-->` — CV-PDF-only lines. Kept in both downloadable CV PDFs (public and private), stripped from all website pages.
5. `web-meta` comment — website-only metadata attached to a publication bullet (indented, right under it). All fields are optional; a bullet without one simply appears without tags/chip/abstract on the website:

   ```
   - Author, A. (2026). Title. *Journal*. [https://doi.org/...](https://doi.org/...)
     <!-- web-meta
     tags: keyword one, keyword two
     pres: Presented at ... (chip shown next to the reference)
     abstract: Full abstract text, shown in the "Abstract" toggle.
     -->
   ```

6. **Bold your own name** in publication bullets: `**Doe, A.**` It renders bold on the Research page and in both CV PDFs. If you forget, the site generator bolds it anyway, provided your name variants are listed in `NAME_VARIANTS` at the top of `scripts/generate_site.py`.

7. **Contact block and name size** — the header of the CV mixes markdown and inline raw-LaTeX spans (the PDFs render the name a few points larger than section titles; the website is unaffected). The exact conventions are documented in the comment header of `cv-private.md` itself: edit the LaTeX and its markdown twin together so the shared details never diverge.

## The section headings matter

The generator maps CV sections to website sections by their exact headings. Keep these headings spelled and capitalized exactly as they are (you can delete a section, but do not rename it):

| CV heading (exact) | Feeds |
| --- | --- |
| `## EDUCATION` | About → Education |
| `## PROFESSIONAL EXPERIENCE` | About → Experience |
| `## ACADEMIC SERVICE & ADMINISTRATION` | About → Academic service |
| `## COMMUNITY ENGAGEMENT & NON-TRADITIONAL OUTPUTS` | About → Media & community engagement |
| `## SKILLS & LANGUAGES` | About → Skills & Languages |
| `### PUBLISHED PAPERS` (inside a `<!--WEB-->` block under `## PUBLICATIONS`) | Research → Publications, grouped by year |
| `### MAIN WORKING PAPERS` (same) | Research → Work in progress |

Other sections (`## INFO`, `## REFERENCES`, `## CONFERENCES, INVITED PRESENTATIONS & RESEARCH WORKSHOPS`, …) appear only in the PDFs, not on the website pages.

## Editing routine

1. Edit `cv-private.md` (GitHub web UI: open the file, click the pencil, edit, *Commit changes*).
2. That is it: pushing to `main` regenerates the About page, the Research page and the public PDF, and redeploys the site within a few minutes.
3. Optional, for a new publication or a job change: add a one-line entry to the news feed in `index.qmd`. This is the only manual step, because the news feed is curated.

## Previewing the PDFs

- **Public PDF**: no preview needed, it is on the website after the next push (navbar → CV).
- **Private PDF**: open the **Actions** tab → the *Personal CV (private artifact)* workflow → the latest run → scroll to *Artifacts* → download the zip. The artifact stays within your repository and expires after 7 days. Or render locally (requires [Quarto](https://quarto.org/) with TinyTeX, `quarto install tinytex`):

  > **Reminder:** on a *public* repository, anyone signed into GitHub can download run artifacts, so this PDF is only truly private if your repository is private (see the main README, Part 0 and Part 7).

  ```bash
  bash scripts/make_private_cv.sh
  ```

  Keep the result local: never commit or publish it.
