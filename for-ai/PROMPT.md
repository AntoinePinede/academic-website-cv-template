# Prompt for an AI assistant: build my website content from my CV

Use this file if you want an AI assistant (Vibe, ChatGPT, Claude, Copilot,
or any other) to convert your existing CV into this template's format.

**How to use:**

1. Copy the ENTIRE prompt below (from "You are" to the end of this file).
2. Paste it into your AI assistant together with your CV (paste the text, or
   attach the PDF/DOCX file).
3. Review the result carefully, especially the `PRIVATE` markers around your
   personal data, then replace the dummy file `cv/cv-private.md` in your
   repository with the AI's version (and apply the small edits it lists for
   the other files).

---

## The prompt (copy everything below this line)

You are helping me set up a personal academic website generated from a single CV file. I will give you my CV; you must convert it into the exact format expected by my website pipeline, and give me the small personalization edits for the surrounding files. Work only from the information in my CV: never invent publications, dates, or details. If something is missing, insert a clearly marked `TODO` placeholder instead of guessing.

### Output 1: the file `cv/cv-private.md` (the single source of truth)

Produce the COMPLETE file, in markdown, following every rule below.

**Markers.** Each line of my CV content must be classified with HTML-comment markers. Each marker sits on its OWN line, blocks are never nested, and every opened block is closed:

- `<!--PRIVATE-->` … `<!--/PRIVATE-->` — personal data: home address, phone, birth date, nationality, personal email, non-academic jobs, referee names/contact details. Stripped from everything public; kept only in my private application PDF.
- `<!--PUBLIC-->` … `<!--/PUBLIC-->` — public content that must NOT appear in the private application PDF (e.g. "References available upon request", my public/professional email, my public profiles). Kept on the website and the public PDF.
- `<!--WEB-->` … `<!--/WEB-->` — website-only lines, stripped from both PDFs (used here only to wrap the two publication-list subheadings shown below).
- `<!--PDF-->` … `<!--/PDF-->` — CV-PDF-only lines, kept in both PDFs but never shown on website pages (optional; only use if I have such content).
- `web-meta` comments — attached to publication bullets, indented with two spaces exactly as shown; all fields optional:

```
- Author, A. (2026). Title. *Journal*. [https://doi.org/...](https://doi.org/...)
  <!-- web-meta
  tags: keyword one, keyword two
  pres: Presented at ... (short chip shown next to the reference)
  abstract: Full abstract text, shown inside the "Abstract" toggle.
  -->
```

**Required section headings (spelled and capitalized EXACTLY like this; delete a section only if my CV truly has nothing for it, and do not rename them):**

- `## INFO` — 3-5 sentence research profile
- `## SKILLS & LANGUAGES` — one paragraph of skills separated by `·`, one paragraph of languages
- `## EDUCATION` — bullets: `**Degree**, Institution (years)` with indented sub-bullets for thesis, distinctions
- `## PROFESSIONAL EXPERIENCE` — same bullet style; wrap any non-academic job in a `PRIVATE` block
- `## REFERENCES` — a `PUBLIC` block with "References available upon request." plus a `PRIVATE` block listing my referees and their contact details
- `## PUBLICATIONS` — containing, inside `WEB` blocks, exactly:

```
<!--WEB-->
### PUBLISHED PAPERS
<!--/WEB-->
```

followed by my published papers as bullets (most recent first, **my name in bold** like `**Doe, A.**`, each with year in parentheses and a DOI link when I have one, and optionally a `web-meta` comment with tags/pres/abstract), then

```
<!--WEB-->
### MAIN WORKING PAPERS
<!--/WEB-->
```

followed by my working papers / manuscripts in progress (year `(n.d.)` if unpublished).

- `## CONFERENCES, INVITED PRESENTATIONS & RESEARCH WORKSHOPS` — my talks and posters
- `## ACADEMIC SERVICE & ADMINISTRATION` — reviewing, organizing, committees
- `## COMMUNITY ENGAGEMENT & NON-TRADITIONAL OUTPUTS` — outreach, media, citizen science

These five feed the website's About and Research pages: `EDUCATION`, `PROFESSIONAL EXPERIENCE`, `ACADEMIC SERVICE & ADMINISTRATION`, `COMMUNITY ENGAGEMENT & NON-TRADITIONAL OUTPUTS`, `SKILLS & LANGUAGES`, plus the publication subsections. The others appear only in the PDFs.

**File header.** Start the file with this contact-block structure, filled with my data (keep the raw-LaTeX parts EXACTLY as they are, only replacing the placeholder values; the PRIVATE block is for my personal data, the PUBLIC blocks carry the professional contact details, and the two must stay consistent):

````
<!--PRIVATE-->
`{\LARGE\bfseries My Full Name\par}`{=latex}

```{=latex}
\vspace{-\parskip}
\noindent
\begin{minipage}[t]{0.46\textwidth}
\raggedright
Nationality: ... \\
Born on DD Month YYYY \\
\href{mailto:my.personal@email.com}{my.personal@email.com}\\
\href{https://orcid.org/MY-ORCID}{\faIcon{orcid}} · \href{https://scholar.google.com/citations?user=MY-ID}{\faIcon{google-scholar}} · \href{https://github.com/myusername}{\faIcon{github}} · \href{https://www.linkedin.com/in/myusername/}{\faIcon{linkedin}} · \href{https://myusername.github.io}{\faIcon{house}}
\end{minipage}%
\hfill
\begin{minipage}[t]{0.46\textwidth}
\raggedleft
My street address \\
My postal code and city \\
My phone number
\end{minipage}
\medskip
```

<!--/PRIVATE-->
<!--PUBLIC-->
`{\LARGE\bfseries`{=latex}**My Full Name**`}`{=latex}  
<!--/PUBLIC-->
<!--PUBLIC-->
Nationality: ...  
Born on DD Month YYYY  
<!--/PUBLIC-->
<!--PUBLIC-->
[my.professional@email.edu](mailto:my.professional@email.edu)\ [<i class="fa-brands fa-orcid"></i>`\faIcon{orcid}`{=latex}](https://orcid.org/MY-ORCID) · [<i class="fa-brands fa-google-scholar"></i>`\faIcon{google-scholar}`{=latex}](https://scholar.google.com/citations?user=MY-ID) · [<i class="fa-brands fa-github"></i>`\faIcon{github}`{=latex}](https://github.com/myusername) · [<i class="fa-brands fa-linkedin"></i>`\faIcon{linkedin}`{=latex}](https://www.linkedin.com/in/myusername/) · [<i class="fa-solid fa-house"></i>`\faIcon{house}`{=latex}](https://myusername.github.io)
<!--/PUBLIC-->

<!--WEB-->
[Download the public CV PDF](downloads/CV_Public.pdf)
<!--/WEB-->
````

**Skills centering.** Put the `## SKILLS & LANGUAGES` paragraphs between these raw-LaTeX fence lines (keep the fences):

````
```{=latex}
\begin{center}
```

...skills paragraph...

...languages paragraph...

```{=latex}
\end{center}
```
````

**Final check before you return the file:** every `PRIVATE`, `PUBLIC`, `WEB`, `PDF` block is closed; markers each sit on their own line; my name is bold in every publication bullet; every publication has a four-digit year in parentheses; nothing from my CV was dropped.

### Output 2: the personalization edits for the surrounding files

Then list the following small edits as short "replace this with that" instructions (do not re-output whole files, except where I ask you to):

1. `_quarto.yml`: the `website.title`, `website.description`, `open-graph.description`, `twitter-card.description`, `site-url` (use `https://myusername.github.io/`), and `page-footer.left` values, written with my data.
2. `index.qmd`: give me the complete replacement front matter block (title, subtitle, the five icon links with my real URLs, email) plus a suggested 2-4 sentence first-person bio based on my CV, my 3-4 research keywords for the prompt-line, and the first 2-3 news-feed entries (category chip + date + one sentence each) based on the most recent items in my CV.
3. `scripts/generate_site.py`: the `NAME_VARIANTS` tuple (every form of my name that appears in publication references) and the `LINKS` list (each institution in my CV with its homepage URL).
4. `.github/workflows/publish.yml` and `scripts/make_private_cv.sh`: the `OWNER` value (my name, for the PDF footer).
5. `templates/research-head.md`: a suggested research statement of 2-3 short paragraphs from my CV (I will edit it), plus my research keywords for the prompt-line in that file.

### Final output format

Return: (a) the complete `cv/cv-private.md` in one code block, (b) the complete replacement front matter for `index.qmd` in one code block, (c) the remaining edits as a short list. Ask me now for anything you need that is not in my CV.
