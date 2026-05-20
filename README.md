# strompreis-vergleich.de — SEO-Ratgeberportal

Statische, deutschsprachige Vergleichs- und Ratgeber-Website mit CHECK24 als Affiliate-Startpartner. Die Site verkauft keinen eigenen Strom — der eigentliche Tarifvergleich erfolgt beim externen Partner.

---

## 1. Struktur

```
stromanbietervergleich/
├── index.html                          Startseite (Hero, Compare-Box, FAQ)
├── _build/                             Python-Build-System (siehe Abschnitt 4)
├── assets/
│   ├── css/styles.css
│   └── js/main.js
│
├── stromanbieter-wechseln/             Hauptseite: Wechselprozess
├── stromtarif-vergleich/               Hauptseite: Tarifkriterien
├── stromkosten-senken/                 Hauptseite: Spartipps
├── oekostrom-vergleich/                Hauptseite: Ökostrom
├── stromanbieter-bei-umzug/            Hauptseite: Umzug
├── stromtarif-verstehen/               Hauptseite: Glossar
├── grundversorgung-wechseln/           SEO-Tiefenseite: Grundversorgung
├── preisgarantie-strom/                SEO-Tiefenseite: Preisgarantie
├── bonus-stromtarif/                   SEO-Tiefenseite: Bonus-Risiken
├── arbeitspreis-grundpreis/            SEO-Tiefenseite: Kostenbestandteile
├── stromverbrauch-kwh/                 SEO-Tiefenseite: Verbrauchsrichtwerte
│
├── blog/                               Blog-Index + 8 Artikel
│   ├── index.html
│   ├── was-ist-arbeitspreis-strom/
│   ├── was-ist-grundpreis-strom/
│   ├── stromverbrauch-1-person/
│   ├── stromverbrauch-2-personen/
│   ├── stromverbrauch-familie/
│   ├── stromtarif-mit-bonus/
│   ├── preisgarantie-stromtarif/
│   └── stromanbieter-wechseln-nach-umzug/
│
├── faq/                                Häufige Fragen
├── ueber-uns/                          Über uns (Platzhalter)
├── impressum/                          Impressum (Platzhalter)
├── datenschutz/                        Datenschutz (Platzhalter)
├── affiliate-hinweis/                  Affiliate-Hinweis (rechtliche Seite)
│
├── content/                            Strategie-Dateien
│   ├── seo-clusters.csv                SEO-Cluster und Pillar-Seiten
│   └── blog-keyword-queue.csv          50+ Keyword-Ideen für Blog-Backlog
├── prompts/
│   └── blog_article_prompt.md          Prompt-Template für KI-Drafts
├── scripts/
│   ├── generate-blog-draft.md          Anleitung Draft-Generierung
│   ├── blog-post-template.md           Markdown-Skelett
│   ├── content-review-checklist.md     Prüfliste vor Veröffentlichung
│   └── update-sitemap.py               Sitemap-Generator
│
├── AI_CONTENT_RULES.md                 Verbindliche Regeln für KI-Inhalte
├── BLOG_AUTOMATION.md                  Drei Setup-Optionen für die Automatisierung
├── sitemap.xml                         26 URLs, automatisch generiert
├── robots.txt
└── README.md                           Diese Datei
```

**26 öffentliche Seiten:** 1 Start + 11 Ratgeber/Tiefenseiten + 1 Blog-Index + 8 Blogartikel + 5 Service-/Rechts-Seiten.

---

## 2. Designsystem (Kurzfassung)

- **Body**: 1.0625rem (17px) Basis, line-height 1.6 — angenehm ab 40+ Jahren.
- **Hero**: „Strom ist teuer genug." (`clamp(2.8rem, 6vw, 5rem)`, `#0A1F3D`, weight 700).
- **Supporting-Text**: `clamp(1.22rem, 2.3vw, 1.55rem)`, weight 500, color `#334155`.
- **Akzente**: `#F5B324` (CTA), `#0F9D58` (Trust).
- **Systemfonts** — keine externen Font-Abhängigkeiten.
- **Sticky-Header** 68px + `scroll-margin-top: 96px` für saubere Anker-Sprünge.
- **Footer**: 5-Spalten-Grid (Brand + Ratgeber + Themen + Portal + Recht).

---

## 3. Technisches SEO

**Strukturierte Daten** auf allen Inhaltsseiten:
- `Organization` + `WebSite` auf der Startseite
- `BreadcrumbList` auf allen Unterseiten und Blogartikeln
- `Article` auf allen Blogartikeln und SEO-Tiefenseiten
- `FAQPage` auf jeder Seite mit sichtbarer FAQ

**Sonstiges:**
- Canonical URLs auf jeder Seite
- `<meta name="robots" content="index,follow">` (Default)
- Open-Graph + Twitter-Cards
- `lastmod` in `sitemap.xml` aus Dateimtime
- `rel="nofollow sponsored noopener"` auf allen CHECK24-Links

---

## 4. Build-System

Alle Seiten werden aus Python-Skripten in `_build/` generiert. Header, Footer, Navigation, Affiliate-Hinweis und JSON-LD bleiben so über alle Seiten konsistent.

| Skript | Inhalt |
|---|---|
| `_build/templates.py` | Konstanten, Helpers, Header/Footer-Renderer |
| `_build/build_main.py` | Startseite + Hauptseiten Wechseln, Vergleich |
| `_build/build_ratgeber.py` | Kosten senken, Ökostrom, Umzug |
| `_build/build_faq_glossar.py` | FAQ und Stromtarif verstehen |
| `_build/build_legal.py` | Über uns, Impressum, Datenschutz, Affiliate-Hinweis |
| `_build/build_seo_pages.py` | 5 SEO-Tiefenseiten |
| `_build/build_blog.py` | Blog-Index + 8 Blogartikel |

**Alle Seiten neu bauen:**

```bash
cd stromanbietervergleich
python3 _build/build_main.py
python3 _build/build_ratgeber.py
python3 _build/build_faq_glossar.py
python3 _build/build_legal.py
python3 _build/build_seo_pages.py
python3 _build/build_blog.py
python3 scripts/update-sitemap.py
```

**Lokal testen:**

```bash
cd stromanbietervergleich
python3 -m http.server 8000
# Öffnen: http://localhost:8000
```

---

## 5. CHECK24-Affiliate-Link einbauen

In `_build/templates.py` ist der Platzhalter zentral als Konstante:
```python
CHECK24_LINK = "#CHECK24_PARTNERLINK_HIER_EINFUEGEN"
```

Diesen Wert mit dem echten Partner-Link ersetzen, dann alle Build-Skripte einmal laufen lassen — alle Buttons auf allen Seiten ziehen den Link automatisch.

---

## 6. Blog-Automatisierung (Kurzfassung)

Siehe `BLOG_AUTOMATION.md` und `AI_CONTENT_RULES.md` für Details.

**Empfohlener Workflow für 2–3 Artikel pro Woche:**
1. Keyword aus `content/blog-keyword-queue.csv` mit Status `planned` aussuchen.
2. KI-Draft mit dem Prompt aus `prompts/blog_article_prompt.md` generieren.
3. Mensch prüft anhand `scripts/content-review-checklist.md`.
4. Neue Build-Funktion in `_build/build_blog.py` ergänzen, analog zu den 8 vorhandenen.
5. `python3 scripts/update-sitemap.py` ausführen.
6. Deployen (Git push → Vercel/Netlify).

**Wichtig:** Niemals Massen-Auto-Publishing ohne menschliche Prüfung. Lieber 2–3 gute Artikel pro Woche als 30 schwache.

---

## 7. Was vor Go-Live noch zu tun ist

1. **CHECK24-Affiliate-Link** in `templates.py` einsetzen.
2. **Impressum**: echte Daten (Name, Adresse, Kontakt, ggf. USt-ID) einsetzen.
3. **Datenschutz**: juristisch prüfen lassen vor Veröffentlichung.
4. **Affiliate-Hinweis-Provisions-Text**: prüfen, ob der dedizierten Seite (`/affiliate-hinweis/`) genügt oder ob ein zusätzlicher Inline-Hinweis nötig ist (siehe UWG/Wettbewerbszentrale-Empfehlungen).
5. **Domain auf Hosting bringen** (Vercel/Netlify/eigener Server).
6. **Google Search Console** einrichten + Sitemap einreichen.
7. **Backlinks** aufbauen (natürliche Erwähnungen, keine aggressive Linkpyramide).
