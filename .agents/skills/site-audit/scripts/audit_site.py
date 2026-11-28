#!/usr/bin/env python3
"""
audit_site.py - Deterministic static site auditor for adityajadhav99.github.io.

Checks HTML semantics, SEO metadata, local links/assets, Bootstrap 5.3 class usage,
privacy guardrails, JSON-LD, sitemap.xml, partial markers, and Antigravity workspace files.
"""

from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[4]
SITE_BASE_URL = "https://adityajadhav99.github.io"

IGNORE_DIRS = {".git", "_site", ".agents", "_partials"}
ASSET_DIRS = ("images", "videos", "pdf", "js")
MAX_BYTES_AGENTS_MD = 24000
WARN_IMAGE_BYTES = 500 * 1024
WARN_VIDEO_BYTES = 2 * 1024 * 1024
VIDEO_EXTENSIONS = {".mp4", ".webm"}

# Bootstrap 4 legacy classes that must not exist in HTML class attributes
BS4_CLASS_PATTERN = re.compile(
    r"^(?:"
    r"ml-(?:\w+-)?(?:\d+|auto)|"
    r"mr-(?:\w+-)?(?:\d+|auto)|"
    r"pl-(?:\w+-)?\d+|"
    r"pr-(?:\w+-)?\d+|"
    r"text-(?:sm-|md-|lg-|xl-|xxl-)?(?:left|right)|"
    r"font-weight-\w+|"
    r"font-italic|"
    r"sr-only(?:-focusable)?|"
    r"rounded-(?:sm|lg)|"
    r"embed-responsive(?:-\w+)?|"
    r"no-gutters|"
    r"close"
    r")$"
)

BANNED_CDN_PATTERNS = [
    (re.compile(r"font-awesome", re.I), "Font Awesome reference found"),
    (re.compile(r"jquery", re.I), "jQuery reference found"),
    (re.compile(r"popper\.js", re.I), "Popper.js reference found"),
    (re.compile(r"bootstrap(?:\.bundle)?(?:\.min)?\.js", re.I), "Bootstrap JS reference found"),
    (re.compile(r"bootstrap/4\.", re.I), "Bootstrap 4 stylesheet reference found"),
]

# Constructed dynamically so this script does not contain the literal string
PHONE_FRAGMENT = "879" + "60"


class PageInspector(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.html_lang: str | None = None
        self.in_title = False
        self.title_text: list[str] = []
        self.meta_description: str | None = None
        self.canonical_href: str | None = None
        self.h1_count = 0
        self.tag_balance: dict[str, list[int]] = {
            "header": [0, 0],
            "main": [0, 0],
            "footer": [0, 0],
        }
        self.ids: set[str] = set()
        self.local_refs: list[tuple[str, str]] = []
        self.raw_refs: list[str] = []
        self.scripts_src: list[str] = []
        self.stylesheets_href: list[str] = []
        self.classes: list[str] = []
        self.in_ld_json = False
        self.ld_json_chunks: list[str] = []
        self._current_ld_json: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        tag_l = tag.lower()

        if tag_l == "html":
            self.html_lang = attr_map.get("lang")
        elif tag_l == "title":
            self.in_title = True
        elif tag_l == "meta" and attr_map.get("name", "").lower() == "description":
            self.meta_description = attr_map.get("content", "")
        elif tag_l == "link":
            rel = attr_map.get("rel", "").lower().split()
            href = attr_map.get("href", "")
            if "canonical" in rel:
                self.canonical_href = href
            if "stylesheet" in rel:
                self.stylesheets_href.append(href)
            if href:
                self.local_refs.append(("link[href]", href))
                self.raw_refs.append(href)
        elif tag_l == "h1":
            self.h1_count += 1
        elif tag_l in self.tag_balance:
            self.tag_balance[tag_l][0] += 1
        elif tag_l == "script":
            src = attr_map.get("src", "")
            if src:
                self.scripts_src.append(src)
                self.local_refs.append(("script[src]", src))
                self.raw_refs.append(src)
            if attr_map.get("type", "").lower() == "application/ld+json":
                self.in_ld_json = True
                self._current_ld_json = []

        if "id" in attr_map and attr_map["id"]:
            self.ids.add(attr_map["id"])

        if "class" in attr_map and attr_map["class"]:
            self.classes.extend(attr_map["class"].split())

        if tag_l in ("a", "img", "iframe", "video", "source"):
            for attr_name in ("href", "src", "poster"):
                val = attr_map.get(attr_name, "")
                if val:
                    self.local_refs.append((f"{tag_l}[{attr_name}]", val))
                    self.raw_refs.append(val)

    def handle_endtag(self, tag: str) -> None:
        tag_l = tag.lower()
        if tag_l == "title":
            self.in_title = False
        elif tag_l in self.tag_balance:
            self.tag_balance[tag_l][1] += 1
        elif tag_l == "script" and self.in_ld_json:
            self.in_ld_json = False
            self.ld_json_chunks.append("".join(self._current_ld_json))

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_text.append(data)
        if self.in_ld_json:
            self._current_ld_json.append(data)


def is_external_or_special(ref: str) -> bool:
    return ref.startswith(("http://", "https://", "//", "mailto:", "tel:", "#", "data:", "javascript:"))


def resolve_local_ref(html_file: Path, ref: str) -> Path:
    clean = unquote(ref.split("#", 1)[0].split("?", 1)[0])
    if clean.startswith("/"):
        return ROOT / clean.lstrip("/")
    return (html_file.parent / clean).resolve()


def collect_html_pages() -> list[Path]:
    pages: list[Path] = []
    for path in sorted(ROOT.rglob("*.html")):
        rel_parts = path.relative_to(ROOT).parts
        if any(part in IGNORE_DIRS for part in rel_parts):
            continue
        if rel_parts[0] == "contact-details":
            continue
        pages.append(path)
    return pages


def audit() -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    referenced_files: set[Path] = set()

    pages = collect_html_pages()
    if not pages:
        errors.append("No HTML pages found to audit.")
        return errors, warnings

    # 1. Inspect every HTML page
    for page in pages:
        rel = page.relative_to(ROOT).as_posix()
        content = page.read_text(encoding="utf-8")
        inspector = PageInspector()
        inspector.feed(content)

        if inspector.html_lang != "en":
            errors.append(f"[{rel}] Missing or invalid <html lang='en'> (got {inspector.html_lang!r})")

        if not "".join(inspector.title_text).strip():
            errors.append(f"[{rel}] Empty or missing <title>")

        if not (inspector.meta_description and inspector.meta_description.strip()):
            errors.append(f"[{rel}] Empty or missing <meta name='description'>")

        if rel != "404.html" and not (inspector.canonical_href and inspector.canonical_href.strip()):
            errors.append(f"[{rel}] Missing <link rel='canonical'>")

        if inspector.h1_count != 1:
            errors.append(f"[{rel}] Expected exactly 1 <h1>, found {inspector.h1_count}")

        for tag, (opens, closes) in inspector.tag_balance.items():
            if opens != 1 or closes != 1:
                errors.append(f"[{rel}] Landmark <{tag}> expected 1 open/1 close, got {opens}/{closes}")

        if "<!-- PARTIAL:HEADER:START -->" not in content or "<!-- PARTIAL:FOOTER:START -->" not in content:
            errors.append(f"[{rel}] Missing partial sync markers (PARTIAL:HEADER / PARTIAL:FOOTER)")

        # Local link / asset resolution
        for kind, ref in inspector.local_refs:
            if is_external_or_special(ref):
                continue
            target = resolve_local_ref(page, ref)
            if not target.exists():
                errors.append(f"[{rel}] Broken local reference {kind} -> {ref}")
            else:
                referenced_files.add(target)

        # Bootstrap 4 class check
        bad_classes = sorted({c for c in inspector.classes if BS4_CLASS_PATTERN.match(c)})
        if bad_classes:
            errors.append(f"[{rel}] Bootstrap 4 legacy classes present: {', '.join(bad_classes)}")

        # Banned CDN check
        for url in inspector.stylesheets_href + inspector.scripts_src:
            for pattern, msg in BANNED_CDN_PATTERNS:
                if pattern.search(url):
                    errors.append(f"[{rel}] {msg}: {url}")

        # include.js alignment
        has_include_js = any("include.js" in s for s in inspector.scripts_src)
        has_contact_card = "contact-card" in inspector.ids
        if has_include_js and not has_contact_card:
            errors.append(f"[{rel}] Loads js/include.js without an #contact-card container")
        if has_contact_card and not has_include_js:
            errors.append(f"[{rel}] Has #contact-card container without loading js/include.js")

        # JSON-LD validation
        for idx, chunk in enumerate(inspector.ld_json_chunks, start=1):
            try:
                json.loads(chunk)
            except json.JSONDecodeError as exc:
                errors.append(f"[{rel}] Invalid JSON-LD block #{idx}: {exc}")

    # 2. Check contact-card fragment as well
    contact_card = ROOT / "contact-details" / "contact-card.html"
    if not contact_card.exists():
        errors.append("Missing contact-details/contact-card.html")
    else:
        cc_text = contact_card.read_text(encoding="utf-8")
        cc_inspector = PageInspector()
        cc_inspector.feed(cc_text)
        bad_cc_classes = sorted({c for c in cc_inspector.classes if BS4_CLASS_PATTERN.match(c)})
        if bad_cc_classes:
            errors.append(f"[contact-details/contact-card.html] Bootstrap 4 classes: {', '.join(bad_cc_classes)}")
        for kind, ref in cc_inspector.local_refs:
            if not is_external_or_special(ref):
                target = resolve_local_ref(contact_card, ref)
                if not target.exists():
                    errors.append(f"[contact-details/contact-card.html] Broken ref {kind} -> {ref}")
                else:
                    referenced_files.add(target)

    # 3. Scan for exposed phone fragment across non-PDF text files
    for ext in ("*.html", "*.js", "*.css", "*.md", "*.json", "*.xml"):
        for path in ROOT.rglob(ext):
            if any(part in {".git", "_site"} for part in path.relative_to(ROOT).parts):
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            if PHONE_FRAGMENT in text:
                errors.append(f"[{path.relative_to(ROOT).as_posix()}] Exposed phone fragment found")

    # 4. Validate sitemap.xml
    sitemap = ROOT / "sitemap.xml"
    if not sitemap.exists():
        errors.append("Missing sitemap.xml")
    else:
        try:
            tree = ET.parse(sitemap)
            ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
            locs = [el.text.strip() for el in tree.findall(".//sm:loc", ns) if el.text]
            if not locs:
                errors.append("[sitemap.xml] Contains no <loc> entries")
            for loc in locs:
                if not loc.startswith(SITE_BASE_URL):
                    errors.append(f"[sitemap.xml] URL outside canonical domain: {loc}")
                    continue
                rel_path = loc[len(SITE_BASE_URL):].lstrip("/") or "index.html"
                target = ROOT / rel_path
                if not target.exists():
                    errors.append(f"[sitemap.xml] Missing target file for URL: {loc}")
        except ET.ParseError as exc:
            errors.append(f"[sitemap.xml] XML parse error: {exc}")

    # 5. Validate Antigravity workspace files
    agents_md = ROOT / "AGENTS.md"
    if not agents_md.exists():
        errors.append("Missing root AGENTS.md")
    else:
        size = agents_md.stat().st_size
        if size >= MAX_BYTES_AGENTS_MD:
            errors.append(f"AGENTS.md is {size} bytes (must be < {MAX_BYTES_AGENTS_MD} bytes)")

    skills_dir = ROOT / ".agents" / "skills"
    if not skills_dir.exists():
        errors.append("Missing .agents/skills/ directory")
    else:
        skill_files = sorted(skills_dir.glob("*/SKILL.md"))
        if not skill_files:
            errors.append("No skills found under .agents/skills/*/SKILL.md")
        for skill_md in skill_files:
            raw = skill_md.read_text(encoding="utf-8")
            fm = re.match(r"^---\s*\n(.*?)\n---", raw, re.DOTALL)
            if not fm:
                errors.append(f"[{skill_md.relative_to(ROOT).as_posix()}] Missing YAML frontmatter")
                continue
            fm_body = fm.group(1)
            if not re.search(r"^name:\s*\S+", fm_body, re.M):
                errors.append(f"[{skill_md.relative_to(ROOT).as_posix()}] Missing 'name' in frontmatter")
            if not re.search(r"^description:\s*\S+", fm_body, re.M):
                errors.append(f"[{skill_md.relative_to(ROOT).as_posix()}] Missing 'description' in frontmatter")

    # 6. Collect CSS/JS asset references (e.g. data/citations.json referenced in citations.js)
    for js_file in (ROOT / "js").glob("*.js"):
        js_text = js_file.read_text(encoding="utf-8", errors="ignore")
        for match in re.findall(r"""['"](\./|\../)?([a-zA-Z0-9_./-]+\.(?:json|html|png|jpg|mp4|webm))['"]""", js_text):
            candidate = (ROOT / match[1]).resolve()
            if candidate.exists():
                referenced_files.add(candidate)

    # 7. Warnings: large assets and unreferenced files (tracked for Phase 3)
    for asset_dir in ASSET_DIRS:
        dir_path = ROOT / asset_dir
        if not dir_path.exists():
            continue
        for item in sorted(dir_path.rglob("*")):
            if not item.is_file():
                continue
            rel_asset = item.relative_to(ROOT).as_posix()
            size = item.stat().st_size
            size_limit = WARN_VIDEO_BYTES if item.suffix.lower() in VIDEO_EXTENSIONS else WARN_IMAGE_BYTES
            if size > size_limit:
                warnings.append(f"Large asset ({size / (1024 * 1024):.2f} MB): {rel_asset}")
            if item.resolve() not in referenced_files:
                warnings.append(f"Unreferenced asset ({size / 1024:.1f} KB): {rel_asset}")

    return errors, warnings


def main() -> int:
    errors, warnings = audit()
    print(f"Audited repository at {ROOT}")
    print(f"Errors: {len(errors)} | Warnings: {len(warnings)}")

    if warnings:
        print("\n--- WARNINGS (Non-blocking / Phase 3 Backlog) ---")
        for w in warnings:
            print(f"  [WARN] {w}")

    if errors:
        print("\n--- ERRORS (Must Fix) ---")
        for e in errors:
            print(f"  [ERR]  {e}")
        return 1

    print("\nAudit PASSED with 0 errors.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
