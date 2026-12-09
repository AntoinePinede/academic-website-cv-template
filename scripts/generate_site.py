#!/usr/bin/env python3
"""Generate the CV-derived website pages from the personal CV source of truth.

Reads   cv/cv-private.md   - the only CV file you should edit
Writes  about.qmd          - About page, built from the CV career sections
        research.qmd       - Research page, built from the CV publication lists

No CV page is generated or rendered: the navbar "CV" item links straight
to the public CV PDF (downloads/CV_Public.pdf), which opens in a new tab,
so on the website the CV exists only as that PDF.

Website-only metadata (keyword tags, presented-at chips, abstracts) travels
inside invisible HTML comments in the CV, attached to each publication bullet:

    - Author, A. (2026). Title. *Journal*. [https://doi.org/...](https://doi.org/...)
      <!-- web-meta
      tags: keyword one, keyword two
      pres: Presented at ...
      abstract: Full abstract text (kept verbatim, HTML allowed).
      -->

These comments never render in either PDF, and all three fields are optional:
a bullet without a web-meta comment simply appears without tags / chip /
abstract on the website.

Static page furniture (front matter, section headings, intro paragraphs) lives
in templates/ and can be edited freely.

Run from the repository root:  python3 scripts/generate_site.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "cv" / "cv-private.md"
TEMPLATES = ROOT / "templates"

# --- EDIT ME: your personal configuration --------------------------------
# Every form of your name that can appear in a publication reference. Used to
# bold your name on the Research page even if a reference forgets the ** markers.
NAME_VARIANTS = ("Doe, A.", "Doe, A. J.")
# Institutions that are plain text in the CV but hyperlinked on the website.
# Add one ("Institution name as written in the CV", "https://...") pair per
# institution, or leave the list empty for no auto-linking.
LINKS = [
    ("University of Example", "https://www.example.edu/"),
]
# --------------------------------------------------------------------------

SECTIONS = [  # (CV heading, About-page heading)
    ("## EDUCATION", "## Education"),
    ("## PROFESSIONAL EXPERIENCE", "## Experience"),
    ("## ACADEMIC SERVICE & ADMINISTRATION", "## Academic service"),
    ("## COMMUNITY ENGAGEMENT & NON-TRADITIONAL OUTPUTS", "## Media & community engagement"),
    ("## SKILLS & LANGUAGES", "## Skills & Languages"),
]


def die(msg: str):
    sys.exit(f"ERROR: {msg}")


def check_markers(text: str):
    for tag in ("PRIVATE", "PUBLIC", "WEB", "PDF"):
        o = len(re.findall(rf"^<!--{tag}-->$", text, re.M))
        c = len(re.findall(rf"^<!--/{tag}-->$", text, re.M))
        if o != c:
            die(f"unbalanced {tag} markers in {SRC} ({o} open / {c} close)")


def strip_blocks(text: str, tag: str) -> str:
    """Remove whole marker blocks (inclusive) for PRIVATE or PUBLIC."""
    return re.sub(
        rf"^<!--{tag}-->\n.*?\n<!--/{tag}-->\n?",
        "",
        text,
        flags=re.M | re.S,
    )


def strip_webmeta(text: str) -> str:
    return re.sub(r"^  <!-- web-meta\n.*?\n  -->\n?", "", text, flags=re.M | re.S)


def section(text: str, heading: str) -> str:
    """Return the body (without the heading) of a '## heading' section."""
    pat = re.escape(heading)
    m = re.search(rf"^{pat}$\n(.*?)(?=^## |^### |\Z)", text, flags=re.M | re.S)
    if not m:
        die(f"section not found in CV: {heading}")
    body = m.group(1)
    return body.strip("\n") + "\n"


def subsection(text: str, heading: str) -> str:
    """Return the body (without the heading) of a '### heading' subsection."""
    pat = re.escape(heading)
    m = re.search(rf"^{pat}$\n(.*?)(?=^## |^### |\Z)", text, flags=re.M | re.S)
    if not m:
        die(f"subsection not found in CV: {heading}")
    return m.group(1)


def linkify(text: str) -> str:
    """Turn plain institution names into markdown links (About page only)."""
    out = []
    for line in text.split("\n"):
        if "](" not in line:  # leave lines that already carry links alone
            for name, url in LINKS:
                line = line.replace(name, f"[{name}]({url})")
        out.append(line)
    return "\n".join(out)


def parse_webmeta(block: str) -> dict:
    meta = {"tags": [], "pres": None, "abstract": None}
    for line in block.split("\n"):
        if line.startswith("tags: "):
            meta["tags"] = [t.strip() for t in line[len("tags: "):].split(",")]
        elif line.startswith("pres: "):
            meta["pres"] = line[len("pres: "):].strip()
        elif line.startswith("abstract: "):
            meta["abstract"] = line[len("abstract: "):].strip()
    return meta


def parse_entries(body: str):
    """Yield (ref_text, webmeta dict) for each bullet of a publication list."""
    lines = body.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.startswith("- "):
            i += 1
            continue
        ref = line[2:]
        meta = {"tags": [], "pres": None, "abstract": None}
        if i + 1 < len(lines) and lines[i + 1] == "  <!-- web-meta":
            j = i + 2
            block = []
            while j < len(lines) and lines[j] != "  -->":
                block.append(lines[j].strip())
                j += 1
            if j >= len(lines):
                die(f"unclosed web-meta comment after: {ref[:60]}")
            meta = parse_webmeta("\n".join(block))
            i = j
        yield ref, meta
        i += 1


def ref_to_html(ref: str) -> str:
    s = ref.replace("&", "&amp;")
    # Bold author names arrive as markdown from the CV source
    # (e.g. **Doe, A.**); convert them BEFORE single-asterisk
    # italics so the two do not mangle each other.
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    # Bold the author's name when the CV source does not already
    # (safety net if a future entry forgets the ** markers).
    for name in NAME_VARIANTS:
        tagged = f"<strong>{name}</strong>"
        if tagged not in s:
            s = s.replace(name, tagged)
    return s


def entry_html(ref: str, meta: dict, status: str) -> str:
    parts = [
        '<div class="pub-item">',
        f'<div class="pub-status">{status}</div>',
        '<div class="pub-body">',
        ref_to_html(ref),
    ]
    if meta["pres"]:
        parts.append(f'<span class="pub-pres">{meta["pres"]}</span>')
    if meta["tags"]:
        spans = " ".join(f'<span class="pub-tag">{t}</span>' for t in meta["tags"])
        parts.append(f'<div class="pub-tags">{spans}</div>')
    if meta["abstract"]:
        parts.append('<details class="pub-abstract"><summary>Abstract</summary>')
        parts.append(f'<div class="abstract-box">{meta["abstract"]}</div>')
        parts.append("</details>")
    parts.append("</div>")
    parts.append("</div>")
    return "\n".join(parts)


def build_research(text: str) -> str:
    head = (TEMPLATES / "research-head.md").read_text(encoding="utf-8")
    pubs = list(parse_entries(subsection(text, "### PUBLISHED PAPERS")))
    wips = list(parse_entries(subsection(text, "### MAIN WORKING PAPERS")))
    if not pubs:
        die("no published papers found in the CV")

    out = [head.rstrip("\n"), ""]

    # 1. Work in progress first; its heading is the last line of the
    #    template head.
    out += ['<div class="pub-list">', ""]
    for ref, meta in wips:
        out += [entry_html(ref, meta, "wip"), ""]
    out += ["</div>", ""]

    # 2. Published papers, grouped by year, under their own heading.
    out += [
        '<div class="section-cmd"><span class="ps"></span> Publications</div>',
        "",
    ]
    current_year = None
    for ref, meta in pubs:
        m = re.search(r"\((\d{4})\)", ref)
        if not m:
            die(f"no year in reference: {ref[:60]}")
        year = m.group(1)
        if year != current_year:
            if current_year is not None:
                out += ["</div>", ""]
            out += [f'<div class="year-cmd">{year}</div>', "", '<div class="pub-list">', ""]
            current_year = year
        out += [entry_html(ref, meta, "journal article"), ""]
    out += ["</div>", ""]
    return "\n".join(out)


def build_about(text: str) -> str:
    head = (TEMPLATES / "about-head.md").read_text(encoding="utf-8")
    out = [head.rstrip("\n")]
    for cv_heading, page_heading in SECTIONS:
        body = section(text, cv_heading)
        out += ["", page_heading, "", linkify(body).rstrip("\n")]
    return "\n".join(out) + "\n"


def main():
    if not SRC.is_file():
        die(f"CV source not found: {SRC}")
    text = SRC.read_text(encoding="utf-8")
    check_markers(text)

    # 1. About page: from the private-stripped CV, career sections only.
    about_src = strip_webmeta(strip_blocks(strip_blocks(text, "PRIVATE"), "PDF"))
    (ROOT / "about.qmd").write_text(build_about(about_src), encoding="utf-8")

    # 2. Research page: from the publication lists (web-meta included).
    (ROOT / "research.qmd").write_text(build_research(text), encoding="utf-8")

    print("generated: about.qmd, research.qmd")


if __name__ == "__main__":
    main()
