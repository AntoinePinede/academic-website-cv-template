<!--
CV source of truth — edit ONLY this file.
Everything on the website that comes from the CV is generated from here:
  about.qmd and research.qmd are produced by scripts/generate_site.py
  (run in CI on every push; see the main README.md),
  the public CV PDF (downloads/CV_Public.pdf) is built by the publish
  workflow, and the private PDF (cv/CV_Private.pdf, never published)
  is produced by scripts/make_private_cv.sh.

The dummy content below ("Alex J. Doe", University of Example) demonstrates
every marker. Replace it with your own content, or use for-ai/PROMPT.md in
an AI assistant to convert your existing CV into this format.

Markers (all written as HTML comments; each marker on its own line):
  PRIVATE block — personal data. Stripped from all public outputs,
    kept in the private PDF.
  PUBLIC block  — public content that must not appear in the private
    PDF (e.g. "References available upon request"). Kept on the website
    and in the public PDF.
  WEB block     — website-only lines (e.g. the publication-list
    subheadings). Stripped from both PDFs; the Research page generator
    reads through them.
  PDF block     — CV-PDF-only lines. Kept in BOTH downloadable CV PDFs
    (public and private), stripped from all website pages.
  "web-meta" comment (indented under a publication bullet) — website-only
    metadata: tags / presented-at chip / abstract. Invisible in both PDFs;
    edit or add them freely.

Rules: never nest blocks; always close what you open; keep the section
headings spelled exactly as they are (see cv/README.md for the mapping).

Other conventions in this file:
  - The contact block is split by output. The name sits in the PRIVATE
    block (directly above the two columns, no gap) and again in a
    PUBLIC block. The PRIVATE block holds a raw-LaTeX two-column
    header for the private PDF only: the left column mirrors the
    public contact block but with the personal email address
    (nationality, birth date, email and icon links), the right column
    holds the address and phone, right-aligned. The PUBLIC block
    carries the contact details as plain markdown for the website
    and the public PDF. Edit the LaTeX and the PUBLIC twin together
    so the shared details never diverge.
  - In both PDFs the name renders a few points larger than the section
    titles, via inline raw-LaTeX \LARGE spans; the spans are invisible
    in HTML, so the website name is unaffected.
  - The ORCID, Google Scholar, GitHub, LinkedIn and website links are
    icons. Each icon is a pair: an HTML <i> span for the website plus a
    raw-LaTeX \faIcon span for the PDFs. Edit or move both halves
    together.
  - The Skills & Languages paragraphs sit between raw-LaTeX center
    fences (lines of three backticks) so both PDFs center them. Keep
    the fence lines in place when editing that section.
-->

<!--PRIVATE-->
`{\LARGE\bfseries Alex J. Doe\par}`{=latex}

```{=latex}
\vspace{-\parskip}
\noindent
\begin{minipage}[t]{0.46\textwidth}
\raggedright
Nationality: Example \\
Born on 1 January 1990 \\
\href{mailto:alex.doe.personal@example.com}{alex.doe.personal@example.com}\\
\href{https://orcid.org/0000-0000-0000-0000}{\faIcon{orcid}} · \href{https://scholar.google.com/citations?user=EXAMPLE}{\faIcon{google-scholar}} · \href{https://github.com/yourname}{\faIcon{github}} · \href{https://www.linkedin.com/in/yourname/}{\faIcon{linkedin}} · \href{https://yourname.github.io}{\faIcon{house}}
\end{minipage}%
\hfill
\begin{minipage}[t]{0.46\textwidth}
\raggedleft
1 Example Street \\
1234 Example City \\
+00 000 000 00 00
\end{minipage}
\medskip
```

<!--/PRIVATE-->
<!--PUBLIC-->
`{\LARGE\bfseries`{=latex}**Alex J. Doe**`}`{=latex}  
<!--/PUBLIC-->
<!--PUBLIC-->
Nationality: Example  
Born on 1 January 1990  
<!--/PUBLIC-->
<!--PUBLIC-->
[alex.doe@example.edu](mailto:alex.doe@example.edu)\
[<i class="fa-brands fa-orcid"></i>`\faIcon{orcid}`{=latex}](https://orcid.org/0000-0000-0000-0000) · [<i class="fa-brands fa-google-scholar"></i>`\faIcon{google-scholar}`{=latex}](https://scholar.google.com/citations?user=EXAMPLE) · [<i class="fa-brands fa-github"></i>`\faIcon{github}`{=latex}](https://github.com/yourname) · [<i class="fa-brands fa-linkedin"></i>`\faIcon{linkedin}`{=latex}](https://www.linkedin.com/in/yourname/) · [<i class="fa-solid fa-house"></i>`\faIcon{house}`{=latex}](https://yourname.github.io)
<!--/PUBLIC-->

<!--WEB-->
[Download the public CV PDF](downloads/CV_Public.pdf)
<!--/WEB-->

## INFO

Postdoctoral researcher in environmental science at the University of Example, studying how freshwater ecosystems respond to land-use change. I combine field surveys with statistical modelling to inform conservation policy. I also teach introductory ecology and mentor undergraduate research projects.

## SKILLS & LANGUAGES

```{=latex}
\begin{center}
```

Field sampling & environmental monitoring · Statistical modelling (R) · Geospatial analysis (QGIS) · Experimental design · Scientific writing · Grant writing · Science communication · Peer review · Undergraduate mentoring

English (native) · French (fluent) · German (conversational)

```{=latex}
\end{center}
```

## EDUCATION

- **PhD in Environmental Science**, University of Example (2018 – 2022)
  - Thesis: "Land-use change and freshwater biodiversity: a catchment-scale analysis", Example Institute of Aquatic Research
  - Award: Best doctoral thesis, Example Faculty of Science
- **MSc in Ecology**, University of Somewhere (2016 – 2018)
  - Thesis: "Riparian buffers and macroinvertebrate communities"
- **BSc in Biology**, University of Elsewhere (2013 – 2016)
  - Minor in Statistics

## PROFESSIONAL EXPERIENCE

- **Postdoctoral Researcher**, University of Example (2023 – ongoing)
  - Project: ExampleCatchment, modelling nutrient loads across 40 monitoring stations
  - Co-supervision of two PhD students; statistical consulting for the department
- **Teaching Assistant**, University of Somewhere (2017 – 2018)
  - Introductory ecology (lectures, field practicals, exam grading)
<!--PRIVATE-->
- **Barista**, Example Coffee House (2013 – 2016)
  - Part-time job funding my studies (kept here as an example of a
    PRIVATE block inside a section: this appears in the private PDF only)
<!--/PRIVATE-->

## REFERENCES

<!--PUBLIC-->
References available upon request.
<!--/PUBLIC-->
<!--PRIVATE-->
- Prof. First Referee (PhD supervisor), University of Example — first.referee@example.edu, +00 111 111 11 11
- Dr. Second Referee, Example Institute of Aquatic Research — second.referee@example.org
<!--/PRIVATE-->

## PUBLICATIONS

<!--WEB-->
### PUBLISHED PAPERS
<!--/WEB-->

- **Doe, A.** (2025). Long-term trends in stream invertebrate diversity under contrasting agricultural practices. *Journal of Applied Freshwater Ecology*. [https://doi.org/10.0000/example.2025](https://doi.org/10.0000/example.2025)
  <!-- web-meta
  tags: biodiversity, land use, time series
  pres: Presented at the 2025 Annual Meeting of the Example Ecological Society
  abstract: Agricultural intensification is widely assumed to erode freshwater biodiversity, but long-term evidence at catchment scale remains scarce. Using fifteen years of monitoring data from 40 stations, we show that invertebrate diversity declined under intensive cultivation yet remained stable where riparian buffers exceeded 10 m. The findings inform agri-environment scheme design.
  -->
- Doe, A., & Coauthor, B. (2023). Riparian buffers moderate the effects of nutrient runoff on macroinvertebrate communities. *Freshwater Biology*. [https://doi.org/10.0000/example.2023](https://doi.org/10.0000/example.2023)
  <!-- web-meta
  tags: riparian buffers, nutrient runoff
  -->
- Doe, A., Coauthor, B., & Thirdauthor, C. (2021). A field protocol for standardised kick-sampling in small streams. *Methods in Ecology and Conservation*. [https://doi.org/10.0000/example.2021](https://doi.org/10.0000/example.2021)

<!--WEB-->
### MAIN WORKING PAPERS
<!--/WEB-->

- **Doe, A.** (n.d.). Nutrient loads and catchment topography: a hierarchical modelling approach. *Manuscript in preparation.*
  <!-- web-meta
  tags: hierarchical models, nutrients
  -->

## CONFERENCES, INVITED PRESENTATIONS & RESEARCH WORKSHOPS

- Annual Meeting of the Example Ecological Society, Example City (2025). *Talk:* Long-term trends in stream invertebrate diversity.
- Example Workshop on Freshwater Modelling, Elsewhere (2024). *Poster.* Nutrient loads and catchment topography.
<!--PDF-->
(A full list of presentations and outreach activities is available in the PDF version of this CV.)
<!--/PDF-->

## ACADEMIC SERVICE & ADMINISTRATION

- Reviewer for *Journal of Applied Freshwater Ecology* and *Freshwater Biology* (2022 – ongoing)
- Organizer, Example Graduate Symposium on Freshwater Science (2024)
- Departmental seminar coordinator, University of Example (2023 – 2024)

## COMMUNITY ENGAGEMENT & NON-TRADITIONAL OUTPUTS

- Citizen-science stream-monitoring program, Example Region (2023 – ongoing): coordination of 30 volunteers
- Public lecture "What our streams can tell us", Example Natural History Museum (2024)
- Interview on regional radio about the ExampleCatchment project (2025)
