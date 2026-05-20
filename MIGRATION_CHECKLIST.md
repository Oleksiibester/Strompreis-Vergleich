# Migration-Checkliste: stromanbietervergleich.com → strompreis-vergleich.de

## Übersicht

| Punkt | Stand |
|---|---|
| **Alte Domain** | `stromanbietervergleich.com` |
| **Neue Domain** | `strompreis-vergleich.de` |
| **Migrations-Datum** | 18. Mai 2026 |
| **War alte Domain bereits öffentlich live?** | siehe Abschnitt 7 |

## 1. Was technisch geändert wurde

### Build-System (`_build/`)

| Datei | Anzahl Vorkommen | Inhalt |
|---|---|---|
| `templates.py` | 9 | `SITE_URL`-Konstante, OG-Site-Name, Organization+WebSite-JSON-LD, Header-Brand-Text, Footer-Brand-Text, Footer-Copyright, Article-JSON-LD-Publisher und -Author-URL, aria-label am Logo |
| `build_legal.py` | 15 | Impressum, Datenschutz, Über-uns, Affiliate-Hinweis, Redaktionsseite (Mehrfach-Erwähnungen im Fließtext) |
| `build_main.py` | 2 | Startseiten-FAQ-Antworten, Hero-Disclaimer |
| `build_faq_glossar.py` | 1 | FAQ-Inhalte |

### Strategie- und Content-Dateien

| Datei | Anzahl Vorkommen |
|---|---|
| `content/seo-clusters.csv` | 2 (Brand-Keywords im Portal-Trust-Cluster) |
| `prompts/blog_article_prompt.md` | 2 |
| `scripts/blog-post-template.md` | 1 |
| `scripts/update-sitemap.py` | 1 (`SITE_URL`-Konstante) |
| `AI_CONTENT_RULES.md` | 1 |
| `BLOG_AUTOMATION.md` | 1 |
| `README.md` | 1 |

### Technische Konfiguration

| Datei | Anpassung |
|---|---|
| `robots.txt` | `Sitemap`-Direktive von `https://stromanbietervergleich.com/sitemap.xml` auf `https://strompreis-vergleich.de/sitemap.xml` |
| `sitemap.xml` | wird beim nächsten `python3 scripts/update-sitemap.py` automatisch auf neue Domain regeneriert |

**Insgesamt: 36 Vorkommen in 11 Quell-Dateien geändert.**

## 2. Wie die Canonicals umgestellt wurden

Alle Canonical-URLs werden in `_build/templates.py` zentral über die Konstante `SITE_URL` generiert. Die Änderung war eine einzige Zeile:

```python
SITE_URL = "https://strompreis-vergleich.de"   # vorher: https://stromanbietervergleich.com
```

Nach einem Build der Skripte sind automatisch alle 27 Seiten mit korrekten neuen Canonicals versorgt — keine manuellen Anpassungen pro Seite nötig.

## 3. Sitemap-URLs

`scripts/update-sitemap.py` zieht die `SITE_URL` aus seiner eigenen Konstante. Die wurde mitgeändert. Nach Lauf des Skripts enthält `sitemap.xml` 27 URLs, alle mit `https://strompreis-vergleich.de/...`-Präfix.

## 4. Interne Links

Interne Links innerhalb der Site sind durchgehend als **relative Pfade** geschrieben (`/blog/`, `/faq/`, `/redaktion/` etc.) — also unabhängig vom Domain-Namen. **Keine Änderung nötig.**

Ausnahme: Article-JSON-LD und Breadcrumb-JSON-LD enthalten vollqualifizierte URLs. Die werden über `SITE_URL` generiert und stimmen damit nach dem Build automatisch.

## 5. JSON-LD-Schemas

Alle vier Schema-Typen wurden auf die neue Domain umgestellt:

- **Organization** (Startseite): `name` und `url` zeigen auf `strompreis-vergleich.de`
- **WebSite** (Startseite): identisch
- **BreadcrumbList** (alle Unterseiten): `item`-URLs mit neuem Präfix
- **Article** (Blogposts + SEO-Tiefenseiten): `mainEntityOfPage.@id`, `author.url`, `publisher.name`, `publisher.url`
- **FAQPage** (Seiten mit sichtbarer FAQ): kein URL-Bezug — keine Änderung nötig

## 6. Open-Graph- und Social-Metadaten

| Tag | Stand |
|---|---|
| `og:type` | gesetzt (`website` resp. `article`) |
| `og:title` | individuell je Seite |
| `og:description` | individuell je Seite |
| `og:url` | über `SITE_URL` korrekt umgestellt |
| `og:site_name` | umgestellt auf `strompreis-vergleich.de` |
| `og:locale` | gesetzt (`de_DE`) |
| `og:image` | ⚠️ aktuell Fallback auf `/assets/favicon.svg` — Custom-OG-Image empfohlen (siehe `SOCIAL_MEDIA_PLAN.md` Abschnitt 7) |
| `twitter:card` | gesetzt (`summary_large_image`) |

## 7. 301-Weiterleitungen — falls die alte Domain bereits live war

**Aktuelle Situation:** Die Site wurde unter `success-sandy-theta.vercel.app` deployed (laut Audit). Die Domain `stromanbietervergleich.com` war noch nicht angebunden und Google kannte die Site noch nicht (keine Search Console eingerichtet, keine Backlinks).

**Konsequenz:** Es sind **keine 301-Weiterleitungen erforderlich**, weil keine SEO-Equity an die alte Domain gebunden ist.

**Falls die alte Domain doch schon angemeldet war:**

1. Beim Domain-Registrar oder via Vercel-DNS eine 301-Weiterleitung von `stromanbietervergleich.com` auf `strompreis-vergleich.de` einrichten.
2. Pfad-Pfad-Mapping ist trivial — alle URLs bleiben identisch (nur Domain-Wechsel), also reicht ein Wildcard:
   ```
   https://stromanbietervergleich.com/*   →  https://strompreis-vergleich.de/*
   ```
3. In Google Search Console: „Adressänderung" über die Property-Einstellungen anstoßen.
4. Bei Vercel die alte Domain noch 6–12 Monate parallel laufen lassen, damit die Weiterleitung greifen kann.

## 8. Vercel-Anpassungen nach Migration

1. **Vercel-Projekt:** existierendes Projekt kann erhalten bleiben — nur die Domain wechselt.
2. **Domains-Setting:** in Vercel das alte `stromanbietervergleich.com` entfernen (falls dort hinterlegt), `strompreis-vergleich.de` als neue Custom-Domain anhängen.
3. **DNS:** beim Registrar von `strompreis-vergleich.de` einen A-Record auf Vercels IP und ein CNAME für `www` einrichten — die genauen Werte zeigt Vercel beim Hinzufügen der Domain.
4. **`vercel.json`:** schützt die `*.vercel.app`-Preview-URL bereits durch `X-Robots-Tag: noindex`. Bleibt unverändert nutzbar.

## 9. Was nach der Migration manuell geprüft werden sollte

1. **Build laufen lassen:** `python3 _build/build_*.py && python3 scripts/update-sitemap.py` — neue HTMLs werden mit neuer Domain in Canonicals/JSON-LD generiert.
2. **Stichproben:** auf 3 Seiten den Quelltext öffnen und prüfen, dass `<link rel="canonical">` und `og:url` die neue Domain enthalten.
3. **Sitemap testen:** im Browser `sitemap.xml` öffnen — alle URLs sollten `https://strompreis-vergleich.de/...` zeigen.
4. **robots.txt:** Sitemap-Direktive zeigt jetzt auf die neue Domain.
5. **Google Rich Results Test** auf 1–2 Seiten — JSON-LD-Validierung.
6. **Suche im Quellcode** auf der finalen Site nach `stromanbietervergleich` — sollte nirgendwo mehr auftauchen außer in lokalen Build-Pfaden (irrelevant für die ausgelieferte Site).

## 10. Was offen bleibt

- **CHECK24-Affiliate-Partnerlink** noch Platzhalter `#CHECK24_PARTNERLINK_HIER_EINFUEGEN`
- **Impressum-Pflichtangaben** (Name, Adresse, Kontakt) als Platzhalter — vor Live-Gang ausfüllen
- **Datenschutzerklärung** vor Veröffentlichung juristisch prüfen lassen
- **OG-Image** als Custom-1200x630-Grafik erstellen
- **Search Console**-Einrichtung für die neue Domain
