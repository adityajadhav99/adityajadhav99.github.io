---
name: content-authoring
description: >-
  Use this skill when adding or updating engineering projects, research articles,
  publications, or profile entries so metadata, JSON-LD, sitemap, citations, and context
  logs remain synchronized across the repository.
---

# Content Authoring Workflow

Follow this checklist whenever adding or modifying portfolio content.

## Guardrails First

1. Read `.agents/context/PROFILE_FACTS.md` before writing any dates, job titles, degrees, or publication metadata.
2. Keep ZF Group industry highlights brief and high-level (never disclose proprietary controller designs, CAN/bus tools, frequencies, or internal workflows).
3. Never include personal phone numbers anywhere on HTML pages or repository documentation.

## Adding or Updating a Page

1. **Create / Edit the HTML File**:
   - Use Bootstrap 5.3.3 CSS-only + `css/styles.css`.
   - Include `<!-- PARTIAL:HEADER:START/END -->` and `<!-- PARTIAL:FOOTER:START/END -->` markers so `scripts/sync_partials.py` manages shared navigation and footer.
   - Maintain exactly **one** `<h1>` per page and valid `<header>`, `<main>`, `<footer>` landmarks.
2. **If Adding a New Route**:
   - Register the page in `PAGES` inside `scripts/sync_partials.py` (`base`, `active`, `is_home`).
   - Add `<url>` entry to `sitemap.xml` with current `<lastmod>` date.
   - Update Open Graph (`og:*`), Twitter Card, `<link rel="canonical">`, and JSON-LD structured data.
3. **If Adding a Publication**:
   - Add the `<section id="paper-...">` block and BibTeX entry in `publications.html` + `js/citations.js`.
   - Register the DOI and Google Scholar citation IDs in `scripts/fetch_citations.py` (`KNOWN_PAPERS`) and `data/citations.json`.
   - Cross-link the corresponding page under `research/` if applicable.
4. **Sync & Verify**:
   - Run `python scripts/sync_partials.py`
   - Run `python .agents/skills/site-audit/scripts/audit_site.py`
   - Update `.agents/context/CHANGELOG.md` and `.agents/context/PROJECT_STATE.md`.
