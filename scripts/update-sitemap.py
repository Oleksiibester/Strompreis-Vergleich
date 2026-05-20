#!/usr/bin/env python3
"""
update-sitemap.py — Generiert sitemap.xml neu aus allen index.html-Dateien.

Aufruf:
    python scripts/update-sitemap.py

- Findet alle /<path>/index.html im Projekt-Root (außer in _build/, scripts/, prompts/, content/).
- Liest aus jeder Datei die <link rel="canonical">-URL und das lastmod-Datum (Dateimtime).
- Schreibt sitemap.xml neu.
- Validiert, dass alle wichtigen Hauptseiten enthalten sind.
"""

import os
import re
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).parent.parent
SITE_URL = "https://strompreis-vergleich.de"
EXCLUDE_DIRS = {"_build", "scripts", "prompts", "content", "__pycache__"}

# Mindestens diese Seiten müssen in der Sitemap auftauchen, sonst Warnung
REQUIRED_PAGES = [
    "/", "/stromanbieter-wechseln/", "/stromtarif-vergleich/",
    "/stromkosten-senken/", "/oekostrom-vergleich/",
    "/stromanbieter-bei-umzug/", "/stromtarif-verstehen/",
    "/grundversorgung-wechseln/", "/preisgarantie-strom/",
    "/bonus-stromtarif/", "/arbeitspreis-grundpreis/",
    "/stromverbrauch-kwh/", "/blog/", "/faq/", "/ueber-uns/",
    "/redaktion/", "/impressum/", "/datenschutz/", "/affiliate-hinweis/",
]


def is_draft(html_path: Path) -> bool:
    """Erkennt Drafts an noindex,nofollow im <meta name='robots'>."""
    try:
        # Nur den Anfang der Datei lesen (das <head> reicht)
        with open(html_path, "r", encoding="utf-8") as f:
            head_content = f.read(4096)
        return bool(re.search(
            r'<meta\s+name=["\']robots["\']\s+content=["\']\s*noindex',
            head_content,
            re.IGNORECASE,
        ))
    except Exception:
        return False


def discover_pages():
    """Findet alle index.html und liefert (url_path, lastmod_iso).

    Drafts (Seiten mit noindex,nofollow im robots-Meta) werden ausgeschlossen.
    """
    pages = []
    drafts_excluded = []

    # Root index.html
    root_index = ROOT / "index.html"
    if root_index.exists() and not is_draft(root_index):
        pages.append(("/", datetime.fromtimestamp(root_index.stat().st_mtime).date().isoformat()))

    # Alle Unter-Verzeichnisse rekursiv
    for path in ROOT.rglob("index.html"):
        rel = path.relative_to(ROOT)
        parts = rel.parts
        if any(p in EXCLUDE_DIRS for p in parts):
            continue
        if str(rel) == "index.html":
            continue  # schon abgehandelt
        url_path = "/" + "/".join(parts[:-1]) + "/"
        if is_draft(path):
            drafts_excluded.append(url_path)
            continue
        lastmod = datetime.fromtimestamp(path.stat().st_mtime).date().isoformat()
        pages.append((url_path, lastmod))

    if drafts_excluded:
        print(f"  ⏸ {len(drafts_excluded)} Draft(s) ausgeschlossen:")
        for d in drafts_excluded:
            print(f"     - {d}")

    return sorted(set(pages))


def page_priority(url_path: str) -> str:
    if url_path == "/":
        return "1.0"
    if url_path.startswith("/blog/") and url_path != "/blog/":
        return "0.6"
    if url_path in {"/impressum/", "/datenschutz/", "/affiliate-hinweis/", "/ueber-uns/"}:
        return "0.3"
    if url_path == "/blog/" or url_path == "/faq/":
        return "0.7"
    return "0.8"  # Ratgeber-Hauptseiten


def page_changefreq(url_path: str) -> str:
    if url_path == "/":
        return "weekly"
    if url_path.startswith("/blog/"):
        return "monthly"
    if url_path in {"/impressum/", "/datenschutz/", "/affiliate-hinweis/", "/ueber-uns/"}:
        return "yearly"
    return "monthly"


def build_sitemap(pages):
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for url_path, lastmod in pages:
        loc = f"{SITE_URL}{url_path}"
        lines.append("  <url>")
        lines.append(f"    <loc>{loc}</loc>")
        lines.append(f"    <lastmod>{lastmod}</lastmod>")
        lines.append(f"    <changefreq>{page_changefreq(url_path)}</changefreq>")
        lines.append(f"    <priority>{page_priority(url_path)}</priority>")
        lines.append("  </url>")
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def main():
    pages = discover_pages()
    found_urls = {p[0] for p in pages}

    missing = [p for p in REQUIRED_PAGES if p not in found_urls]
    if missing:
        print("⚠ Warnung: Folgende erwartete Seiten fehlen:")
        for p in missing:
            print(f"   - {p}")

    sitemap = build_sitemap(pages)
    target = ROOT / "sitemap.xml"
    target.write_text(sitemap, encoding="utf-8")
    print(f"✓ {len(pages)} URLs in sitemap.xml geschrieben.")
    print(f"  → {target}")


if __name__ == "__main__":
    main()
