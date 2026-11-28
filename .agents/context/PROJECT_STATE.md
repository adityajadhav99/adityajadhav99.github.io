# Project State Dashboard

**Repository**: `adityajadhav99/adityajadhav99.github.io` (`d:\website`)  
**Last Updated**: 2026-11-28  
**Active Working Branch**: `fix/auto-deploy-citations`  
**Live Production Branch**: `master` (PR #9 deployed via GitHub Actions Pages at `https://adityajadhav99.github.io/`)

---

## Branch Inventory

| Branch | Status | Notes |
| :--- | :--- | :--- |
| `fix/auto-deploy-citations` | **Active (HEAD)** | Fixes `update-citations.yml` -> `deploy-pages.yml` (`workflow_call`), stops timestamp-only bot commits in `fetch_citations.py`, restricts CI push trigger to `master`, and syncs live `61` citations (`50` + `11`). |
| `master` | **Live (PR #9 Merged)** | Serving Phases 1–3 via GitHub Actions Pages (`30c0756` + citation sync commits). |
| `feature/ui-ux-seo-optimization` | **Merged (PR #9)** | Merged into `master`; safe to delete once no longer needed. |
| `origin/feature/personal-life` | **Deferred (DO NOT MERGE)** | Contains incomplete `journey.html` + gallery (~24.5 MB). Explicitly deferred by user; also contains wrong timeline dates (2017/2022 instead of 2018/2023) and unverified essays. |
| `task/navbar-update`, `task/update-projects-page`, old `origin/task/*`, `refs/stash` | **Obsolete** | Legacy 2025 task branches and stashes slated for cleanup in Phase 4. |

---

## Page & Component Status Matrix

| File | Nav Key | Status | Notes |
| :--- | :--- | :--- | :--- |
| `index.html` | `home` | Current | Bio, 3-pillar Highlights strip, MATSYA video, Hobbies, dynamic `#contact-card`. |
| `profile.html` | `profile` | Current | Brief ZF highlight + MAV Lab experience, Education & TA, Core Competencies, Résumé PDF embed, 2-col Coursework grid. |
| `competitions.html` | `competitions` | Current | VRX 5th globally (+ technical highlights) & OCEANS 2022 1st prize; compressed JPEG photos (`vrx_team.jpg`, `oceans22_certificate.jpg`). |
| `research.html` | `research` | Current | Research overview + 3 research cards (Novel APF Collision Avoidance, lazy HTML5 `<video>` Waypoint Tracking, SysID). |
| `research/ddp.html` | `research` | Current | Novel Modified Sink-Vortex APF collision avoidance revamp with 5 paper figures (`arXiv:2310.05567` / *Ocean Engineering* 2023 callout). |
| `research/sysid.html` | `research` | Current | Completed past/present summary + ASME OMAE 2023 published callout. |
| `publications.html` | `publications` | Current | Live Scholar metrics (`data/citations.json` + OpenAlex), Copy BibTeX buttons, research cross-links & arXiv link. |
| `projects.html` | `projects` | Deferred by User | Yellow "not actively maintained" banner intentionally preserved; CyberShip card upgraded to HTML5 `<video>`. |
| `projects/kcs_project.html` | `projects` | Synced + Video | Bootstrap 5.3 + shared header/footer + lazy HTML5 `<video>` CAD clip; copy kept for future Projects update. |
| `projects/kcs_waypoint_tracking.html` | `research` | Synced + Video | Fixed `simlation` -> `simulation`, lazy HTML5 `<video>` lake clip; nav highlights `Research`, breadcrumb links to `research.html`. |
| `projects/gazebo_3rs.html` | `projects` | Synced Only | Bootstrap 5.3 + shared header/footer. |
| `projects/cybership_guidance.html` | `projects` | Deferred Stub + Video | Stub text preserved; simulation GIF converted to lightweight `<video>` (WebM + MP4). |
| `projects/puma_kinematics.html` | `projects` | Deferred Stub | Stub text intentionally preserved until Projects overhaul. |
| `404.html` | `none` | Current | Custom styled 404 page using shared header/footer. |
| `contact-details/contact-card.html` | N/A | Current | Updated headshot `images/aditya-profile.jpg`; phone number removed; Email, LinkedIn, GitHub, Google Scholar only; BS5 utilities fixed. |

---

## Architectural Decision Records (ADRs)

1. **Bootstrap 5.3.3 CSS-Only (No jQuery / Font Awesome / Bootstrap JS)**: Eliminated 4 unused external library requests and fixed broken BS5 utility classes (`me-*`, `gap-2`, `text-start`, `rounded-4`) present across 11 files under Bootstrap 4.5.
2. **Static Partial Sync via Python (`_partials/` + `scripts/sync_partials.py`)**: Keeps 100% zero-JS-flash static HTML for GitHub Pages and SEO while ensuring `<header>` and `<footer>` stay identical across all 14 HTML files.
3. **Dual-Affiliation Header Lockup**: Replaced the 1200×1200 IIT Madras PNG logo in the global header with compact glassmorphic **ZF Group** and **IIT Madras** badges, preserving IIT Madras prominence inside bio/education content.
4. **GitHub Actions Pages Workflow (`.github/workflows/deploy-pages.yml`)**: Publishes only public website assets into `_site/` so `AGENTS.md`, `.agents/`, `_partials/`, and `scripts/` remain version-controlled in git without being served as live site URLs.
5. **Public Privacy Guardrail**: Personal phone number removed from public HTML (`contact-card.html`); ZF Group descriptions restricted to brief high-level summaries.

---

## Completed Milestones & Open Backlog

### Phase 3 (Completed 2026-11-27)
- Replaced 29 MB of animated GIFs (`wp_tracking.gif`, `kcs_CAD_model.gif`, `as5570_final.gif`) with lazy-loaded HTML5 `<video>` clips (`wp_tracking.mp4` 1.16 MB, `kcs_CAD_model.mp4` 631 KB, `as5570_final.webm`/`.mp4` 25/32 KB) + JPEG posters + `js/media.js` (`prefers-reduced-motion` + `IntersectionObserver` fallback).
- Compressed `oceans22_certificate.png` (1.65 MB -> 213 KB `.jpg`) and `vrx_team.png` (1.46 MB -> 238 KB `.jpg`).
- Deleted 18 replaced and dead legacy files (~44 MB reclaimed) and added `.gitignore`.

### Phase 4 (PR #9 Merged — Auto-Deploy Fix Pending PR)
- **Merged**: PR #9 (`feature/ui-ux-seo-optimization` -> `master`) deployed the modernized site via GitHub Actions Pages.
- **Open Fix PR**: `fix/auto-deploy-citations` -> `master` adds `workflow_call` from `update-citations.yml` to `deploy-pages.yml`, prevents timestamp-only `citations.json` commits when counts are unchanged, and refreshes static/cached counts to `61` (`50` + `11`).
- **Optional Post-Merge Cleanup**: Prune merged/obsolete branches (`feature/ui-ux-seo-optimization`, `fix/auto-deploy-citations`, `task/navbar-update`, `task/update-projects-page`) and old stashes after verifying live `61` citations.

### Future / User Action Items
- **User TODO**: Update `pdf/CV_Aditya_Jadhav.pdf` title from *Senior Engineer* to *Specialist* (and optionally remove the student-era MAV Lab page footer).
- **Projects Overhaul** (later): Expand `projects/cybership_guidance.html` and `projects/puma_kinematics.html`, and remove the yellow maintenance alert on `projects.html`.
- **Journey Page** (optional, later): If `journey.html` is revisited, fix timeline dates from `PROFILE_FACTS.md`, compress gallery photos, replace Bootstrap/jQuery modals with `<dialog closedby="any">`, and author essays in Aditya's own voice.
