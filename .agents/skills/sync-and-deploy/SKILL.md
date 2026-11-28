---
name: sync-and-deploy
description: >-
  Use this skill when syncing shared HTML header/footer partials, refreshing Google Scholar
  citation counts, previewing locally, or preparing and verifying a GitHub Pages
  deployment via GitHub Actions.
---

# Sync, Preview & Deployment Runbook

## 1. Sync Shared Partials

After editing `_partials/header.html`, `_partials/footer.html`, or adding a new HTML page:

```bash
python scripts/sync_partials.py
python scripts/sync_partials.py --check
```

## 2. Refresh Google Scholar Citations (Optional Local Test)

```bash
python scripts/fetch_citations.py
```

Confirm `data/citations.json` updated cleanly with zero warnings.

## 3. Audit & Local Preview

```bash
python .agents/skills/site-audit/scripts/audit_site.py
python -m http.server 8000
```

Verify desktop (`1440px`) and mobile (`375px`) layouts, zero 404 network requests, and zero console errors at `http://localhost:8000/`.

## 4. Production Deployment Architecture

- **Pages Workflow**: `.github/workflows/deploy-pages.yml` builds `_site/` containing **only** public web files (`*.html`, `robots.txt`, `sitemap.xml`, `.nojekyll`, `contact-details/`, `css/`, `data/`, `images/`, `js/`, `pdf/`, `projects/`, `research/`, `videos/`).
- **Excluded from Public Web**: `AGENTS.md`, `.agents/`, `_partials/`, `scripts/`, `.github/`, `.git/`.
- **Repo Setting Required**: Ensure GitHub Repository Settings -> Pages -> Source is set to **GitHub Actions** once `master` receives `.github/workflows/deploy-pages.yml`.
- **Daily Citation Automation**: `.github/workflows/update-citations.yml` runs on `master` daily at `04:00 UTC` (and supports manual `workflow_dispatch`).
