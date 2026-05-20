# Blog-Post-Template

Standardisierte Markdown-Struktur, in der KI-Drafts ankommen sollen, bevor sie ins Build-System übernommen werden.

---

## Vorderkopf (YAML Front Matter)

```yaml
---
slug: was-ist-arbeitspreis-strom
title: "Was ist der Arbeitspreis beim Strom? | strompreis-vergleich.de"
meta_description: "Der Arbeitspreis ist der variable Teil Ihrer Stromrechnung – pro kWh. So setzt er sich zusammen und so beeinflusst er Ihre Kosten."
h1: "Was ist der Arbeitspreis beim Strom?"
keyword: "was ist arbeitspreis strom"
cluster: "Stromtarif verstehen"
intent: "informational"
article_type: "definition"
internal_links:
  - /arbeitspreis-grundpreis/
  - /stromtarif-verstehen/
  - /stromtarif-vergleich/
external_sources:
  - { name: "Verbraucherzentrale", url: "https://www.verbraucherzentrale.de" }
date_published: "2026-05-15"
date_modified: "2026-05-15"
breadcrumbs:
  - { name: "Start", url: "/" }
  - { name: "Blog", url: "/blog/" }
  - { name: "Was ist der Arbeitspreis beim Strom?", url: null }
---
```

## Body

```markdown
## Kurz erklärt

Der Arbeitspreis ist der Betrag, den Sie pro verbrauchter Kilowattstunde Strom zahlen. Er wird üblicherweise in Cent pro kWh angegeben und macht bei den meisten Haushalten den größten Teil der Stromrechnung aus.

## Einleitung

Wer eine Stromrechnung in der Hand hält, sieht meistens zwei zentrale Posten: den Arbeitspreis und den Grundpreis. In diesem Artikel geht es um den Arbeitspreis: was er ist, wie er sich zusammensetzt und worauf Sie beim Tarifvergleich achten sollten.

## H2: Was ist der Arbeitspreis genau?

Inhalt …

## H2: Woraus setzt sich der Arbeitspreis zusammen?

Inhalt …

## H2: Wie wirkt sich der Arbeitspreis auf die Stromrechnung aus?

Inhalt …

### Beispielrechnung

Aufzählung oder Liste …

## H2: Worauf Sie beim Tarifvergleich achten sollten

Checkliste:
- Punkt 1
- Punkt 2
- Punkt 3

## CTA

> **Stromtarif jetzt einordnen.** Geben Sie bei CHECK24 Postleitzahl und Jahresverbrauch ein, um zu sehen, welche Tarife mit welchem Arbeitspreis in Ihrer Region verfügbar sind.
> [Tarife bei CHECK24 prüfen →]({{CHECK24_LINK}})

## FAQ

**Wie hoch ist der Arbeitspreis im Durchschnitt?**
Antwort …

**Ist ein niedriger Arbeitspreis immer besser?**
Antwort …

(weitere FAQs)

## Weiterführende Themen

- [Arbeitspreis und Grundpreis im Detail](/arbeitspreis-grundpreis/)
- [Stromtarif verstehen — Glossar](/stromtarif-verstehen/)
- [Stromtarif-Vergleich](/stromtarif-vergleich/)

## Quellen

- Verbraucherzentrale — Stromtarife: Was Sie wissen sollten — https://www.verbraucherzentrale.de
- (weitere Quellen)

## Affiliate-Hinweis

Hinweis: Wenn Sie über einen Link auf dieser Website einen Stromvergleich starten oder einen Antrag stellen, können wir eine Provision vom Partner erhalten. Für Sie entstehen dadurch keine zusätzlichen Kosten.

---

*Zuletzt aktualisiert: 15. Mai 2026*
```

## JSON-LD am Ende

Das Build-System fügt `Article`, `BreadcrumbList` und ggf. `FAQPage` JSON-LD automatisch hinzu, basierend auf den Front-Matter-Feldern.

## Wichtig

- Keine konkreten Preise ohne Quellenangabe.
- Keine Anbieter-Listen.
- Keine erfundenen Statistiken.
- Bei jedem Draft gegen `AI_CONTENT_RULES.md` und `scripts/content-review-checklist.md` prüfen.
