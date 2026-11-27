---
name: site-audit
description: >-
  Use this skill to verify HTML semantics, SEO metadata, internal links, Bootstrap 5.3
  class compliance, privacy rules, JSON-LD, sitemap integrity, and media weight budgets
  across the website before finishing any edit or deployment.
---

# Website Audit Runbook

Runs deterministic checks across all HTML, CSS, JS, XML, and agent configuration files in the repository.

## Steps

1. Sync shared header/footer partials if any HTML page or `_partials/` template changed:
   ```bash
   python scripts/sync_partials.py --check
   ```
   If out of sync, run `python scripts/sync_partials.py` first.

2. Run the automated audit script from the repository root:
   ```bash
   python .agents/skills/site-audit/scripts/audit_site.py
   ```

3. Review output:
   - **Errors** (non-zero exit code): Must be fixed before completing a task. Covers missing/duplicate `<h1>`, unbalanced landmarks, broken local `href`/`src`, Bootstrap 4 legacy classes, banned libraries (jQuery, Popper, Bootstrap JS, Font Awesome), exposed phone numbers, invalid JSON-LD or `sitemap.xml`, misconfigured `js/include.js`, and invalid `AGENTS.md` / `SKILL.md` metadata.
   - **Warnings** (exit code `0`): Oversized assets (`> 500 KB`) and unreferenced assets tracked for Phase 3 cleanup. Do not introduce new oversized or unreferenced assets.
