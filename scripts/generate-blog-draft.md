# generate-blog-draft.md

Konzept-Datei: Wie aus einem Keyword in `content/blog-keyword-queue.csv` ein Blog-Draft entsteht.

## Manueller Flow (Phase 1)

1. Datei `content/blog-keyword-queue.csv` öffnen.
2. Zeile mit `status=planned` auswählen.
3. Daten extrahieren: `keyword`, `cluster`, `intent`, `article_type`, `internal_links`.
4. Inhalt von `prompts/blog_article_prompt.md` als System+User-Prompt an Claude/OpenAI senden.
5. Variablen ersetzen.
6. Output (Markdown) als Datei in `_drafts/<slug>.md` ablegen.
7. Status in CSV auf `draft` setzen.
8. Review per `scripts/content-review-checklist.md`.
9. Nach Freigabe: HTML bauen (analog zu bestehenden Build-Funktionen unter `_build/`), nach `/blog/<slug>/index.html` deployen.
10. `scripts/update-sitemap.py` ausführen.
11. Status auf `live` setzen.

## CLI-Kurzfassung (manuell zu implementieren)

```bash
# Beispiel (nicht ausgeführt, nur Skizze):
python scripts/draft-from-keyword.py --id 6
# → liest Keyword Nr. 6 aus blog-keyword-queue.csv
# → ruft Anthropic-API mit prompts/blog_article_prompt.md
# → schreibt nach _drafts/stromtarif-mit-bonus.md
# → setzt Status in CSV auf "draft"
```

## API-Keys

Niemals committen. Lokal in `.env`:

```
ANTHROPIC_API_KEY=sk-...
OPENAI_API_KEY=sk-...
CHECK24_AFFILIATE_URL=#CHECK24_PARTNERLINK_HIER_EINFUEGEN
```

`.env` muss in `.gitignore` stehen.

## Wichtige Hinweise

- KI-Outputs immer manuell prüfen, bevor sie das Build-System erreichen.
- Statistiken und Preise gegenchecken — KIs halluzinieren regelmäßig.
- Bei wiederholten Halluzinationen: Prompt härten, nicht den Artikel verteidigen.
- Niemals mehr als 3 Artikel pro Woche live, solange keine stabile Qualität bewiesen ist.
