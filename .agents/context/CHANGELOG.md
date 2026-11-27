# Website Changelog

All notable edits, architectural updates, and verification runs are recorded here in reverse chronological order so every new agent session has complete context.

---

## 2026-11-27 (Update 2) — APF Collision Avoidance Research Revamp & Profile Headshot Replacement

- **Branch**: `feature/ui-ux-seo-optimization` (verified with 0 audit errors).
- **Research Page Correction (`research/ddp.html`, `research.html`, `profile.html`, `publications.html`)**:
  - Removed inaccurate "cooperative autonomy / cooperative collision avoidance" framing tied to the *Ocean Engineering* (2023) paper.
  - Revamped `research/ddp.html` around the actual published work (*Collision Avoidance for Autonomous Surface Vessels Using Novel Artificial Potential Fields*, `arXiv:2310.05567`): GNC architecture switching between ILOS and reactive APF guidance, Modified Sink-Vortex harmonic APF vs. traditional Inverse Square APF, COLREGs compliance across Overtaking/Head-On/Crossing encounters, and Monte Carlo validation across up to 4 static + 9 dynamic vessels.
  - Extracted and embedded four clean, optimized PNG figures from `arXiv:2310.05567`: `images/apf-gnc-architecture.png` (`1572x898`, 91 KB), `images/apf-static-comparison.png` (`1743x848`, 95 KB), `images/apf-colregs-encounters.png` (`1534x1926`, 212 KB), and `images/apf-congested-scenario.png` (`1192x902`, 222 KB), alongside `images/research-paper.png`.
  - Updated `research.html` Card 1, `profile.html` MAV Lab summary, `publications.html` (`arXiv Preprint` button), and `.agents/context/PROFILE_FACTS.md` to align with the paper.
- **Profile Photo & Favicon Replacement**:
  - Processed the user's new headshot into `images/aditya-profile.jpg` (`600x600`, 36 KB) and `images/favicon.png` (`192x192`, 44 KB), updated `contact-details/contact-card.html` and all 14 HTML pages (favicons, `og:image`, `twitter:image`, and JSON-LD `"image"`), and removed legacy `images/Aditya1.png`.

---

## 2026-11-27 — Phase 1 & Phase 2: Agent Workspace, Content Upgrades, Bootstrap 5.3 & Pages Workflow

- **Branch**: `feature/ui-ux-seo-optimization` (`master` and `origin/feature/personal-life` untouched).
- **Antigravity Agent Environment (Phase 1)**:
  - Added root `AGENTS.md`, `.nojekyll`, `.agents/context/{PROFILE_FACTS.md, PROJECT_STATE.md, CHANGELOG.md}`, and four workspace skills (`site-audit` with `audit_site.py`, `content-authoring`, `media-optimization`, `sync-and-deploy`).
  - Retired root `UPGRADE_DOCUMENTATION.md` into `.agents/context/CHANGELOG.md`.
- **Content & Privacy Improvements (Phase 2)**:
  - Removed personal phone number from `contact-details/contact-card.html` (retained Email, LinkedIn, GitHub, and Google Scholar; kept `pdf/CV_Aditya_Jadhav.pdf` untouched).
  - Replaced global IIT Madras header PNG with a glassmorphic **ZF Group &bull; IIT Madras** dual-affiliation badge lockup in `_partials/header.html`, while keeping IIT Madras prominent in bio/education copy.
  - Added 3-pillar **Key Highlights** strip and fixed Hobbies grammar/links in `index.html`.
  - Added structured **Experience** (brief high-level ZF Group Vehicle Motion Control highlight + MAV Lab), **Education & Teaching**, **Core Competencies & Tools**, and 2-column **Coursework** grid above the Résumé PDF viewer in `profile.html`.
  - Rewrote `research/ddp.html` and `research/sysid.html` from proposal tense to completed outcomes with *Ocean Engineering* (2023) and *ASME OMAE 2023* callouts linking to `publications.html`.
  - Updated `publications.html` & `js/citations.js` with synchronized baseline metrics (`53` citations, `h-index: 2`, `i10-index: 2`), dynamic `#last-updated` syncing, one-click **Copy BibTeX** buttons, and research cross-links; removed unused `js/last-updated.js`.
  - Added VRX technical highlights and fixed badge contrast + typos in `competitions.html`; fixed `simlation` -> `simulation` in `projects/kcs_waypoint_tracking.html`.
  - Preserved the maintenance alert in `projects.html` and stub text in `projects/cybership_guidance.html` & `projects/puma_kinematics.html` per user request.
- **Technical & Deployment Upgrades**:
  - Upgraded all 13 HTML pages (+ new `404.html`) to **Bootstrap 5.3.3 CSS-only** + **Bootstrap Icons 1.11.3**; removed jQuery, Popper.js, Bootstrap JS, Font Awesome 4.7, and unused `js/include.js` includes.
  - Added `_partials/{header.html, footer.html}` + `scripts/sync_partials.py` (`&copy; 2026`), refreshed `sitemap.xml`, fixed `datetime.now(timezone.utc)` in `scripts/fetch_citations.py`, and added `.github/workflows/deploy-pages.yml` to deploy public files only.
- **Next Steps**: Phase 3 (media/GIF optimization + dead asset cleanup) and Phase 4 (merge to `master` & switch GitHub Pages source to GitHub Actions).

---

## Historical Baseline (Sept–Oct 2026 — `feature/ui-ux-seo-optimization`)

*Consolidated from the retired root `UPGRADE_DOCUMENTATION.md`.*

- **UI/UX & Accessibility Overhaul (`e3fa075`, `935b3cc`, `4437418`)**:
  - Replaced legacy fonts and inline link shadow bugs with a modern system font stack, slate header gradient (`#0f172a` -> `#1e293b`), light card surface (`#f8fafc`), glassmorphic `.nav-pill-container`, `.card-lift`, `.badge-tag`, `.responsive-video-wrapper`, and dark `.site-footer`.
  - Added semantic HTML5 landmarks (`<header>`, `<nav>`, `<main>`, `<article>`, `<aside>`, `<footer>`), skip links, `:focus-visible` outlines, explicit image dimensions, and lazy loading on below-the-fold images.
- **Technical SEO (`e3fa075`)**:
  - Added unique `<title>`, `<meta name="description">`, `<link rel="canonical">`, Open Graph & Twitter Card tags, Schema.org JSON-LD (`Person`, `WebSite`, `ProfilePage`, `CollectionPage`, `ScholarlyArticle`), `robots.txt`, and `sitemap.xml`.
- **Live Google Scholar Citation Sync (`c824f62`, `0a3bbe4`, `8a6df63`, `b658dbf`, `e490e79`)**:
  - Added `scripts/fetch_citations.py`, `data/citations.json`, `js/citations.js` (count-up animation + OpenAlex fallback), and daily `.github/workflows/update-citations.yml`.
- **Content Updates (`8df6c9f`, `4437418`, `21962e3`, `529cd78`, `ac5ba8d`)**:
  - Standardized title to *Specialist at ZF Group*, refined MATSYA bio phrasing, and fixed `projects/kcs_waypoint_tracking.html` active nav/breadcrumb to Research.
- **Diverged Branch Note (`origin/feature/personal-life`, Sept 2026)**:
  - Experimental `journey.html` (timeline, gallery, essays) created separately; explicitly **not merged** because timeline dates conflict with `CV_Aditya_Jadhav.pdf`, gallery images total ~24.5 MB, and essays require author review.
