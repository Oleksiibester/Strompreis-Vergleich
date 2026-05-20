# AI-Content-Regeln

Diese Regeln gelten verbindlich für jeden KI-generierten oder KI-gestützten Artikel auf strompreis-vergleich.de. Ohne Erfüllung **keine Veröffentlichung**.

---

## A. Inhaltliche Pflichten

1. **Nutzerfrage klar beantworten.** Der Artikel muss die Suchintention des Keywords präzise treffen. Wenn jemand „stromverbrauch 1 person" sucht, will er eine Zahl mit Einordnung — nicht einen Allgemeintext über Strom.

2. **Eigenständiger Mehrwert.** Der Artikel muss mehr bieten als die ersten drei Google-Ergebnisse. Mindestens einer der folgenden Punkte:
   - klarere Erklärung
   - hilfreiche Checkliste
   - konkrete nächste Schritte
   - bessere Strukturierung
   - aktuellere Quellenlage

3. **Keine erfundenen Preise.** Konkrete Strompreise nur mit Quelle und Datum. Beispiel: „Laut Bundesnetzagentur lag der durchschnittliche Strompreis im Q2 2024 bei … (Quelle: bundesnetzagentur.de, Stand: …)". Ohne Quelle: nie konkrete Cent-/Euro-Zahlen.

4. **Keine erfundenen Rankings.** Keine „Top 10 Stromanbieter 2025"-Listen ohne nachvollziehbare Methodik. Keine pauschalen „bester Anbieter"-Aussagen.

5. **Keine garantierten Einsparungen.** Niemals „Sie sparen X Euro im Jahr" als Versprechen formulieren. Erlaubt: „Ein Tarifvergleich kann zeigen, ob ein günstigerer Tarif verfügbar ist."

6. **Keine Fake-Bewertungen.** Keine erfundenen Kundenstimmen, keine fiktiven Testimonials, keine erfundenen Sterne.

7. **Keine Fake-Zitate.** Keine erfundenen Aussagen von Personen oder Institutionen.

8. **Keine juristische Beratung.** Allgemeine Hinweise auf gesetzliche Rahmenbedingungen ja, aber jede Aussage muss klar als orientierender Hinweis erkennbar sein („In den meisten Fällen…", „Üblicherweise gilt…"). Bei Detailfragen Verweis auf Verbraucherzentrale oder Rechtsberatung.

9. **Keine reine Textmasse.** Wenn die Suchfrage in 3 Absätzen klar beantwortet ist, sollen es 3 Absätze sein — keine 10. Lieber ein hilfreicher kurzer Artikel als ein aufgeblähter.

10. **Keine fast identischen Seiten.** Verschiedene Keywords dürfen nicht mit fast gleichem Text bedient werden. Cannibalisation ist ein Ranking-Killer.

---

## B. Transparenz & Recht

11. **Affiliate-Hinweis sichtbar.** Pflicht-Block auf jeder Seite mit CHECK24-CTA. Wortlaut:
    > „Hinweis: Wenn Sie über einen Link auf dieser Website einen Stromvergleich starten oder einen Antrag stellen, können wir eine Provision vom Partner erhalten. Für Sie entstehen dadurch keine zusätzlichen Kosten."

12. **CHECK24-CTAs transparent.** Der CTA-Text macht klar, dass extern weitergegangen wird (z. B. „Tarife bei CHECK24 prüfen"). Kein irreführendes „Hier vergleichen", wenn der Vergleich woanders stattfindet.

13. **Keine falsche Unabhängigkeit.** Niemals „völlig unabhängiger Vergleich" o. ä., solange Affiliate-Provisionen fließen. Erlaubt: „Transparenter Ratgeber mit Partnervergleich".

14. **Affiliate-Links korrekt markiert.** HTML-Attribute `rel="nofollow sponsored noopener"` und `target="_blank"`.

---

## C. SEO & Struktur

15. **SEO-Title.** Max. 60 Zeichen, Keyword vorne, klar verständlich.

16. **Meta-Description.** Max. 160 Zeichen, Nutzen statt Keyword-Stuffing.

17. **Genau eine H1.** Enthält das Haupt-Keyword oder eine Variante.

18. **Strukturierte Daten.**
   - Hauptseiten: `BreadcrumbList` + `WebPage` (oder `Article`).
   - Blogartikel: `BreadcrumbList` + `Article`.
   - FAQPage NUR wenn FAQ sichtbar auf der Seite. Niemals versteckte FAQs nur fürs Schema.

19. **Canonical-Tag.** Jede Seite hat eine eindeutige Canonical-URL.

20. **Interne Links.** Mindestens 3 pro Artikel auf passende Hauptseiten oder verwandte Blogartikel.

21. **Externe Quellen.** Wo fachliche Aussagen gemacht werden, mit seriöser Quelle hinterlegen (Verbraucherzentrale, Bundesnetzagentur, Finanztip, Stiftung Warentest, Umweltbundesamt). Nicht zu viele — Qualität über Quantität.

22. **„Zuletzt aktualisiert"-Datum sichtbar.** Pflicht. Wird automatisch beim Build gesetzt.

---

## D. Tonalität & Sprache

23. **Einfach, ruhig, vertrauenswürdig.** Keine Werbesprache, keine Ausrufezeichen-Stakkato, kein „JETZT SOFORT". Zielgruppe ist 35–65, oft unter Zeitdruck nach einer Stromrechnung — sie wollen klare Antworten, nicht Marketing.

24. **Du-Form vermeiden.** Standard ist die Sie-Form (passt zu Zielgruppe und seriösem Ton). Konsistent über die ganze Seite.

25. **Keine Panikmache.** Keine Formulierungen wie „Wer jetzt nicht wechselt, verschenkt hunderte Euro". Erlaubt: „Wer den eigenen Tarif kennt, kann besser einordnen, ob ein Wechsel sinnvoll ist."

26. **Keine Kraftausdrücke, keine Buzzwords.** Kein „revolutionär", „bahnbrechend", „mega".

27. **Kurze Absätze.** Maximal 4–5 Zeilen.

28. **Aufzählungen statt Textwände** für mehr als 3 zusammengehörige Punkte.

---

## E. Bilder & Media

29. **Keine erfundenen Bilder von Personen.** Keine Stock-Photos mit suggerierten „Kunden" oder „Team-Mitgliedern" ohne echte Verbindung.

30. **Alt-Text Pflicht.** Bilder ohne Alt-Text sind nicht erlaubt.

---

## F. Veröffentlichung

31. **Drei-Augen-Prinzip in der Anfangsphase.**
    - KI erstellt Draft.
    - Redaktion liest und korrigiert.
    - Zweite Person macht abschließenden Sanity-Check (Quellen, Affiliate-Hinweis, Links).

32. **Niemals automatische Massenveröffentlichung** in den ersten 6 Monaten.

33. **Maximal 3 Artikel/Woche.**

---

## G. Sanktionen bei Verstoß

Wenn ein veröffentlichter Artikel einen der Pflichtpunkte verletzt:
- Sofort offline nehmen oder mit `noindex` versehen.
- Ursache prüfen (Prompt, Reviewer, Quelle?).
- Prompt-Template entsprechend härten.
- Vergleichbar problematische frühere Artikel re-reviewen.

---

## Verbindlichkeit

Diese Regeln gelten verbindlich. Sie sind nicht „Empfehlung" — sie sind die Voraussetzung, damit die Seite langfristig in Google rankt und keine rechtlichen oder reputativen Probleme entstehen.
