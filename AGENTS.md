# Repository Agent Guidelines (`adityajadhav99.github.io`)

This repository is the personal portfolio and academic website of **Aditya Kailas Jadhav** (`https://adityajadhav99.github.io/`), hosted on GitHub Pages.

## Tech Stack & Architecture

- **Pure Static Site**: Hand-authored HTML5, CSS3, and vanilla JavaScript. No bundler, Node build step, or static site generator.
- **Styling & Icons**: **Bootstrap 5.3.3 CSS-only** + **Bootstrap Icons 1.11.3** + custom design tokens in `css/styles.css`.
  - **Do NOT add** jQuery, Popper.js, Bootstrap JS, or Font Awesome.
  - **Do NOT use** legacy Bootstrap 4 utility classes (`mr-*`, `ml-*`, `pr-*`, `pl-*`, `text-*-left`, `text-*-right`, `font-weight-*`, `font-italic`, `sr-only`, `rounded-lg`, `embed-responsive`). Always use Bootstrap 5 equivalents (`me-*`, `ms-*`, `pe-*`, `ps-*`, `text-*-start`, `text-*-end`, `fw-*`, `fst-italic`, `visually-hidden`, `rounded-3`, `ratio`).
- **Shared Chrome (`_partials/`)**:
  - Header/navigation (`_partials/header.html`) and footer (`_partials/footer.html`) are synced across every HTML page via `python scripts/sync_partials.py` using `<!-- PARTIAL:HEADER:START/END -->` and `<!-- PARTIAL:FOOTER:START/END -->` markers.
  - Never manually edit a `<header>` or `<footer>` on individual pages; update the partial and run `python scripts/sync_partials.py`.
- **Dynamic Client Components**:
  - `js/include.js` injects `contact-details/contact-card.html` only on pages containing `id="contact-card"` (`index.html`, `profile.html`). Do not load `js/include.js` on pages without `#contact-card`.
  - `js/citations.js` reads `data/citations.json` (kept fresh daily by `.github/workflows/update-citations.yml` + `scripts/fetch_citations.py`) and checks OpenAlex live increments on `publications.html`.
- **Browser Support Policy**:
  - Target **Baseline Widely Available** web platform features plus graceful progressive enhancement.
  - If interactive modals or lightboxes are added in the future, use native HTML `<dialog closedby="any">` via `showModal()` with a backdrop click-coordinates fallback for browsers without `closedby` support—never jQuery/Bootstrap JS modals.

## Mandatory Session Protocol

### 1. Start of Every Session
1. Read `.agents/context/PROJECT_STATE.md` to check active branches, deployment status, page statuses, and open backlog items.
2. Read the top entries of `.agents/context/CHANGELOG.md` to understand what was recently modified and why.
3. Consult `.agents/context/PROFILE_FACTS.md` before writing or editing any biographical dates, job titles, degrees, publications, DOIs, competition results, or links.

### 2. End of Every Editing Session
1. Run `python scripts/sync_partials.py --check` (if HTML partials or pages changed).
2. Run `python .agents/skills/site-audit/scripts/audit_site.py` and confirm **0 errors**.
3. Prepend a new dated entry to `.agents/context/CHANGELOG.md` (Date, Branch, Summary, Files Changed, Verification Results, Next Steps).
4. Update `.agents/context/PROJECT_STATE.md` if page statuses, branches, ADRs, or backlog items changed.

## Content, Privacy & Confidentiality Guardrails

- **Public Repository**: Everything committed to git is public. Never store secrets, API keys, private notes, or personal phone numbers in HTML, JS, CSS, JSON, or `.agents/` markdown files.
- **No Unverified Claims**: Never invent timeline dates, metrics, controller specifics, or essays. Cross-check against `.agents/context/PROFILE_FACTS.md`.
- **ZF Group Confidentiality**: Keep mentions of ZF Group work strictly brief and high-level (role, domain of Vehicle Motion Control). Do **not** publish proprietary project names, internal tooling, CAN/signal details, controller frequencies, Lyapunov/MPC design specifics, or cloud/OTA pipeline details.
- **Explicit Deferrals**: Do not modify `pdf/CV_Aditya_Jadhav.pdf`, merge `origin/feature/personal-life` (`journey.html`), or remove the `projects.html` maintenance warning / project stubs unless explicitly requested by the user.

## Mandatory Verification

Before completing any HTML, CSS, JS, or asset edit:

```bash
python scripts/sync_partials.py --check
python .agents/skills/site-audit/scripts/audit_site.py
```

Both commands must pass with exit code `0`.

## Git & Pull Request Workflow

- Always develop and test changes on a feature branch (e.g., `feature/ui-ux-seo-optimization`), never committing directly to `master`.
- After verifying `sync_partials.py --check` and `audit_site.py`, commit on the feature branch, push to `origin`, and open a Pull Request into `master`.
- Merging into `master` automatically triggers `.github/workflows/deploy-pages.yml` to publish only the public website assets to GitHub Pages.

