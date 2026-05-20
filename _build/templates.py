"""
Build-Skript für strompreis-vergleich.de
Generiert alle 12 HTML-Seiten aus zentralen Templates.
Vorteil: Header/Footer/Meta-Logik konsistent, leicht wartbar.
"""

import os
import html
from pathlib import Path
from textwrap import dedent

BASE = Path(__file__).parent.parent
SITE_URL = "https://strompreis-vergleich.de"
CHECK24_LINK = "#CHECK24_PARTNERLINK_HIER_EINFUEGEN"

# Hauptnavigation — Mix aus Anker und echten Pfaden.
# Anker (z. B. "warum-jetzt-pruefen") werden je nach Seite zu '#anker' oder '/#anker'.
# Echte Pfade beginnen mit '/' und bleiben unverändert.
NAV = [
    ("warum-jetzt-pruefen", "Warum jetzt prüfen"),
    ("so-funktioniert-es", "So funktioniert es"),
    ("worauf-achten", "Worauf achten"),
    ("/blog/", "Blog"),
    ("/faq/", "FAQ"),
]

# Footer-Spalten
FOOTER_RATGEBER = [
    ("/stromanbieter-wechseln/", "Stromanbieter wechseln"),
    ("/stromtarif-vergleich/", "Stromtarif vergleichen"),
    ("/stromkosten-senken/", "Stromkosten senken"),
    ("/oekostrom-vergleich/", "Ökostrom Vergleich"),
    ("/stromanbieter-bei-umzug/", "Stromanbieter bei Umzug"),
    ("/grundversorgung-wechseln/", "Grundversorgung wechseln"),
]

FOOTER_THEMEN = [
    ("/stromtarif-verstehen/", "Stromtarif verstehen"),
    ("/arbeitspreis-grundpreis/", "Arbeitspreis & Grundpreis"),
    ("/preisgarantie-strom/", "Preisgarantie"),
    ("/bonus-stromtarif/", "Bonus-Tarife"),
    ("/stromverbrauch-kwh/", "Stromverbrauch in kWh"),
]

FOOTER_PORTAL = [
    ("/blog/", "Blog"),
    ("/faq/", "FAQ"),
    ("/ueber-uns/", "Über uns"),
    ("/redaktion/", "Redaktion"),
    ("/affiliate-hinweis/", "Affiliate-Hinweis"),
]

FOOTER_RECHT = [
    ("/impressum/", "Impressum"),
    ("/datenschutz/", "Datenschutz"),
    ("/affiliate-hinweis/", "Affiliate-Hinweis"),
]


# ----- SVG-Icons (inline für Performance) -----
ICON_MARK = '''<svg viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <path d="M13 2L4.5 13.5h6L9 22l9-12h-6.5L13 2z" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" fill="currentColor" fill-opacity="0.15"/>
</svg>'''

ICON_MENU = '''<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M4 6h16M4 12h16M4 18h16" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'''

ICON_ARROW = '<svg class="arrow" width="16" height="16" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

ICON_INFO = '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="12" cy="12" r="10" stroke="currentColor" stroke-width="1.6"/><path d="M12 8v.01M11 12h1v4h1" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>'

# ----- Affiliate-Hinweis -----
# Kompakter Hinweis für Unterseiten und Blogartikel. Auf der Startseite bewusst NICHT
# eingebunden (dort: dezenter Disclaimer im Hero). Auf jeder SEO-Unterseite und in
# jedem Blogartikel wird er einmal — meist am Seitenende — eingeblendet.
AFFILIATE_NOTICE_INLINE = '<p class="affiliate-mini">In Kooperation mit CHECK24 · <a href="/affiliate-hinweis/">Details</a></p>'


def html_escape(s: str) -> str:
    return html.escape(s, quote=True)


def render_head(title: str, description: str, path: str,
                extra_jsonld: list = None, noindex: bool = False) -> str:
    """Rendert <head> inkl. Meta-Tags, OG, Canonical und JSON-LD-Basis.

    noindex=True wird für Drafts genutzt — die Seite wird gebaut und ist
    technisch erreichbar, aber für Suchmaschinen gesperrt und wird auch nicht
    in die Sitemap aufgenommen.
    """
    canonical = f"{SITE_URL}{path}"
    extras = ""
    if extra_jsonld:
        for block in extra_jsonld:
            extras += f'\n<script type="application/ld+json">{block}</script>'
    robots_content = "noindex, nofollow" if noindex else "index, follow, max-image-preview:large"
    return f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html_escape(title)}</title>
<meta name="description" content="{html_escape(description)}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="{robots_content}">
<meta property="og:type" content="website">
<meta property="og:title" content="{html_escape(title)}">
<meta property="og:description" content="{html_escape(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="de_DE">
<meta property="og:site_name" content="strompreis-vergleich.de">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0B2545">
<script>document.documentElement.classList.add('js');</script>
<link rel="stylesheet" href="/assets/css/styles.css">
<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">
<script type="application/ld+json">{{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "name": "strompreis-vergleich.de",
  "url": "{SITE_URL}",
  "inLanguage": "de-DE",
  "description": "Ratgeber-Portal für Stromtarif-Vergleich, Anbieterwechsel und Ökostrom in Deutschland."
}}</script>
<script type="application/ld+json">{{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "strompreis-vergleich.de",
  "url": "{SITE_URL}",
  "logo": "{SITE_URL}/assets/logo.svg",
  "description": "Transparenter Ratgeber mit Partnervergleich zu Stromtarifen, Anbieterwechsel und Ökostrom in Deutschland."
}}</script>{extras}
</head>"""


def render_header(path: str = "/") -> str:
    """Sticky Header mit Logo, Hauptnav, Mobile-Toggle, Mobile-Menü.

    path: aktueller URL-Pfad ('/', '/faq/', '/blog/', ...). Steuert:
      1. wie Anker-Navigationspunkte gerendert werden ('#anker' auf Startseite,
         '/#anker' auf Unterseiten),
      2. welcher Eintrag aria-current="page" erhält.
    """
    def link_for(target):
        if target.startswith("/"):
            return target
        return ("#" if path == "/" else "/#") + target

    def is_current(target):
        if target.startswith("/"):
            return path == target
        # Anker sind nur dann "aktiv", wenn wir auf der Startseite sind UND
        # der User wirklich dorthin gescrollt hat — das wissen wir hier nicht.
        # Daher nie aria-current für Anker setzen.
        return False

    def nav_a(target, label):
        href = link_for(target)
        cur = ' aria-current="page"' if is_current(target) else ""
        return f'<a href="{href}"{cur}>{html_escape(label)}</a>'

    nav_links = "\n".join(f'      {nav_a(t, l)}' for t, l in NAV)
    mobile_links = "\n".join(f'    {nav_a(t, l)}' for t, l in NAV)
    return f"""<a class="skip-link" href="#main">Zum Hauptinhalt springen</a>
<header class="site-header">
  <div class="container">
    <a class="brand" href="/" aria-label="strompreis-vergleich.de — Startseite">
      <span class="brand-mark" aria-hidden="true">{ICON_MARK}</span>
      <span class="brand-text">
        strompreis-vergleich<span style="color:var(--accent-cta)">.</span>de
        <small>Vergleich &amp; Ratgeber</small>
      </span>
    </a>
    <nav class="main-nav" aria-label="Hauptnavigation">
{nav_links}
      <a href="{CHECK24_LINK}" class="btn btn-primary" rel="nofollow sponsored noopener" target="_blank">Tarife vergleichen {ICON_ARROW}</a>
    </nav>
    <button class="nav-toggle" aria-label="Menü öffnen" aria-expanded="false" aria-controls="mobile-menu">
      {ICON_MENU}
    </button>
  </div>
  <nav class="mobile-menu" id="mobile-menu" aria-label="Mobile Navigation">
{mobile_links}
    <a class="btn btn-primary" href="{CHECK24_LINK}" rel="nofollow sponsored noopener" target="_blank">Jetzt Tarife vergleichen {ICON_ARROW}</a>
  </nav>
</header>"""


def render_footer() -> str:
    ratgeber = "\n".join(f'      <li><a href="{h}">{html_escape(l)}</a></li>' for h, l in FOOTER_RATGEBER)
    themen = "\n".join(f'      <li><a href="{h}">{html_escape(l)}</a></li>' for h, l in FOOTER_THEMEN)
    portal = "\n".join(f'      <li><a href="{h}">{html_escape(l)}</a></li>' for h, l in FOOTER_PORTAL)
    recht = "\n".join(f'      <li><a href="{h}">{html_escape(l)}</a></li>' for h, l in FOOTER_RECHT)

    return f"""<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-brand">
        <a class="brand" href="/" style="color:#fff">
          <span class="brand-mark" aria-hidden="true">{ICON_MARK}</span>
          <span class="brand-text">strompreis-vergleich<span style="color:var(--accent-cta)">.</span>de<small>Vergleich &amp; Ratgeber</small></span>
        </a>
        <p>Transparenter Ratgeber mit Partnervergleich rund um Stromtarife, Anbieterwechsel und Ökostrom in Deutschland. Der eigentliche Tarif­vergleich erfolgt über unseren externen Partner.</p>
      </div>
      <div class="footer-col">
        <h5>Ratgeber</h5>
        <ul>
{ratgeber}
        </ul>
      </div>
      <div class="footer-col">
        <h5>Themen</h5>
        <ul>
{themen}
        </ul>
      </div>
      <div class="footer-col">
        <h5>Portal</h5>
        <ul>
{portal}
        </ul>
      </div>
      <div class="footer-col">
        <h5>Rechtliches</h5>
        <ul>
{recht}
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span id="current-year">2026</span> strompreis-vergleich.de — Alle Inhalte dienen der Information und ersetzen keine Rechts- oder Energieberatung.</span>
      <div class="legal-links">
        <a href="/impressum/">Impressum</a>
        <a href="/datenschutz/">Datenschutz</a>
        <a href="/affiliate-hinweis/">Affiliate-Hinweis</a>
      </div>
    </div>
  </div>
</footer>
{STICKY_MOBILE_CTA}
<script src="/assets/js/main.js" defer></script>
</body>
</html>"""


def render_breadcrumb(items: list) -> tuple:
    """Erzeugt sichtbares Breadcrumb + JSON-LD-BreadcrumbList.
    items: List[(label, url_or_None)]"""
    # Sichtbar
    parts = []
    for i, (label, url) in enumerate(items):
        if url and i < len(items) - 1:
            parts.append(f'<a href="{url}">{html_escape(label)}</a>')
        else:
            parts.append(f'<span>{html_escape(label)}</span>')
    sep = ' <span class="sep">/</span> '
    visible = f'<nav class="breadcrumbs" aria-label="Breadcrumb">{sep.join(parts)}</nav>'

    # JSON-LD
    json_items = []
    for i, (label, url) in enumerate(items):
        full_url = f"{SITE_URL}{url}" if url else f"{SITE_URL}{items[-1][1] or ''}"
        json_items.append(
            f'{{"@type":"ListItem","position":{i+1},"name":"{html_escape(label)}","item":"{full_url}"}}'
        )
    jsonld = (
        '{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[' +
        ",".join(json_items) + "]}"
    )
    return visible, jsonld


def render_faq_jsonld(qa_pairs: list) -> str:
    """qa_pairs: List[(question, answer_plain)]"""
    items = []
    for q, a in qa_pairs:
        # Antwort als reiner Text für JSON-LD (HTML aus answers entfernen)
        import re
        plain = re.sub(r'<[^>]+>', '', a).strip()
        plain = plain.replace('\n', ' ').replace('"', '\\"')
        q_clean = q.replace('"', '\\"')
        items.append(
            f'{{"@type":"Question","name":"{q_clean}","acceptedAnswer":{{"@type":"Answer","text":"{plain}"}}}}'
        )
    return (
        '{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[' +
        ",".join(items) + "]}"
    )


def render_faq_section(qa_pairs: list, heading: str = "Häufige Fragen") -> str:
    items_html = ""
    for q, a in qa_pairs:
        items_html += f'''
    <details class="faq-item">
      <summary>{html_escape(q)}</summary>
      <div class="faq-answer">
        {a}
      </div>
    </details>'''
    return f'''<section class="section" id="faq">
  <div class="container-narrow">
    <div class="section-header">
      <span class="eyebrow">FAQ</span>
      <h2>{html_escape(heading)}</h2>
      <p>Antworten auf die wichtigsten Fragen rund um den Stromvergleich.</p>
    </div>
    <div class="faq-list">{items_html}
    </div>
  </div>
</section>'''


def final_cta(title: str = "Bereit für den Tarifvergleich?",
              text: str = "Geben Sie beim Partner Postleitzahl und Jahresverbrauch ein und vergleichen Sie passende Tarife für Ihre Region.",
              button: str = "Jetzt Stromtarife vergleichen") -> str:
    """Dunkler CTA-Block am Seitenende — auf Startseite und Unterseiten."""
    return f'''<section class="section">
  <div class="container-narrow">
    <div class="final-cta">
      <h2>{html_escape(title)}</h2>
      <p>{html_escape(text)}</p>
      <a class="btn btn-primary btn-large" href="{CHECK24_LINK}" rel="nofollow sponsored noopener" target="_blank">{html_escape(button)} {ICON_ARROW}</a>
      <p class="note">Der eigentliche Tarifvergleich erfolgt über unseren externen Partner.</p>
    </div>
  </div>
</section>'''


def cta_inline(title: str, text: str, button: str = "Tarife beim Partner prüfen") -> str:
    """Schlanker Inline-CTA mitten in Artikeln."""
    return f'''<div class="cta-inline">
  <div>
    <h4>{html_escape(title)}</h4>
    <p>{html_escape(text)}</p>
  </div>
  <a class="btn btn-primary" href="{CHECK24_LINK}" rel="nofollow sponsored noopener" target="_blank">{html_escape(button)} {ICON_ARROW}</a>
</div>'''


# Rueckwaertskompatibilitaet: aeltere Build-Skripte nutzen cta_box() noch.
def cta_box(title: str, text: str, button: str = "Jetzt Stromtarife vergleichen",
            note: str = "Der eigentliche Tarifvergleich erfolgt über unseren Partner.") -> str:
    return final_cta(title=title, text=text, button=button)


# ----- Hero-Compare-Box (Startseite) -----
def compare_box() -> str:
    """Die Vergleichs-Startbox rechts im Hero.
    Wichtig: KEIN echtes Formular, keine Berechnung, keine Datenspeicherung.
    Reine vorbereitende Info-Box mit CTA zum Partner."""
    icon_pin = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>'
    icon_bolt = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>'
    icon_compare = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><line x1="20" y1="20" x2="16.65" y2="16.65"/></svg>'
    return f'''<aside class="compare-box" aria-label="Stromvergleich starten">
  <div class="compare-box-header">
    <span class="compare-icon" aria-hidden="true">{icon_compare}</span>
    <div>
      <h2>Stromvergleich starten</h2>
      <p>Sie brauchen nur zwei Angaben.</p>
    </div>
  </div>
  <div class="compare-fields">
    <div class="compare-field">
      <span class="compare-field-icon" aria-hidden="true">{icon_pin}</span>
      <span class="compare-field-text"><strong>Postleitzahl</strong><span>Ihr Wohnort bestimmt die verfügbaren Tarife.</span></span>
    </div>
    <div class="compare-field">
      <span class="compare-field-icon" aria-hidden="true">{icon_bolt}</span>
      <span class="compare-field-text"><strong>Jahresverbrauch in kWh</strong><span>Steht auf Ihrer letzten Stromabrechnung.</span></span>
    </div>
  </div>
  <a class="btn btn-primary" href="{CHECK24_LINK}" rel="nofollow sponsored noopener" target="_blank">Jetzt bei CHECK24 prüfen {ICON_ARROW}</a>
  <p class="compare-box-note">Die Berechnung erfolgt bei CHECK24. Auf dieser Seite werden keine Tarife berechnet.</p>
</aside>'''


# ----- Trust-Bar (4 Häkchenpunkte unter Hero) -----
def trust_bar() -> str:
    icon_check = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="20 6 9 17 4 12"/></svg>'
    items = [
        "Kostenlos beim Partner vergleichen",
        "PLZ und Verbrauch genügen",
        "Klare Preise",
        "Tarifdetails einfach erklärt",
    ]
    items_html = "\n".join(
        f'      <div class="trust-bar-item">{icon_check}<span>{html_escape(t)}</span></div>'
        for t in items
    )
    return f'''<section class="trust-bar" aria-label="Vertrauen">
  <div class="container">
    <div class="trust-bar-list">
{items_html}
    </div>
  </div>
</section>'''


# ----- Sticky Mobile CTA (nur auf Mobile sichtbar) -----
STICKY_MOBILE_CTA = f'''<div class="sticky-mobile-cta" role="complementary">
  <a class="btn btn-primary" href="{CHECK24_LINK}" rel="nofollow sponsored noopener" target="_blank">Stromtarife vergleichen {ICON_ARROW}</a>
</div>'''


# ===== Helpers für SEO-Unterseiten & Blogartikel =====

def last_updated(date_iso: str, label: str = "Zuletzt aktualisiert") -> str:
    """Sichtbarer Update-Hinweis mit <time>-Element für SEO/Strukturierung.
    date_iso: 'YYYY-MM-DD'"""
    # Deutsche Datumsformatierung
    try:
        y, m, d = date_iso.split("-")
        months = ["Januar", "Februar", "März", "April", "Mai", "Juni",
                  "Juli", "August", "September", "Oktober", "November", "Dezember"]
        date_de = f"{int(d)}. {months[int(m)-1]} {y}"
    except Exception:
        date_de = date_iso
    return f'<p class="last-updated"><time datetime="{date_iso}">{label}: {date_de}</time></p>'


def related_links_box(title: str, items: list) -> str:
    """Eine Box mit verwandten internen Links.
    items: list[(href, label, description_optional)]"""
    li_html = ""
    for item in items:
        href, label = item[0], item[1]
        desc = item[2] if len(item) > 2 else None
        desc_html = f'<span class="related-desc">{html_escape(desc)}</span>' if desc else ""
        li_html += f'\n      <li><a href="{href}"><strong>{html_escape(label)}</strong>{desc_html}</a></li>'
    return f'''<aside class="related-links" aria-label="{html_escape(title)}">
  <h3>{html_escape(title)}</h3>
  <ul>{li_html}
  </ul>
</aside>'''


def internal_link_box(href: str, label: str, description: str) -> str:
    """Kompakte Inline-Box-Link für Mid-Page-Kontextverweise."""
    return f'''<a class="internal-link-box" href="{href}">
  <span class="ilb-label">{html_escape(label)}</span>
  <span class="ilb-desc">{html_escape(description)}</span>
  <span class="ilb-arrow" aria-hidden="true">{ICON_ARROW}</span>
</a>'''


def draft_banner() -> str:
    """Sichtbarer Banner oben auf Draft-Seiten — kombiniert mit noindex/nofollow im Head.

    Verhindert, dass ein Draft versehentlich als 'fertiger Artikel' wahrgenommen
    wird, falls jemand die URL findet (Internet-Crawler, Direkt-Eingabe).
    """
    return '''<div role="alert" style="background:#FEF3C7;border-bottom:2px solid #F59E0B;padding:0.75rem 1rem;text-align:center;font-size:0.95rem;font-weight:500;color:#78350F;">
  ⚠️ Dieser Artikel ist ein <strong>Entwurf</strong> und noch nicht final freigegeben. Inhalte können sich noch ändern.
</div>'''


def article_header(eyebrow: str, h1: str, lead: str, breadcrumb_html: str,
                   date_iso: str = None) -> str:
    """Einheitlicher Artikel-/SEO-Seite-Header mit Breadcrumbs.
    date_iso wird intern weitergegeben (für JSON-LD lastmod), aber NICHT
    sichtbar im Artikelkopf gerendert — gemäß Vorgabe F4/D3 des Briefings."""
    eyebrow_html = f'<span class="article-eyebrow">{html_escape(eyebrow)}</span>' if eyebrow else ""
    return f'''<section class="article-header">
  <div class="container-narrow">
    {breadcrumb_html}
    {eyebrow_html}
    <h1>{html_escape(h1)}</h1>
    <p class="lead">{html_escape(lead)}</p>
  </div>
</section>'''


def kurz_erklaert(text_html: str, title: str = "Kurz erklärt") -> str:
    """Hellbox am Seitenanfang — sehr klar, gut für AI-Suche / Featured Snippets."""
    return f'''<div class="summary-box">
  <span class="summary-label">{html_escape(title)}</span>
  {text_html}
</div>'''


def article_jsonld(headline: str, description: str, path: str,
                   date_published: str, date_modified: str = None,
                   image: str = None) -> str:
    """JSON-LD für Article-Schema (Blogartikel + SEO-Unterseiten mit Beitrags-Charakter).

    Author wird auf die /redaktion/-Seite verlinkt (E-E-A-T-Signal). Wir nutzen
    bewusst keine erfundenen Person-Profile, sondern eine echte Redaktions-Seite,
    die transparent darüber informiert, wer hinter den Inhalten steht.
    """
    modified = date_modified or date_published
    img = image or f"{SITE_URL}/assets/favicon.svg"
    headline_clean = headline.replace('"', '\\"')
    description_clean = description.replace('"', '\\"')
    return (
        '{"@context":"https://schema.org","@type":"Article",'
        f'"headline":"{headline_clean}",'
        f'"description":"{description_clean}",'
        f'"image":"{img}",'
        f'"datePublished":"{date_published}",'
        f'"dateModified":"{modified}",'
        '"author":{"@type":"Organization",'
        '"name":"Redaktion strompreis-vergleich.de",'
        f'"url":"{SITE_URL}/redaktion/"}},'
        '"publisher":{"@type":"Organization","name":"strompreis-vergleich.de",'
        f'"url":"{SITE_URL}",'
        f'"logo":{{"@type":"ImageObject","url":"{SITE_URL}/assets/favicon.svg"}}}},'
        f'"mainEntityOfPage":{{"@type":"WebPage","@id":"{SITE_URL}{path}"}},'
        '"isAccessibleForFree":true'
        '}'
    )


def external_source(href: str, label: str) -> str:
    """Externer Verweislink — mit rel=nofollow noopener, target=_blank für seriöse Quellen."""
    return f'<a href="{href}" rel="nofollow noopener" target="_blank">{html_escape(label)}</a>'


def sources_box(items: list) -> str:
    """Quellenbox am Seitenende — items: list[(href, label)]"""
    li_html = "".join(
        f'<li>{external_source(h, l)}</li>'
        for h, l in items
    )
    return f'''<aside class="sources-box" aria-label="Weiterführende Quellen">
  <h3>Weiterführende Informationen</h3>
  <ul>{li_html}</ul>
  <p class="sources-note">Externe Quellen werden in einem neuen Fenster geöffnet. Wir verlinken auf öffentliche Verbraucher- und Behördenstellen, übernehmen aber keine Verantwortung für deren Inhalte.</p>
</aside>'''


def cta_section_full(title: str = "Stromvergleich bei CHECK24",
                     text: str = "Geben Sie Postleitzahl und Jahresverbrauch ein und vergleichen Sie passende Tarife für Ihre Region.",
                     button: str = "Tarife bei CHECK24 prüfen") -> str:
    """Dunkler CTA-Block — wie final_cta(), aber semantisch flexibel mittendrin einsetzbar."""
    return final_cta(title=title, text=text, button=button)


def blog_card(href: str, category: str, title: str, excerpt: str, date_iso: str = None) -> str:
    """Eine einzelne Blog-Vorschau-Karte für den Index.
    date_iso wird ignoriert / nicht gerendert — gemäß Briefing F4/D3."""
    return f'''<a class="blog-card" href="{href}">
  <span class="blog-card-category">{html_escape(category)}</span>
  <h3>{html_escape(title)}</h3>
  <p>{html_escape(excerpt)}</p>
  <span class="blog-card-meta"><span class="blog-card-more">Weiterlesen {ICON_ARROW}</span></span>
</a>'''


def write_page(path: str, content: str):
    """Schreibt HTML-Datei. path ist URL-Pfad ('/', '/faq/' etc.)"""
    if path == "/":
        out = BASE / "index.html"
    else:
        out = BASE / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(content, encoding="utf-8")
    print(f"  ✓ {path} → {out.relative_to(BASE)}")


if __name__ == "__main__":
    pass
