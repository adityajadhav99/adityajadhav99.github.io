#!/usr/bin/env python3
"""
sync_partials.py - Synchronize shared header and footer partials across all HTML pages.

Usage:
    python scripts/sync_partials.py           # Update all HTML files in place
    python scripts/sync_partials.py --check   # Verify all HTML files match partials
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARTIALS_DIR = ROOT / "_partials"

NAV_ITEMS = [
    ("home", "index.html", "Home"),
    ("profile", "profile.html", "Profile"),
    ("competitions", "competitions.html", "Competitions"),
    ("research", "research.html", "Research"),
    ("publications", "publications.html", "Publications"),
    ("projects", "projects.html", "Projects"),
]

# Registry of every public HTML page and its nav/base metadata
PAGES: dict[str, dict[str, object]] = {
    "index.html": {"base": "./", "active": "home", "is_home": True},
    "profile.html": {"base": "./", "active": "profile", "is_home": False},
    "competitions.html": {"base": "./", "active": "competitions", "is_home": False},
    "research.html": {"base": "./", "active": "research", "is_home": False},
    "publications.html": {"base": "./", "active": "publications", "is_home": False},
    "projects.html": {"base": "./", "active": "projects", "is_home": False},
    "404.html": {"base": "/", "active": "none", "is_home": False},
    "projects/kcs_project.html": {"base": "../", "active": "projects", "is_home": False},
    "projects/cybership_guidance.html": {"base": "../", "active": "projects", "is_home": False},
    "projects/gazebo_3rs.html": {"base": "../", "active": "projects", "is_home": False},
    "projects/puma_kinematics.html": {"base": "../", "active": "projects", "is_home": False},
    "projects/kcs_waypoint_tracking.html": {"base": "../", "active": "research", "is_home": False},
    "research/ddp.html": {"base": "../", "active": "research", "is_home": False},
    "research/sysid.html": {"base": "../", "active": "research", "is_home": False},
}

HEADER_PATTERN = re.compile(
    r"(?P<indent>[ \t]*)<!-- PARTIAL:HEADER:START -->.*?<!-- PARTIAL:HEADER:END -->",
    re.DOTALL,
)
FOOTER_PATTERN = re.compile(
    r"(?P<indent>[ \t]*)<!-- PARTIAL:FOOTER:START -->.*?<!-- PARTIAL:FOOTER:END -->",
    re.DOTALL,
)


def indent_block(block: str, indent: str) -> str:
    lines = block.strip("\r\n").splitlines()
    return "\n".join(f"{indent}{line}" if line else "" for line in lines)


def render_header(template: str, base: str, active: str, is_home: bool) -> str:
    if is_home:
        title_html = '<h1 class="site-title">Aditya Kailas Jadhav</h1>'
    else:
        title_html = (
            f'<p class="site-title mb-1">'
            f'<a href="{base}index.html" class="text-white text-decoration-none">Aditya Kailas Jadhav</a>'
            f"</p>"
        )

    nav_lines = []
    for key, filename, label in NAV_ITEMS:
        if key == active:
            nav_lines.append(
                f'<a class="nav-pill-link active" href="{base}{filename}" aria-current="page">{label}</a>'
            )
        else:
            nav_lines.append(f'<a class="nav-pill-link" href="{base}{filename}">{label}</a>')

    nav_html = "\n            ".join(nav_lines)
    rendered = template.replace("{{TITLE_HTML}}", title_html)
    rendered = rendered.replace("{{NAV_LINKS}}", nav_html)
    return rendered


def sync_page(
    rel_path: str,
    meta: dict[str, object],
    header_tpl: str,
    footer_tpl: str,
    check_only: bool,
) -> tuple[bool, str | None]:
    file_path = ROOT / rel_path
    if not file_path.exists():
        return False, f"Missing page registered in PAGES: {rel_path}"

    original = file_path.read_text(encoding="utf-8")
    newline = "\r\n" if "\r\n" in original else "\n"

    if not HEADER_PATTERN.search(original):
        return False, f"[{rel_path}] Missing <!-- PARTIAL:HEADER:START/END --> markers"
    if not FOOTER_PATTERN.search(original):
        return False, f"[{rel_path}] Missing <!-- PARTIAL:FOOTER:START/END --> markers"

    rendered_header = render_header(
        header_tpl,
        str(meta["base"]),
        str(meta["active"]),
        bool(meta["is_home"]),
    )

    def replace_header(match: re.Match[str]) -> str:
        indent = match.group("indent")
        body = indent_block(rendered_header, indent)
        return (
            f"{indent}<!-- PARTIAL:HEADER:START -->\n"
            f"{body}\n"
            f"{indent}<!-- PARTIAL:HEADER:END -->"
        )

    def replace_footer(match: re.Match[str]) -> str:
        indent = match.group("indent")
        body = indent_block(footer_tpl, indent)
        return (
            f"{indent}<!-- PARTIAL:FOOTER:START -->\n"
            f"{body}\n"
            f"{indent}<!-- PARTIAL:FOOTER:END -->"
        )

    updated = HEADER_PATTERN.sub(replace_header, original, count=1)
    updated = FOOTER_PATTERN.sub(replace_footer, updated, count=1)
    if newline == "\r\n":
        updated = updated.replace("\r\n", "\n").replace("\n", "\r\n")

    changed = updated != original
    if changed and not check_only:
        file_path.write_text(updated, encoding="utf-8")

    return changed, None


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync shared header/footer partials across pages.")
    parser.add_argument("--check", action="store_true", help="Exit non-zero if any page is out of sync.")
    args = parser.parse_args()

    header_tpl = (PARTIALS_DIR / "header.html").read_text(encoding="utf-8")
    footer_tpl = (PARTIALS_DIR / "footer.html").read_text(encoding="utf-8")

    errors: list[str] = []
    changed_pages: list[str] = []

    for rel_path, meta in PAGES.items():
        changed, err = sync_page(rel_path, meta, header_tpl, footer_tpl, args.check)
        if err:
            errors.append(err)
        elif changed:
            changed_pages.append(rel_path)

    if errors:
        for err in errors:
            print(f"[ERR] {err}", file=sys.stderr)
        return 1

    if args.check:
        if changed_pages:
            print(f"Out of sync ({len(changed_pages)} pages): {', '.join(changed_pages)}", file=sys.stderr)
            return 1
        print(f"All {len(PAGES)} pages are in sync with _partials/.")
        return 0

    if changed_pages:
        print(f"Updated {len(changed_pages)} pages: {', '.join(changed_pages)}")
    else:
        print(f"All {len(PAGES)} pages already up to date.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
