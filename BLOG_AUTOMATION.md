# Blog-Automatisierung — Konzept

Ziel: 2–3 SEO-Blogartikel pro Woche, ohne dass die Qualität leidet und ohne dass die Seite Google-Spam riskiert.

## Grundprinzip

**Erste Phase (empfohlen für 3–6 Monate):**
- KI erstellt Drafts auf Basis der Keyword-Queue (`content/blog-keyword-queue.csv`).
- Ein Mensch prüft jeden Artikel inhaltlich anhand der Checkliste (`scripts/content-review-checklist.md`).
- Erst nach Freigabe wird der Artikel ins `/blog/`-Verzeichnis übernommen, die Sitemap aktualisiert und deployed.

**Spätere Phase (wenn Qualität nachweislich stabil ist):**
- Teil-Automation der Veröffentlichung möglich.
- Veröffentlichung weiterhin nur bei erfüllten Qualitätsregeln (siehe `AI_CONTENT_RULES.md`).
- Stichprobenkontrolle durch Menschen bleibt notwendig.

Niemals: Massen-Auto-Publishing von 20 Artikeln pro Tag. Google straft das ab, und die Seite verliert Vertrauen.

---

## Setup A — Static Site + Code-Tool *(empfohlen für dieses Projekt)*

**Stack:** Python-Build (`_build/`) + Markdown/HTML-Drafts + Git + Vercel/Netlify/GitHub Pages.

**Workflow:**
1. Keyword aus `content/blog-keyword-queue.csv` mit Status `planned` aussuchen.
2. Lokal oder per CLI-Skript Claude/OpenAI mit dem Prompt aus `prompts/blog_article_prompt.md` befragen — Output ist Markdown.
3. Mensch liest, korrigiert, prüft Quellen, prüft Affiliate-Hinweis, prüft interne Links.
4. Artikel wird als HTML gebaut (eigene Build-Funktion, analog zu `build_ratgeber.py`) und unter `/blog/<slug>/index.html` abgelegt.
5. `scripts/update-sitemap.py` aktualisiert `sitemap.xml`.
6. Commit & Push → Deploy.
7. Status in der Queue auf `live` setzen.

**Vorteile:**
- Versionskontrolle über Git, jede Änderung nachvollziehbar.
- Keine laufenden CMS-/Plugin-Kosten.
- Schneller Page-Load (statisches HTML).
- Vollkommen in der eigenen Hand.

**Nachteile:**
- Etwas mehr Code-/Deployment-Verständnis nötig.
- Redakteur ohne Git muss eingelernt werden.

---

## Setup B — WordPress + Make/Zapier + Claude/OpenAI

**Stack:** WordPress als CMS + Make.com/Zapier als Workflow-Engine + Anthropic-API/OpenAI-API.

**Workflow:**
1. Keyword-Liste in Google Sheet oder Airtable.
2. Make.com läuft 2–3× pro Woche (Cron) und greift sich das nächste `planned`-Keyword.
3. Make ruft Anthropic-/OpenAI-API mit dem Prompt-Template auf.
4. Make legt das Ergebnis in WordPress als **Draft** an (REST API).
5. Mensch prüft im WordPress-Backend, füllt Featured Image hinzu, klickt veröffentlichen.

**Vorteile:**
- Wenig Code nötig.
- Redaktion kann WordPress-Editor nutzen.
- Rich Media (Bilder, Galerien) einfach.

**Nachteile:**
- Laufende Kosten (WordPress-Hosting + Make.com).
- Plugins erhöhen Angriffsfläche / Wartung.
- Performance schlechter als Static Site.
- Mehr SEO-Pflege nötig (Yoast/Rank Math).

---

## Setup C — Vollautomatische Pipeline

**Stack:** Worker (z. B. GitHub Action) + Primär-KI + Review-KI + automatisches Sitemap-Update.

**Workflow:**
1. Cron startet wöchentlich.
2. Primär-KI erstellt Artikel aus Keyword.
3. Review-KI prüft gegen `AI_CONTENT_RULES.md` und gibt Score.
4. Artikel ab Score ≥ 8/10 → auto-publish; sonst Draft mit Notification an Mensch.
5. Sitemap automatisch aktualisiert, GSC-Submit per API.

**Vorteile:**
- Skalierbar.
- Konstanter Output ohne Engpass.

**Nachteile:**
- Hohes Qualitätsrisiko in den ersten Monaten.
- Bei Fehlern (z. B. erfundene Statistik) sind viele Artikel betroffen, bevor jemand merkt.
- Google-Helpful-Content-Algorithmus kann die ganze Domain abwerten.
- Eignet sich erst nach ≥ 50 manuell geprüften Artikeln, wenn das Prompt-System bewiesen hat, dass es zuverlässig sauber arbeitet.

---

## Empfehlung für strompreis-vergleich.de

**Jetzt:** Setup A.
- Statische Seite ist schon da.
- Build-System (`_build/`) ist bereits etabliert.
- Erste 8 Artikel manuell erstellt und in Git versioniert.
- Erweiterung um neue Artikel ist eine Build-Funktion + ein CSV-Eintrag.

**Nach ~30 manuell geprüften Artikeln und stabiler Traffic-Entwicklung:**
- Übergang zu Setup A mit halbautomatischem Draft-Flow:
  - CLI-Skript ruft Claude an, schreibt Markdown-Draft in `_drafts/<slug>.md`.
  - Mensch reviewt, kopiert nach `_build/blog_articles/<slug>.py` (oder Markdown wenn ein MD-Renderer gebaut wird).
  - Build erzeugt HTML.
- 2–3 Artikel pro Woche realistisch.

**Niemals jetzt:** Setup C ohne menschliche Kontrolle.

---

## Qualitätstor (vor jedem Live-Gang)

Jeder Artikel muss durchlaufen:
1. **Faktencheck** — keine erfundene Statistik, keine konkreten Preise ohne aktuelle Quelle.
2. **Affiliate-Transparenz** — Hinweis sichtbar.
3. **Eigenständiger Mehrwert** — Artikel beantwortet die Suchfrage konkret, nicht generisch.
4. **Interne Links** — 3+ auf passende Hauptseiten/Blogartikel.
5. **Strukturierte Daten** — Article + ggf. FAQPage JSON-LD.
6. **Mobile-Test** — Sichtbar lesbar bei 390px Breite.
7. **Lighthouse-Score** — Performance ≥ 90, Accessibility ≥ 95.

Siehe `scripts/content-review-checklist.md` für die volle Liste.

---

## API-Keys & Sicherheit

- API-Keys **niemals** in Build-Skripten oder Templates hardcoden.
- Stattdessen `.env`-Datei (gitignored) mit:
  ```
  ANTHROPIC_API_KEY=...
  OPENAI_API_KEY=...
  CHECK24_AFFILIATE_URL=#CHECK24_PARTNERLINK_HIER_EINFUEGEN
  ```
- In CI/CD über Secrets/Vault.
- Logging niemals API-Keys ausgeben.

---

## Status-Lifecycle eines Keywords in der Queue

`backlog` → `planned` → `draft` → `review` → `live` / `rejected`

- **backlog** — gesammelt, noch nicht priorisiert.
- **planned** — nächste Welle.
- **draft** — KI-Draft erstellt.
- **review** — Mensch prüft.
- **live** — veröffentlicht, in Sitemap.
- **rejected** — nicht weiterverfolgt (z. B. weil zu dünn, zu juristisch, schlechte Datenlage).
