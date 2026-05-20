# Redaktion strompreis-vergleich.de

Zentrales Redaktions-/Author-Profil als Platzhalter.
Dient als Datenquelle für Author-Markup und kann später unter /redaktion/ oder /autor/redaktion/ gerendert werden.

---

## Identifikation

- **Name:** Redaktion strompreis-vergleich.de
- **Rolle:** Inhaltliche Erstellung, Recherche und Pflege aller Ratgeber- und Blogartikel
- **Profil-URL:** https://strompreis-vergleich.de/redaktion/
- **Kontakt:** [E-Mail-Adresse — vor Live-Gang einfügen]

> **Wichtiger Hinweis:** Wir erfinden keine Person. Solange das Portal von einer Person geführt wird, kommuniziert die Redaktions-Seite das transparent. Sobald reale Mitwirkende mit Klarnamen, Foto und LinkedIn-Profil dazukommen, werden sie hier ergänzt.

## Redaktionsprinzipien

1. **Faktenbasis vor Marketing** — sachlich, verständlich, ohne reißerische Sprache.
2. **Quellen statt Meinungen** — bei sachlichen Aussagen wird auf primäre Quellen verwiesen.
3. **Keine erfundenen Daten** — keine Fake-Preise, keine ausgedachten Anbieter-Rankings, keine fingierten Erfahrungsberichte.
4. **Transparenz zum Geschäftsmodell** — Affiliate-Beziehungen werden offen kommuniziert.
5. **Keine Rechtsberatung** — bei rechtlichen Fragen Verweis auf Verbraucherzentralen oder Fachanwält:innen.

## Bevorzugte Quellen

Beim Recherchieren von Fakten greifen wir auf folgende Quellen zurück, in dieser Priorität:

1. **Bundesnetzagentur** — Aufsichtsbehörde Energiemarkt
2. **Verbraucherzentrale** — Verbraucherorganisation der Länder
3. **Umweltbundesamt** — für Ökostrom- und Energiethemen
4. **Gesetze im Internet** — Primärquelle für Gesetzestexte
5. **Finanztip** — gemeinnütziges Verbraucherportal
6. **CHECK24** — als Vergleichspartner für aktuelle Tariflandschaft (nur für strukturelle Marktinformationen, keine konkreten Tarif-Empfehlungen)

## Redaktionsprozess

| Schritt | Verantwortlich | Output |
|---|---|---|
| 1. Recherche | Redaktion | Quellenliste + Notizen |
| 2. Draft | Redaktion (ggf. KI-gestützt) | Markdown-Draft mit `draft: true` |
| 3. Review | Redaktion (zweite Lesung) | Annotierte Version |
| 4. Faktencheck | Redaktion | Quellenbestätigung |
| 5. Freigabe | Redaktion | `draft: false` + Veröffentlichung |
| 6. Wartung | Redaktion | Aktualisierung bei Marktänderungen |

## Verbotene Inhalte

- Erfundene Erfahrungsberichte / Testimonials
- Pauschale Spar-Versprechen ohne Quelle
- Suggestion einer eigenen Tarif-Empfehlung — der Vergleich erfolgt beim Partner
- Erfundene Anbieter-Bewertungen / Rankings
- Automatisches Massen-Publishing ohne Review

## Verwendung in Article-JSON-LD

Auf jeder Artikelseite wird das Author-Markup so gesetzt:

```json
{
  "@type": "Person",
  "name": "Redaktion strompreis-vergleich.de",
  "url": "https://strompreis-vergleich.de/redaktion/"
}
```

bzw. als Organization-Variante, falls eine Person nicht eindeutig zuordenbar ist:

```json
{
  "@type": "Organization",
  "name": "Redaktion strompreis-vergleich.de",
  "url": "https://strompreis-vergleich.de/redaktion/"
}
```

## Was diese Datei NICHT ist

- Kein Lebenslauf einer bestimmten Person
- Keine Veröffentlichung mit erfundenen Daten
- Keine Werbung

Diese Datei ist die einzige zentrale Quelle für Author-/Redaktions-Daten. Wenn sich die Redaktionsstruktur ändert (mehrere Personen, externe Reviewer:innen), wird ausschließlich diese Datei aktualisiert — alle Renderings (Footer, Article-Schema, /redaktion/-Seite) ziehen daraus.
