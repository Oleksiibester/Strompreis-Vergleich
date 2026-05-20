"""Blog-System: /blog/ Index + 8 Blogartikel.

Jeder Artikel folgt demselben Schema:
- SEO-Title, Meta-Description, Canonical, OG-Tags
- Breadcrumbs (sichtbar + JSON-LD)
- Article-Header mit Datum
- Kurz-erklärt-Box
- Hauptinhalt mit H2/H3, Aufzählungen, optionalem Inline-CTA
- FAQ-Sektion (4-8 Fragen) + FAQPage JSON-LD
- Related-Links-Box (3-5 verwandte interne Links)
- Affiliate-Hinweis
- Final-CTA zu CHECK24
"""
import sys
sys.path.insert(0, '/home/claude/stromanbietervergleich/_build')
from templates import *

# Einheitliches Datum für alle initial veröffentlichten Artikel.
TODAY = "2026-05-17"

# Kategorien des Blogs (für Navigation und Schema)
BLOG_CATEGORIES = [
    ("stromtarife-verstehen", "Stromtarife verstehen"),
    ("anbieterwechsel", "Anbieterwechsel"),
    ("stromkosten-sparen", "Stromkosten sparen"),
    ("umzug-grundversorgung", "Umzug & Grundversorgung"),
    ("oekostrom", "Ökostrom"),
    ("markt-verbraucherhinweise", "Markt & Verbraucherhinweise"),
]


# =============================================================================
# BLOG-INDEX
# =============================================================================
def build_blog_index(posts: list):
    """Listenseite mit allen Blogartikeln als Cards.

    posts: list[dict] mit slug, title, excerpt, category, date.
    """
    path = "/blog/"
    breadcrumb_items = [("Start", "/"), ("Blog", path)]
    breadcrumb_html, breadcrumb_jsonld = render_breadcrumb(breadcrumb_items)

    head = render_head(
        title="Blog — Ratgeber zu Strom, Tarifen und Anbieterwechsel",
        description="Verständliche Ratgeberartikel zu Stromtarifen, Anbieterwechsel, Verbrauchsrichtwerten und Verbraucherhinweisen. Kostenlos und transparent.",
        path=path,
        extra_jsonld=[breadcrumb_jsonld],
    )

    cards_html = ""
    for p in posts:
        cards_html += f'''
    <a class="blog-card" href="/blog/{p['slug']}/">
      <span class="blog-card-category">{html_escape(p['category_label'])}</span>
      <h3>{html_escape(p['title'])}</h3>
      <p>{html_escape(p['excerpt'])}</p>
      <div class="blog-card-meta">
        <time class="blog-card-date" datetime="{p['date']}">{_format_date_de(p['date'])}</time>
        <span class="blog-card-more">Weiterlesen {ICON_ARROW}</span>
      </div>
    </a>'''

    body = f"""<body>
{render_header(path)}
<main id="main">

  <section class="article-header">
    <div class="container-narrow">
      {breadcrumb_html}
      <span class="article-eyebrow">Blog</span>
      <h1>Ratgeber-Blog rund um Strom</h1>
      <p class="lead">Verständliche Artikel zu Stromtarifen, Anbieterwechsel, Verbrauch und Verbraucherhinweisen. Wir erklären Fachbegriffe, geben Orientierung — und verzichten auf erfundene Preise, Fake-Rankings oder Werbeversprechen.</p>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="blog-index-grid">{cards_html}
      </div>
    </div>
  </section>

  {final_cta(
      title="Tarife direkt vergleichen?",
      text="Wenn Sie bereits wissen, was Sie wissen wollten: Über unseren Partner CHECK24 können Sie passende Tarife für Ihre Region prüfen.",
      button="Tarife bei CHECK24 prüfen"
  )}

</main>
{render_footer()}"""

    write_page(path, head + body)


def _format_date_de(date_iso: str) -> str:
    """2026-05-17 → 17. Mai 2026"""
    months = ["Januar", "Februar", "März", "April", "Mai", "Juni",
              "Juli", "August", "September", "Oktober", "November", "Dezember"]
    try:
        y, m, d = date_iso.split("-")
        return f"{int(d)}. {months[int(m)-1]} {y}"
    except Exception:
        return date_iso


# =============================================================================
# BLOG-POST-RENDERER (generisch — für alle 8 Artikel)
# =============================================================================
def render_blog_post(*, slug: str, category_label: str, h1: str, seo_title: str,
                     description: str, lead: str, summary_html: str,
                     body_html: str, faq_pairs: list, related: list,
                     date_published: str = TODAY, date_modified: str = TODAY,
                     draft: bool = False):
    """Rendert einen einzelnen Blogartikel.

    related: list[(href, label, description)] für die RelatedLinks-Box.
    draft=True: setzt noindex,nofollow im Head, zeigt einen Draft-Banner oben
    und sorgt (über das update-sitemap-Skript) dafür, dass die Seite NICHT
    in der Sitemap und NICHT im Blog-Index erscheint.
    """
    path = f"/blog/{slug}/"
    breadcrumb_items = [("Start", "/"), ("Blog", "/blog/"), (h1, path)]
    breadcrumb_html, breadcrumb_jsonld = render_breadcrumb(breadcrumb_items)
    faq_ld = render_faq_jsonld(faq_pairs)
    # Für Drafts kein Article-JSON-LD (würde fälschlich Publikation suggerieren)
    extra_ld = [breadcrumb_jsonld, faq_ld]
    if not draft:
        article_ld = article_jsonld(
            headline=h1,
            description=description,
            path=path,
            date_published=date_published,
            date_modified=date_modified,
        )
        extra_ld.append(article_ld)

    head = render_head(
        title=seo_title,
        description=description,
        path=path,
        extra_jsonld=extra_ld,
        noindex=draft,
    )

    banner = draft_banner() if draft else ""

    body = f"""<body>
{banner}
{render_header(path)}
<main id="main">

  {article_header(eyebrow=category_label, h1=h1, lead=lead, breadcrumb_html=breadcrumb_html, date_iso=date_modified)}

  <section class="article-body">
    <div class="container-narrow">
      {kurz_erklaert(summary_html)}

      {body_html}

      {AFFILIATE_NOTICE_INLINE}

      {related_links_box("Verwandte Themen", related)}

      {render_faq_section(faq_pairs, "Häufige Fragen zum Thema")}
    </div>
  </section>

  {final_cta(
      title="Passende Tarife direkt prüfen",
      text="Geben Sie bei unserem Partner CHECK24 Postleitzahl und Jahresverbrauch ein, um passende Stromtarife für Ihre Region zu sehen.",
      button="Tarife bei CHECK24 prüfen"
  )}

</main>
{render_footer()}"""

    write_page(path, head + body)


# =============================================================================
# 8 BLOGARTIKEL
# =============================================================================

# ----- Helper: häufig wiederholter Inline-CTA -----
def _inline_cta(title: str, text: str, button: str = "Tarife bei CHECK24 prüfen") -> str:
    return cta_inline(title=title, text=text, button=button)


# 1. /blog/was-ist-arbeitspreis-strom/
def build_post_arbeitspreis():
    body = f"""<h2>Arbeitspreis: Die Kosten pro Kilowattstunde</h2>
<p>Der <strong>Arbeitspreis</strong> ist der Betrag, den Sie pro verbrauchter Kilowattstunde (kWh) Strom zahlen. Er wird üblicherweise in Cent pro kWh angegeben — etwa „32,5 Cent/kWh“. Wenn Sie also 2.500 kWh im Jahr verbrauchen und der Arbeitspreis bei 32,5 ct/kWh liegt, ergeben sich daraus 2.500 × 0,325 € = 812,50 € verbrauchsabhängige Kosten.</p>
<p>Der Arbeitspreis ist neben dem Grundpreis der zweite große Bestandteil Ihrer Stromrechnung. Anders als der Grundpreis ist er <strong>direkt an Ihren Verbrauch gekoppelt</strong>: Wer mehr verbraucht, zahlt mehr.</p>

<h2>Was steckt im Arbeitspreis drin?</h2>
<p>Der Arbeitspreis setzt sich aus mehreren Bestandteilen zusammen, die alle gemeinsam in den Cent-pro-kWh-Wert einfließen:</p>
<ul>
  <li><strong>Beschaffung und Vertrieb</strong> — Was der Anbieter selbst für den Strom zahlt.</li>
  <li><strong>Netzentgelte</strong> — Kosten für den Stromtransport über die Netze.</li>
  <li><strong>Konzessionsabgabe</strong> — Gebühr für die Nutzung öffentlicher Wege.</li>
  <li><strong>Steuern und Umlagen</strong> — Stromsteuer, KWK-Umlage, Offshore-Netzumlage, §19-Umlage.</li>
  <li><strong>Mehrwertsteuer</strong> — auf den gesamten Betrag.</li>
</ul>
<p>Die genaue Zusammensetzung kann sich von Jahr zu Jahr ändern. Die <a href="https://www.bundesnetzagentur.de/" target="_blank" rel="noopener nofollow">Bundesnetzagentur</a> veröffentlicht regelmäßig aktuelle Übersichten zur Strompreiszusammensetzung.</p>

<h2>Warum der Arbeitspreis bei hohem Verbrauch entscheidend ist</h2>
<p>Je mehr Strom Sie verbrauchen, desto stärker fällt der Arbeitspreis ins Gewicht. Ein Singlehaushalt mit 1.500 kWh Jahresverbrauch zahlt für 1 Cent Differenz im Arbeitspreis nur 15 € im Jahr. Eine vierköpfige Familie mit 4.500 kWh zahlt für denselben Cent schon 45 € — pro Cent Unterschied.</p>
<p>Wer den Stromverbrauch nicht kennt, kann sich an Richtwerten orientieren: ungefähr 1.500 kWh (1 Person), 2.500 kWh (2 Personen), 3.500 kWh (3 Personen), 4.500 kWh (4 Personen). Genaue Angaben finden Sie auf Ihrer letzten Stromabrechnung.</p>

{_inline_cta("Eigenen Arbeitspreis einordnen?",
             "Bei CHECK24 sehen Sie aktuelle Arbeitspreise für Ihre Postleitzahl. Mit Verbrauch und PLZ erhalten Sie konkrete Tarife.",
             "Tarife bei CHECK24 prüfen")}

<h2>Arbeitspreis und Grundpreis zusammen rechnen</h2>
<p>Den Arbeitspreis allein zu vergleichen reicht nicht. Der <strong>Grundpreis</strong> (fester monatlicher oder jährlicher Betrag, unabhängig vom Verbrauch) gehört zwingend dazu. Erst die <strong>Summe aus beiden</strong> ergibt die tatsächlichen Jahreskosten.</p>
<p>Ein Tarif mit sehr niedrigem Arbeitspreis kann durch einen hohen Grundpreis teurer sein als ein Tarif mit moderatem Arbeitspreis und niedrigem Grundpreis — besonders bei geringem Verbrauch.</p>

<h2>Was Sie beim Tarifvergleich konkret prüfen sollten</h2>
<ul>
  <li><strong>Arbeitspreis aktuell und nach Bonusjahr</strong> — viele Tarife haben im ersten Jahr einen Bonus, ab Jahr 2 gilt der reguläre Preis.</li>
  <li><strong>Preisgarantie auf den Arbeitspreis</strong> — manche Garantien decken nur Teile des Arbeitspreises ab.</li>
  <li><strong>Brutto- oder Netto-Angabe</strong> — Verbraucherpreise sind in Deutschland brutto, also inkl. Mehrwertsteuer.</li>
</ul>

<h2>Häufige Missverständnisse</h2>
<p><strong>„Der Arbeitspreis ist der einzige wichtige Preis.“</strong> — Falsch. Ohne Grundpreis-Vergleich entstehen schnell Fehleinschätzungen.</p>
<p><strong>„Niedriger Arbeitspreis = günstiger Tarif.“</strong> — Nicht zwingend. Wichtiger ist der effektive Jahrespreis nach Bonus und im Folgejahr.</p>
<p><strong>„Der Arbeitspreis ändert sich nie.“</strong> — Doch. Steuern, Umlagen und Netzentgelte werden jährlich angepasst. Eine Preisgarantie schützt nur für die vereinbarte Laufzeit.</p>
"""

    faq_pairs = [
        ("Wie hoch ist der durchschnittliche Arbeitspreis?",
         "<p>Der durchschnittliche Arbeitspreis schwankt je nach Marktlage, Region und Anbieter und ändert sich regelmäßig. Aktuelle Durchschnittswerte veröffentlicht die Bundesnetzagentur. Konkrete Tarife für Ihre Postleitzahl sehen Sie nur in einem Vergleich.</p>"),
        ("Was ist der Unterschied zwischen Arbeitspreis und Grundpreis?",
         "<p>Der Arbeitspreis hängt von Ihrem Verbrauch ab (Cent pro kWh). Der Grundpreis ist ein fester monatlicher oder jährlicher Betrag, der unabhängig vom Verbrauch anfällt — vergleichbar mit einer Grundgebühr.</p>"),
        ("Kann der Arbeitspreis während der Vertragslaufzeit steigen?",
         "<p>Ja, wenn keine umfassende Preisgarantie vereinbart wurde. Steuern, Abgaben und Netzentgelte ändern sich regelmäßig. Eine Preisgarantie schützt vor Erhöhungen — der Umfang hängt aber vom Tarif ab. Eine eingeschränkte Preisgarantie deckt zum Beispiel nur die Beschaffungskosten ab.</p>"),
        ("Wo finde ich den Arbeitspreis meines aktuellen Tarifs?",
         "<p>Auf Ihrer letzten Stromabrechnung oder in den Vertragsunterlagen. Er ist meist unter „Energiepreis“ oder „Verbrauchskosten“ aufgeführt und in Cent/kWh angegeben.</p>"),
        ("Ist Ökostrom beim Arbeitspreis immer teurer?",
         "<p>Nicht zwangsläufig. Es gibt günstige Ökostromtarife — vor allem dann, wenn der Anbieter Zertifikate aus dem Ausland nutzt. Tarife mit strengen Zusätzlichkeitskriterien (Förderung neuer Anlagen) können dagegen teurer sein.</p>"),
    ]

    related = [
        ("/arbeitspreis-grundpreis/", "Arbeitspreis und Grundpreis im Vergleich", "Beide Bestandteile zusammen erklärt, mit Rechenbeispielen."),
        ("/blog/was-ist-grundpreis-strom/", "Was ist der Grundpreis beim Strom?", "Der zweite große Kostenblock — kurz erklärt."),
        ("/stromtarif-verstehen/", "Stromtarif verstehen", "Alle Fachbegriffe im Glossar."),
        ("/stromtarif-vergleich/", "Stromtarife vergleichen", "Worauf es beim Tarifvergleich ankommt."),
    ]

    render_blog_post(
        slug="was-ist-arbeitspreis-strom",
        category_label="Stromtarife verstehen",
        h1="Was ist der Arbeitspreis beim Strom?",
        seo_title="Was ist der Arbeitspreis beim Strom? Einfach erklärt",
        description="Der Arbeitspreis ist der Preis pro Kilowattstunde Strom. So setzt er sich zusammen, warum er bei hohem Verbrauch entscheidend ist und worauf Sie achten sollten.",
        lead="Der Arbeitspreis ist einer der beiden Hauptbestandteile Ihrer Stromrechnung — der Preis pro verbrauchter Kilowattstunde. Wir erklären, wie er sich zusammensetzt und warum er bei hohem Verbrauch besonders wichtig ist.",
        summary_html="<p>Der Arbeitspreis ist der Preis pro Kilowattstunde Strom, meist in Cent angegeben. Er ist verbrauchsabhängig — wer mehr verbraucht, zahlt mehr. Zusammen mit dem fixen Grundpreis ergibt er die tatsächlichen Jahreskosten. Er enthält Beschaffung, Netzentgelte, Steuern und Umlagen.</p>",
        body_html=body,
        faq_pairs=faq_pairs,
        related=related,
    )


# 2. /blog/was-ist-grundpreis-strom/
def build_post_grundpreis():
    body = f"""<h2>Grundpreis: Die feste Komponente Ihrer Stromkosten</h2>
<p>Der <strong>Grundpreis</strong> ist ein fester Betrag, den Sie unabhängig von Ihrem Stromverbrauch zahlen. Er wird meist monatlich (etwa „8,90 € pro Monat“) oder jährlich („106,80 € pro Jahr“) ausgewiesen. Auch wenn Sie einen Monat lang im Urlaub waren und keinen Strom verbraucht haben — der Grundpreis fällt trotzdem an.</p>
<p>Der Grundpreis deckt die fixen Kosten des Versorgers ab: Zähler, Ablesung, Abrechnung, Vertragsverwaltung und einen Anteil an den Netzanschlusskosten.</p>

<h2>Warum der Grundpreis bei niedrigem Verbrauch besonders zählt</h2>
<p>Je weniger Strom Sie verbrauchen, desto stärker fällt der Grundpreis ins Gewicht. Ein Beispiel mit zwei Tarifen:</p>
<ul>
  <li>Tarif A: 8 € Grundpreis/Monat, 30 ct/kWh Arbeitspreis</li>
  <li>Tarif B: 12 € Grundpreis/Monat, 28 ct/kWh Arbeitspreis</li>
</ul>
<p>Bei einem Single mit 1.500 kWh/Jahr: Tarif A kostet 96 + 450 = 546 €. Tarif B kostet 144 + 420 = 564 €. Bei einer Familie mit 4.500 kWh/Jahr: Tarif A kostet 96 + 1.350 = 1.446 €. Tarif B kostet 144 + 1.260 = 1.404 €. Die richtige Wahl hängt vom Verbrauch ab — der niedrigere Arbeitspreis rechnet sich bei höherem Verbrauch.</p>

<h2>Was ist im Grundpreis enthalten?</h2>
<p>Der Grundpreis deckt typischerweise:</p>
<ul>
  <li><strong>Zählermiete und Messstellenbetrieb</strong> — der jährliche Betrag für Ihren Stromzähler.</li>
  <li><strong>Abrechnung und Kundenservice</strong> — Rechnungsstellung, Kontaktbearbeitung.</li>
  <li><strong>Vertragsverwaltung</strong> — Stammdaten, Wechselprozesse.</li>
  <li><strong>Anteilige Netzkosten</strong> — Grundgebühr für den Netzanschluss.</li>
</ul>
<p>Die genaue Höhe variiert zwischen Anbietern und auch je nach Region.</p>

{_inline_cta("Grundpreis-Unterschiede prüfen?",
             "Beim Tarifvergleich von CHECK24 sehen Sie Arbeitspreis und Grundpreis aller passenden Tarife.",
             "Stromtarife jetzt vergleichen")}

<h2>So vergleichen Sie Tarife richtig</h2>
<p>Ein häufiger Fehler: Nur auf den Grundpreis oder nur auf den Arbeitspreis zu schauen. Sinnvoller ist der <strong>Jahresgesamtpreis</strong>:</p>
<p>Jahresgesamtpreis = (Arbeitspreis × Jahresverbrauch) + (Grundpreis × 12 Monate)</p>
<p>Vergleichsportale wie CHECK24 berechnen diesen Wert automatisch — vorausgesetzt, Sie geben Ihren tatsächlichen Verbrauch ein. Wer den Verbrauch nicht kennt, schaut auf die letzte Jahresabrechnung oder nutzt Richtwerte (1.500 / 2.500 / 3.500 / 4.500 kWh).</p>

<h2>Häufige Stolperfallen beim Grundpreis</h2>
<ul>
  <li><strong>Monats- vs. Jahresangabe</strong> — manchmal wird nur der Jahresgrundpreis ausgewiesen, manchmal nur monatlich. Achten Sie auf die Einheit.</li>
  <li><strong>Versteckte Grundgebühren</strong> — seriöse Tarife weisen alle Bestandteile transparent aus. Tarife, die nur einen „Komplettpreis“ zeigen, können später überraschen.</li>
  <li><strong>Bonus-Effekte</strong> — manche Boni reduzieren den Effektivpreis nur im ersten Jahr. Im zweiten Jahr zahlen Sie den vollen Grund- und Arbeitspreis.</li>
</ul>

<h2>Grundpreis senken — geht das?</h2>
<p>Direkt senken können Sie ihn nicht — der Grundpreis ist Teil des Vertrags. Aber Sie können einen <strong>Tarif mit niedrigerem Grundpreis wählen</strong>, wenn Ihr Verbrauch gering ist. Bei sehr niedrigem Verbrauch (z. B. unter 1.500 kWh) lohnt sich oft ein Tarif mit niedrigem Grundpreis und höherem Arbeitspreis.</p>
<p>Für eine konkrete Einschätzung Ihres Verbrauchs siehe unsere <a href="/stromverbrauch-kwh/">Übersicht zu Stromverbrauch in kWh</a>.</p>
"""

    faq_pairs = [
        ("Was kostet der Grundpreis im Durchschnitt?",
         "<p>Der Grundpreis variiert stark je nach Anbieter und Region. Aktuelle Werte sehen Sie nur in einem Tarifvergleich für Ihre Postleitzahl.</p>"),
        ("Muss ich den Grundpreis auch zahlen, wenn ich keinen Strom verbrauche?",
         "<p>Ja. Der Grundpreis fällt unabhängig vom Verbrauch an. Selbst bei null Verbrauch wird er weiter berechnet, solange der Vertrag läuft.</p>"),
        ("Ist ein hoher Grundpreis immer schlecht?",
         "<p>Nein. Bei hohem Stromverbrauch kann sich ein Tarif mit höherem Grundpreis und niedrigerem Arbeitspreis lohnen. Entscheidend ist immer der Jahresgesamtpreis.</p>"),
        ("Wer legt den Grundpreis fest?",
         "<p>Der Stromanbieter — innerhalb der gesetzlichen und marktwirtschaftlichen Rahmenbedingungen. Es gibt keine bundesweit einheitliche Grundgebühr.</p>"),
        ("Kann der Grundpreis während des Vertrags steigen?",
         "<p>Ja, sofern keine umfassende Preisgarantie für alle Preisbestandteile vereinbart wurde. Bei Preiserhöhung haben Sie in der Regel ein Sonderkündigungsrecht.</p>"),
    ]

    related = [
        ("/arbeitspreis-grundpreis/", "Arbeitspreis und Grundpreis", "Beide Kostenarten im Zusammenspiel."),
        ("/blog/was-ist-arbeitspreis-strom/", "Was ist der Arbeitspreis?", "Der zweite Hauptbestandteil Ihrer Stromrechnung."),
        ("/stromverbrauch-kwh/", "Stromverbrauch in kWh", "Wie Sie Ihren Jahresverbrauch richtig einschätzen."),
        ("/stromtarif-vergleich/", "Stromtarife vergleichen", "Worauf Sie achten sollten."),
    ]

    render_blog_post(
        slug="was-ist-grundpreis-strom",
        category_label="Stromtarife verstehen",
        h1="Was ist der Grundpreis beim Strom?",
        seo_title="Was ist der Grundpreis beim Strom? Einfach erklärt",
        description="Der Grundpreis ist die feste Komponente Ihrer Stromkosten. So wirkt er sich aus, worauf Sie achten sollten — und warum er bei niedrigem Verbrauch wichtig ist.",
        lead="Der Grundpreis ist der fixe Teil Ihrer Stromrechnung — unabhängig vom Verbrauch. Wir erklären, was er enthält und wie Sie ihn beim Tarifvergleich richtig einordnen.",
        summary_html="<p>Der Grundpreis ist ein fester monatlicher oder jährlicher Betrag, unabhängig vom Verbrauch. Er deckt Zähler, Abrechnung und Vertragsverwaltung. Zusammen mit dem Arbeitspreis ergibt er die Stromkosten. Bei niedrigem Verbrauch fällt er stärker ins Gewicht.</p>",
        body_html=body,
        faq_pairs=faq_pairs,
        related=related,
    )


# 3. /blog/stromverbrauch-1-person/
def build_post_verbrauch_1():
    body = f"""<h2>Richtwerte: Wie viel Strom verbraucht ein Single?</h2>
<p>Für einen Single-Haushalt in Deutschland liegt der durchschnittliche Stromverbrauch je nach Wohnsituation und Geräteausstattung typischerweise <strong>zwischen 1.300 und 2.000 kWh pro Jahr</strong>. Übliche Richtwerte gehen von rund <strong>1.500 kWh</strong> in einer Mietwohnung mit Gemeinschaftsanschluss für Warmwasser aus.</p>
<p>Die <a href="https://www.verbraucherzentrale.de/" target="_blank" rel="noopener nofollow">Verbraucherzentrale</a> nennt vergleichbare Spannen, abhängig von Geräteausstattung, Warmwasserbereitung und Heizverhalten.</p>

<h2>Was den Verbrauch eines Single-Haushalts beeinflusst</h2>
<ul>
  <li><strong>Warmwasser per Strom oder zentral</strong> — elektrische Warmwasserbereitung verdoppelt den Verbrauch oft.</li>
  <li><strong>Wohnungs- oder Hausgröße</strong> — mehr Räume bedeuten mehr Licht und ggf. mehr Geräte.</li>
  <li><strong>Geräteausstattung und -alter</strong> — alte Kühlschränke, Trockner oder Boiler ziehen viel.</li>
  <li><strong>Homeoffice oder Außerhausarbeit</strong> — wer von zuhause arbeitet, verbraucht oft mehr.</li>
  <li><strong>Streaming, Gaming, Hobbys</strong> — moderne Unterhaltungselektronik macht einen messbaren Anteil aus.</li>
</ul>

<h2>Beispielwerte für typische Single-Konstellationen</h2>
<p>Diese Werte sind keine Versprechen — sie helfen nur bei der ersten Einschätzung:</p>
<ul>
  <li>Single in einer 40 m² Wohnung, ohne elektrische Warmwasserbereitung: ca. <strong>1.200–1.500 kWh/Jahr</strong></li>
  <li>Single in einer 60 m² Wohnung mit normaler Geräteausstattung: ca. <strong>1.500–1.800 kWh/Jahr</strong></li>
  <li>Single mit elektrischer Warmwasserbereitung (Durchlauferhitzer/Boiler): ca. <strong>2.000–2.500 kWh/Jahr</strong></li>
  <li>Single im Haus mit größerer Wohnfläche und mehr Geräten: ca. <strong>1.800–2.500 kWh/Jahr</strong></li>
</ul>

{_inline_cta("Tarife für 1.500 kWh prüfen?",
             "Mit Ihrer Postleitzahl und dem geschätzten Verbrauch zeigt CHECK24 passende Stromtarife für Single-Haushalte.",
             "Stromtarife jetzt vergleichen")}

<h2>So finden Sie Ihren genauen Verbrauch heraus</h2>
<p>Der einfachste Weg ist die <strong>letzte Jahresabrechnung Ihres aktuellen Anbieters</strong>. Dort steht Ihr Verbrauch in kWh — meist auf der ersten oder zweiten Seite. Wenn die Abrechnung mehrere Jahre alt ist, hat sich der Verbrauch eventuell verändert.</p>
<p>Alternativ können Sie den Verbrauch über den <strong>Zählerstand</strong> selbst ermitteln: aktueller Zählerstand minus Zählerstand vor 12 Monaten ergibt den Jahresverbrauch. Wer die Zwischenwerte nicht kennt, kann den Zählerstand jetzt notieren und in 3 Monaten erneut ablesen — der Quartalswert mal 4 ergibt eine Hochrechnung.</p>

<h2>Stromsparen als Single: Wo lohnt der Hebel?</h2>
<ul>
  <li><strong>Kühlschrank</strong> — alte Geräte ziehen oft 200–400 kWh/Jahr, moderne A+++ Geräte 80–150 kWh.</li>
  <li><strong>Beleuchtung</strong> — LED statt alter Glühlampen oder Halogen spart deutlich.</li>
  <li><strong>Stand-by</strong> — Receiver, Konsolen, Lautsprecher: oft 100–200 kWh/Jahr nur durch dauerhafte Bereitschaft.</li>
  <li><strong>Trockner</strong> — falls vorhanden, ist er meist der größte Einzelverbraucher nach dem Kühlschrank.</li>
</ul>

<h2>Tarifwahl als Single: Worauf besonders achten?</h2>
<p>Bei einem geringen Jahresverbrauch fällt der <strong>Grundpreis stärker ins Gewicht</strong>. Ein Tarif mit niedrigem Grundpreis und etwas höherem Arbeitspreis ist für Singles oft günstiger als ein Tarif mit hohem Grundpreis und niedrigem Arbeitspreis — auch wenn der Arbeitspreis auf den ersten Blick attraktiver wirkt.</p>
<p>Mehr dazu in unseren Ratgebern zu <a href="/arbeitspreis-grundpreis/">Arbeitspreis und Grundpreis</a> und <a href="/stromtarif-vergleich/">Tarifvergleich</a>.</p>
"""

    faq_pairs = [
        ("Wie viel kWh verbraucht ein Single im Jahr?",
         "<p>Üblich sind 1.300 bis 2.000 kWh pro Jahr. Mit elektrischer Warmwasserbereitung können es 2.000 bis 2.500 kWh werden. Der genaue Wert hängt von Wohnung, Geräten und Verhalten ab.</p>"),
        ("Wo finde ich meinen genauen Stromverbrauch?",
         "<p>Auf der letzten Jahresabrechnung Ihres Stromanbieters. Alternativ lässt er sich aus zwei Zählerständen im Abstand von 12 Monaten errechnen.</p>"),
        ("Welcher Tarif passt für einen Single besser?",
         "<p>Bei geringem Verbrauch lohnt sich oft ein Tarif mit niedrigem Grundpreis. Entscheidend ist immer der Jahresgesamtpreis, nicht nur der Arbeitspreis pro kWh.</p>"),
        ("Was sind die größten Stromverbraucher in einer Single-Wohnung?",
         "<p>Meist Kühlschrank, Beleuchtung, Unterhaltungselektronik und gegebenenfalls Warmwasserbereitung. Ein moderner Kühlschrank verbraucht deutlich weniger als ältere Geräte.</p>"),
        ("Lohnt es sich für Singles, den Stromanbieter zu wechseln?",
         "<p>Das hängt vom aktuellen Tarif und Verbrauch ab. Wer in der Grundversorgung ist oder einen alten Tarif hat, kann mit einem Vergleich oft einen günstigeren Tarif finden. Der konkrete Vergleich erfolgt über Anbieter wie CHECK24.</p>"),
    ]

    related = [
        ("/stromverbrauch-kwh/", "Stromverbrauch in kWh schätzen", "Richtwerte für 1, 2, 3, 4+ Personen."),
        ("/blog/stromverbrauch-2-personen/", "Stromverbrauch im 2-Personen-Haushalt", "Richtwerte für Paare."),
        ("/stromkosten-senken/", "Stromkosten senken", "Wo es im Haushalt wirklich Hebel gibt."),
        ("/stromtarif-vergleich/", "Stromtarife vergleichen", "Auf welche Kriterien zu achten ist."),
    ]

    render_blog_post(
        slug="stromverbrauch-1-person",
        category_label="Stromkosten sparen",
        h1="Stromverbrauch 1 Person: So viel kWh sind üblich",
        seo_title="Stromverbrauch 1 Person: Richtwerte und Einschätzung",
        description="Wie viel Strom verbraucht ein Single im Jahr? Richtwerte zwischen 1.300 und 2.500 kWh, Einflussfaktoren und Spar-Hebel im Singlehaushalt.",
        lead="Wie viel Strom braucht eigentlich ein Single? Wir zeigen, in welcher Spanne der Jahresverbrauch typisch liegt, was ihn beeinflusst und wie Sie Ihren eigenen Wert genau bestimmen.",
        summary_html="<p>Ein Single-Haushalt verbraucht in Deutschland typischerweise 1.300 bis 2.000 kWh Strom pro Jahr. Mit elektrischer Warmwasserbereitung können es 2.000 bis 2.500 kWh werden. Der genaue Wert hängt von Wohnsituation, Geräten und Verhalten ab. Den eigenen Verbrauch sehen Sie auf der letzten Jahresabrechnung.</p>",
        body_html=body,
        faq_pairs=faq_pairs,
        related=related,
    )


# 4. /blog/stromverbrauch-2-personen/
def build_post_verbrauch_2():
    body = f"""<h2>Richtwerte: Wie viel Strom verbraucht ein Paar?</h2>
<p>Ein Zwei-Personen-Haushalt in Deutschland verbraucht typischerweise <strong>zwischen 2.000 und 3.000 kWh pro Jahr</strong>. Als grober Richtwert wird oft <strong>2.500 kWh</strong> für eine Wohnung ohne elektrische Warmwasserbereitung angegeben.</p>
<p>Diese Werte basieren auf Erhebungen unter anderem der <a href="https://www.verbraucherzentrale.de/" target="_blank" rel="noopener nofollow">Verbraucherzentrale</a> und dienen als erste Orientierung — Ihr tatsächlicher Verbrauch hängt von Ihrer Wohnsituation ab.</p>

<h2>Welche Faktoren den Verbrauch eines Paares beeinflussen</h2>
<ul>
  <li><strong>Wohnsituation</strong> — Wohnung mit zentralem Warmwasser ist sparsamer als Haus mit elektrischer Brauchwarmwasserbereitung.</li>
  <li><strong>Warmwasserbereitung</strong> — Boiler oder Durchlauferhitzer können den Verbrauch um 1.000 kWh und mehr erhöhen.</li>
  <li><strong>Haushaltsgeräte</strong> — Trockner, Geschirrspüler, Backofen, Mikrowelle: Häufigkeit der Nutzung macht den Unterschied.</li>
  <li><strong>Homeoffice</strong> — wer von zuhause arbeitet, verbraucht mehr.</li>
  <li><strong>Unterhaltung</strong> — Streaming, Gaming, Computer.</li>
</ul>

<h2>Beispielwerte für typische 2-Personen-Konstellationen</h2>
<ul>
  <li>Paar in 60 m² Wohnung, zentrales Warmwasser: ca. <strong>2.000–2.500 kWh/Jahr</strong></li>
  <li>Paar in 80 m² Wohnung mit normaler Ausstattung: ca. <strong>2.500–3.000 kWh/Jahr</strong></li>
  <li>Paar mit elektrischer Warmwasserbereitung: ca. <strong>3.000–4.000 kWh/Jahr</strong></li>
  <li>Paar im Haus mit Garten, Trockner, Geschirrspüler: ca. <strong>3.000–3.500 kWh/Jahr</strong></li>
</ul>

{_inline_cta("Tarife für 2.500 kWh prüfen?",
             "Bei CHECK24 sehen Sie passende Stromtarife für Ihre Postleitzahl mit dem geschätzten Verbrauch.",
             "Stromtarife jetzt vergleichen")}

<h2>Wie Paare Strom sparen können</h2>
<ul>
  <li><strong>Trockner nur halb füllen vermeiden</strong> — ein voller Trockner ist deutlich effizienter pro kg.</li>
  <li><strong>Geschirrspüler mit ECO-Programm</strong> — verbraucht weniger Strom als kürzere Programme, weil das Wasser langsamer erhitzt wird.</li>
  <li><strong>Stand-by reduzieren</strong> — Steckdosenleisten mit Schalter helfen.</li>
  <li><strong>Beleuchtung</strong> — durchgängig LED im ganzen Haushalt.</li>
  <li><strong>Kühlschrank-Temperatur</strong> — 7°C im Kühl-, -18°C im Gefrierfach reichen meist.</li>
</ul>

<h2>Den eigenen Verbrauch konkret ermitteln</h2>
<p>Schauen Sie auf Ihre letzte Stromabrechnung. Dort steht der Verbrauch in kWh als Jahreswert. Wenn Sie nicht das ganze Jahr abgerechnet bekommen haben, wurde meist hochgerechnet — das ist als Richtwert oft trotzdem brauchbar.</p>
<p>Wer den Zählerstand kennt, kann ihn jetzt notieren und in einigen Monaten wieder ablesen — die Differenz hochgerechnet aufs Jahr ergibt eine gute Schätzung.</p>

<h2>Tarifwahl für 2-Personen-Haushalte</h2>
<p>Bei einem Verbrauch zwischen 2.000 und 3.000 kWh ist die <strong>Mischung aus Arbeitspreis und Grundpreis</strong> entscheidend. Tarife mit niedrigem Grundpreis und moderatem Arbeitspreis passen oft gut. Bei höherem Verbrauch (3.000+ kWh) lohnt sich verstärkt ein Blick auf den Arbeitspreis.</p>
<p>Weiterführende Infos im Ratgeber <a href="/arbeitspreis-grundpreis/">Arbeitspreis und Grundpreis</a> und unter <a href="/stromverbrauch-kwh/">Stromverbrauch in kWh</a>.</p>
"""

    faq_pairs = [
        ("Wie viel Strom braucht ein 2-Personen-Haushalt?",
         "<p>Üblich sind 2.000 bis 3.000 kWh pro Jahr — ohne elektrische Warmwasserbereitung. Mit elektrischem Warmwasser können es 3.000 bis 4.000 kWh werden.</p>"),
        ("Was kostet Strom für 2 Personen?",
         "<p>Das hängt vom Verbrauch, dem aktuellen Tarif und der Region ab. Konkrete Preise sehen Sie nur in einem aktuellen Tarifvergleich für Ihre Postleitzahl.</p>"),
        ("Ist ein Paar-Haushalt verbrauchstechnisch doppelt so hoch wie ein Single?",
         "<p>Nicht ganz. Vieles wird gemeinsam genutzt — Kühlschrank, Licht, TV. Der Verbrauch liegt typischerweise bei dem 1,5- bis 1,8-fachen eines Single-Haushalts.</p>"),
        ("Welcher Tarif eignet sich für Paare?",
         "<p>Tarife mit ausgewogener Mischung aus Grundpreis und Arbeitspreis. Bei höherem Verbrauch (über 3.000 kWh) wird der Arbeitspreis pro kWh wichtiger.</p>"),
        ("Wann lohnt sich ein Wechsel des Stromanbieters?",
         "<p>Wenn der aktuelle Tarif teurer ist als marktübliche Alternativen oder wenn man in der Grundversorgung ist. Ein Vergleich zeigt, ob es günstigere Optionen gibt.</p>"),
    ]

    related = [
        ("/stromverbrauch-kwh/", "Stromverbrauch in kWh schätzen", "Richtwerte und Methoden."),
        ("/blog/stromverbrauch-1-person/", "Stromverbrauch 1 Person", "Richtwerte für Singles."),
        ("/blog/stromverbrauch-familie/", "Stromverbrauch Familie", "Was Familien im Jahr verbrauchen."),
        ("/stromkosten-senken/", "Stromkosten senken", "Konkrete Hebel im Haushalt."),
    ]

    render_blog_post(
        slug="stromverbrauch-2-personen",
        category_label="Stromkosten sparen",
        h1="Stromverbrauch 2 Personen: Übliche Richtwerte",
        seo_title="Stromverbrauch 2 Personen: Wie viel kWh im Jahr?",
        description="Wie viel Strom verbraucht ein 2-Personen-Haushalt? Richtwerte zwischen 2.000 und 3.000 kWh, mit Einflussfaktoren und Spartipps für Paare.",
        lead="Ein typischer 2-Personen-Haushalt liegt bei 2.000 bis 3.000 kWh pro Jahr. Wir zeigen, was den Verbrauch beeinflusst, wo Sie konkret sparen können — und welche Tarifart passt.",
        summary_html="<p>Zwei-Personen-Haushalte verbrauchen typischerweise 2.000 bis 3.000 kWh Strom pro Jahr. Mit elektrischer Warmwasserbereitung können es 3.000 bis 4.000 kWh werden. Wohnsituation, Geräte und Verhalten beeinflussen den Wert. Die letzte Stromabrechnung zeigt den eigenen Verbrauch.</p>",
        body_html=body,
        faq_pairs=faq_pairs,
        related=related,
    )


# 5. /blog/stromverbrauch-familie/
def build_post_verbrauch_familie():
    body = f"""<h2>Richtwerte: Wie viel Strom verbraucht eine Familie?</h2>
<p>Eine vierköpfige Familie in Deutschland verbraucht typischerweise <strong>zwischen 3.500 und 5.000 kWh pro Jahr</strong>. Als gängiger Richtwert für eine Familie ohne elektrische Warmwasserbereitung werden <strong>4.500 kWh</strong> genannt — mit Boiler oder Durchlauferhitzer kann der Wert auf 5.500 kWh und mehr steigen.</p>
<p>Bei 3-Personen-Haushalten liegt der typische Verbrauch zwischen 2.500 und 3.500 kWh, bei 5 Personen entsprechend höher (4.500 bis 6.000 kWh). Die <a href="https://www.verbraucherzentrale.de/" target="_blank" rel="noopener nofollow">Verbraucherzentrale</a> nennt vergleichbare Bandbreiten.</p>

<h2>Was den Familienverbrauch besonders treibt</h2>
<ul>
  <li><strong>Warmwasserbereitung per Strom</strong> — bei Familien besonders gewichtig wegen Duschen, Wäsche, Geschirr.</li>
  <li><strong>Wäschetrockner</strong> — kann allein 300–500 kWh pro Jahr ausmachen.</li>
  <li><strong>Geschirrspüler</strong> — täglicher Lauf bei Familien üblich, 250–400 kWh/Jahr.</li>
  <li><strong>Kühl- und Gefriergeräte</strong> — oft zwei oder mehr Geräte (Kühlschrank, Gefriertruhe, Zweitkühlschrank).</li>
  <li><strong>Elektronik der Kinder</strong> — Konsolen, Tablets, Computer, Streaming.</li>
  <li><strong>Wohnflächeneinflüsse</strong> — mehr Räume, mehr Licht, mehr Geräte.</li>
</ul>

<h2>Beispielwerte für typische Familien-Konstellationen</h2>
<ul>
  <li>3-Personen-Familie in 80 m² Wohnung: ca. <strong>2.500–3.500 kWh/Jahr</strong></li>
  <li>4-Personen-Familie in 100 m² Wohnung: ca. <strong>3.500–4.500 kWh/Jahr</strong></li>
  <li>4-Personen-Familie im Haus mit Garten und Trockner: ca. <strong>4.000–5.000 kWh/Jahr</strong></li>
  <li>Familie mit elektrischer Warmwasserbereitung: <strong>+ 1.000–1.500 kWh/Jahr</strong> zusätzlich</li>
  <li>5-Personen-Haushalt im Einfamilienhaus: ca. <strong>4.500–6.000 kWh/Jahr</strong></li>
</ul>

{_inline_cta("Tarife für 4.500 kWh prüfen?",
             "Bei höherem Verbrauch wird der Arbeitspreis pro kWh besonders wichtig. CHECK24 zeigt passende Tarife für Familien.",
             "Stromtarife jetzt vergleichen")}

<h2>Wo Familien wirklich sparen können</h2>
<p>Bei Familien sind die <strong>Großgeräte</strong> die wichtigsten Hebel:</p>
<ul>
  <li><strong>Effiziente Waschmaschine und Trockner</strong> — Geräteklasse A+++ statt A oder älter.</li>
  <li><strong>Wäsche an der Luft trocknen</strong> wenn möglich — spart leicht 200 kWh pro Jahr.</li>
  <li><strong>Kühlgeräte überprüfen</strong> — alte Kühlschränke verbrauchen oft das Doppelte moderner Geräte.</li>
  <li><strong>Stand-by-Verbrauch</strong> — Spielkonsolen, Receiver, Multimedia-Stationen ziehen oft 100–300 kWh allein durch Bereitschaft.</li>
  <li><strong>Warmwasser bewusst</strong> — kürzer duschen, kalt waschen wenn möglich.</li>
</ul>

<h2>Tarifwahl: Bei hohem Verbrauch zählt der Arbeitspreis</h2>
<p>Je höher der Verbrauch, desto wichtiger ist der <strong>Arbeitspreis pro kWh</strong>. Ein Cent Unterschied im Arbeitspreis bedeutet für eine Familie mit 4.500 kWh schon 45 € im Jahr. Bei 5.500 kWh sind es 55 €.</p>
<p>Familien profitieren oft von Tarifen mit moderatem Grundpreis und niedrigem Arbeitspreis. Wer in der Grundversorgung ist, zahlt häufig deutlich mehr als notwendig — ein Vergleich kann sinnvoll sein.</p>
<p>Mehr im Ratgeber <a href="/grundversorgung-wechseln/">Grundversorgung wechseln</a> und <a href="/stromtarif-vergleich/">Stromtarife vergleichen</a>.</p>

<h2>Eigene Verbrauchszahlen finden</h2>
<p>Die letzte Stromabrechnung zeigt den tatsächlichen Familienverbrauch. Wenn dieser deutlich über den Richtwerten liegt, lohnt eine Suche nach den Ursachen — alte Geräte, hohe Standby-Anteile oder elektrische Warmwasserbereitung sind die häufigsten.</p>
"""

    faq_pairs = [
        ("Wie viel Strom verbraucht eine 4-Personen-Familie?",
         "<p>Üblich sind 3.500 bis 5.000 kWh pro Jahr. Mit elektrischer Warmwasserbereitung kommen 1.000 bis 1.500 kWh dazu.</p>"),
        ("Wie viel Strom verbraucht eine 3-Personen-Familie?",
         "<p>Typischerweise 2.500 bis 3.500 kWh pro Jahr. Auch hier macht elektrisches Warmwasser einen großen Unterschied.</p>"),
        ("Was sind die größten Stromfresser in einer Familie?",
         "<p>Warmwasserbereitung (wenn elektrisch), Wäschetrockner, Kühl- und Gefriergeräte sowie die elektronische Ausstattung der Kinder.</p>"),
        ("Welcher Tarif ist für Familien besser?",
         "<p>Bei hohem Verbrauch zählt der Arbeitspreis pro kWh besonders. Familien profitieren oft von Tarifen mit moderatem Grundpreis und niedrigem Arbeitspreis.</p>"),
        ("Lohnt sich der Wechsel aus der Grundversorgung?",
         "<p>Häufig ja. Die Grundversorgung ist meist teurer als alternative Tarife. Ein Vergleich zeigt, ob und in welchem Umfang ein Wechsel sinnvoll wäre.</p>"),
    ]

    related = [
        ("/stromverbrauch-kwh/", "Stromverbrauch in kWh", "Verbrauchsschätzung nach Haushaltsgröße."),
        ("/blog/stromverbrauch-2-personen/", "Stromverbrauch 2 Personen", "Richtwerte für Paare."),
        ("/stromkosten-senken/", "Stromkosten senken", "Spar-Hebel im Haushalt."),
        ("/stromtarif-vergleich/", "Stromtarife vergleichen", "Worauf Familien beim Tarif achten sollten."),
    ]

    render_blog_post(
        slug="stromverbrauch-familie",
        category_label="Stromkosten sparen",
        h1="Stromverbrauch Familie: Übliche Richtwerte für 3, 4, 5 Personen",
        seo_title="Stromverbrauch Familie: 3, 4, 5 Personen — Richtwerte",
        description="Wie viel Strom verbraucht eine Familie? Richtwerte für 3, 4, 5 Personen, Einflussfaktoren und Tipps für Familien-Stromtarife.",
        lead="Eine Familie verbraucht je nach Größe und Wohnsituation zwischen 2.500 und 6.000 kWh pro Jahr. Wir zeigen die Richtwerte und wo Familien konkret sparen können.",
        summary_html="<p>Familien verbrauchen je nach Haushaltsgröße sehr unterschiedlich Strom. Übliche Werte: ca. 3.000 kWh (3 Personen), 4.500 kWh (4 Personen), 5.500 kWh (5 Personen). Elektrische Warmwasserbereitung und Großgeräte sind die wichtigsten Einflussfaktoren. Die letzte Stromrechnung zeigt den eigenen Wert.</p>",
        body_html=body,
        faq_pairs=faq_pairs,
        related=related,
    )


# 6. /blog/stromtarif-mit-bonus/
def build_post_bonus():
    body = f"""<h2>Wie Boni beim Stromtarif funktionieren</h2>
<p>Ein <strong>Bonus</strong> ist eine einmalige Gutschrift, die Stromanbieter Neukunden für das erste Vertragsjahr gewähren. Es gibt zwei Hauptarten:</p>
<ul>
  <li><strong>Sofortbonus</strong> — wird kurz nach Vertragsbeginn (oft nach 60–90 Tagen) gutgeschrieben.</li>
  <li><strong>Neukundenbonus</strong> oder Treuebonus — wird erst am Ende des ersten Vertragsjahres ausgezahlt, sofern man bis dahin Kunde bleibt.</li>
</ul>
<p>Beide reduzieren die Kosten im ersten Jahr deutlich. Ab dem zweiten Jahr fallen sie weg — und das ist die Stelle, an der viele Tarife teurer werden.</p>

<h2>Warum der Bonus den Vergleich verzerrt</h2>
<p>Vergleichsportale sortieren Tarife meist nach dem <strong>Effektivpreis im ersten Jahr</strong>. Bonus und reguläre Kosten werden zusammengerechnet, der Tarif erscheint günstig. Im zweiten Jahr aber fehlt der Bonus — der reguläre Preis kann dann deutlich höher liegen als ein Konkurrenztarif ohne Bonus.</p>
<p>Beispiel: Tarif A hat 1.200 € Jahreskosten plus 200 € Sofortbonus = 1.000 € im ersten Jahr. Tarif B hat ohne Bonus 1.050 €. Im ersten Jahr erscheint A günstiger — im zweiten Jahr zahlt A wieder die vollen 1.200 €.</p>

<h2>Worauf Sie achten sollten</h2>
<ul>
  <li><strong>Effektivpreis im zweiten Jahr</strong> berechnen oder vom Vergleichsportal anzeigen lassen.</li>
  <li><strong>Bonusbedingungen lesen</strong> — manche Boni werden nur ausgezahlt, wenn man den Tarif 12 Monate behält oder bestimmte Kriterien erfüllt.</li>
  <li><strong>Vertragslaufzeit</strong> beachten — bei 24-Monats-Verträgen zahlen Sie 12 Monate den vollen Preis, ohne erneut wechseln zu können.</li>
  <li><strong>Kündigungsfrist im Auge behalten</strong> — wer rechtzeitig kündigt, kann nach Ablauf des Bonusjahrs wieder einen neuen Tarif suchen.</li>
</ul>

{_inline_cta("Tarif nach Effektivpreis sortieren",
             "Bei CHECK24 können Sie nach Effektivpreis im ersten oder zweiten Jahr sortieren — so vermeiden Sie Bonus-Fallen.",
             "Tarife jetzt einordnen")}

<h2>Wann ein Bonus-Tarif sinnvoll sein kann</h2>
<p>Bonus-Tarife sind nicht grundsätzlich schlecht. Sinnvoll können sie sein, wenn Sie:</p>
<ul>
  <li>bereit sind, nach Ablauf eines Jahres aktiv neu zu vergleichen und ggf. wieder zu wechseln</li>
  <li>einen relativ kurzen Vertrag (12 Monate) abschließen</li>
  <li>die Bonusbedingungen klar erfüllen können</li>
</ul>
<p>Wer keinen jährlichen Wechsel plant, fährt mit einem stabilen Tarif ohne große Boni oft besser — der Preisunterschied zwischen Erst- und Folgejahr ist dort meist geringer.</p>

<h2>Häufige Bonus-Fallen</h2>
<ul>
  <li><strong>Automatische Vertragsverlängerung</strong> — der Tarif läuft nach Ablauf des Bonusjahrs ohne Bonus weiter, oft mit längerer Mindestlaufzeit.</li>
  <li><strong>Mindestabnahmemenge</strong> — manche Boni werden nur gewährt, wenn ein bestimmter Verbrauch erreicht wird.</li>
  <li><strong>Bonus mit Kündigungs-Klausel</strong> — wer vorzeitig kündigt, verliert den Bonus.</li>
  <li><strong>Hoher Preisanstieg im Folgejahr</strong> — der reguläre Tarif liegt oft deutlich über dem Markt.</li>
</ul>

<h2>Fazit: Boni nicht überbewerten</h2>
<p>Ein Bonus ist ein Werbeinstrument. Er kann attraktiv sein, ist aber nie ein Beweis für einen günstigen Tarif. Wichtiger sind <strong>Arbeitspreis, Grundpreis, Preisgarantie und Vertragslaufzeit</strong> über die gesamte Vertragsdauer.</p>
<p>Mehr zu den einzelnen Kriterien im Ratgeber <a href="/stromtarif-vergleich/">Stromtarife vergleichen</a>.</p>
"""

    faq_pairs = [
        ("Was ist ein Sofortbonus beim Strom?",
         "<p>Eine einmalige Gutschrift, die der Anbieter kurz nach Vertragsbeginn (meist nach 60-90 Tagen) auszahlt oder mit der ersten Jahresabrechnung verrechnet.</p>"),
        ("Was ist ein Neukundenbonus?",
         "<p>Eine Gutschrift, die erst am Ende des ersten Vertragsjahres ausgezahlt wird — vorausgesetzt, der Kunde bleibt bis dahin im Tarif.</p>"),
        ("Sind Bonus-Tarife immer schlechter als Tarife ohne Bonus?",
         "<p>Nein. Sie können günstig sein, wenn man bereit ist, nach Ablauf des Bonusjahrs aktiv neu zu vergleichen. Wer einen Tarif langfristig behalten möchte, fährt oft mit Tarifen ohne große Boni stabiler.</p>"),
        ("Wie erkenne ich Bonusfallen?",
         "<p>Achten Sie auf den Effektivpreis im zweiten Jahr, die Bonusbedingungen (Mindestlaufzeit, Bedingungen), die Vertragslaufzeit und die Kündigungsfrist. Diese Angaben stehen im Tarifdatenblatt.</p>"),
        ("Kann der Bonus zurückgefordert werden?",
         "<p>Wenn der Vertrag vorzeitig gekündigt wird und Bonusbedingungen nicht erfüllt sind, kann der Bonus teilweise oder ganz entfallen. Details stehen in den Tarifbedingungen.</p>"),
        ("Wie sortiere ich am besten nach Effektivpreis?",
         "<p>Bei Vergleichsportalen wie CHECK24 können Sie meist zwischen Erstjahrespreis und Folgejahrespreis wählen. Beide Werte zu vergleichen gibt das beste Bild.</p>"),
    ]

    related = [
        ("/bonus-stromtarif/", "Bonus beim Stromtarif", "Hauptseite mit Details zu Bonusrisiken."),
        ("/stromtarif-vergleich/", "Stromtarife vergleichen", "Alle Vergleichskriterien im Überblick."),
        ("/blog/preisgarantie-stromtarif/", "Preisgarantie beim Stromtarif", "Verbunden mit Bonus relevant."),
        ("/stromanbieter-wechseln/", "Stromanbieter wechseln", "Wie der Wechsel praktisch abläuft."),
    ]

    render_blog_post(
        slug="stromtarif-mit-bonus",
        category_label="Stromtarife verstehen",
        h1="Stromtarif mit Bonus: Worauf Sie wirklich achten sollten",
        seo_title="Stromtarif mit Bonus: Vorteile und Fallen erklärt",
        description="Sofortbonus, Neukundenbonus, Effektivpreis: Wie Boni bei Stromtarifen wirklich wirken und worauf Sie achten sollten, um nicht in die Bonusfalle zu tappen.",
        lead="Boni reduzieren die Kosten im ersten Jahr — aber nicht zwingend insgesamt. Wir zeigen, wie Sofortbonus und Neukundenbonus funktionieren und worauf Sie achten sollten.",
        summary_html="<p>Boni bei Stromtarifen sind einmalige Gutschriften im ersten Vertragsjahr. Sie machen Tarife im ersten Jahr günstiger — ab dem zweiten Jahr fallen sie weg, und der Tarif kann teurer werden. Entscheidend ist der Effektivpreis über die gesamte Vertragsdauer, nicht nur das erste Jahr.</p>",
        body_html=body,
        faq_pairs=faq_pairs,
        related=related,
    )


# 7. /blog/preisgarantie-stromtarif/
def build_post_preisgarantie():
    body = f"""<h2>Preisgarantie: Schutz vor Preiserhöhungen</h2>
<p>Eine <strong>Preisgarantie</strong> ist die Zusage eines Stromanbieters, den Preis für eine festgelegte Zeit nicht zu erhöhen. Sie gibt Planungssicherheit — aber nur in dem Umfang, in dem sie tatsächlich vereinbart wurde.</p>
<p>Wichtig ist die Unterscheidung zwischen <strong>eingeschränkter</strong> und <strong>umfassender</strong> Preisgarantie. Beide Begriffe finden sich auf dem Markt — und sie bedeuten Unterschiedliches.</p>

<h2>Eingeschränkte Preisgarantie</h2>
<p>Bei einer eingeschränkten Preisgarantie sind nur bestimmte Preisbestandteile geschützt — meistens die Beschaffung und der Vertrieb. Nicht garantiert sind in der Regel:</p>
<ul>
  <li>Netzentgelte</li>
  <li>Konzessionsabgabe</li>
  <li>Steuern, Umlagen, gesetzliche Abgaben</li>
  <li>Mehrwertsteuer</li>
</ul>
<p>Diese Komponenten machen einen erheblichen Teil des Strompreises aus — Änderungen können also weiterhin auf den Endpreis durchschlagen.</p>

<h2>Umfassende Preisgarantie</h2>
<p>Eine umfassende Preisgarantie deckt <strong>alle</strong> Preisbestandteile ab, einschließlich Steuern, Umlagen und Netzentgelten. Damit ist der Endpreis für die Garantielaufzeit komplett festgeschrieben.</p>
<p>Solche Tarife sind tendenziell teurer im Grundpreis — der Anbieter trägt das vollständige Risiko von Kostensteigerungen.</p>

<h2>Wie lange gilt eine Preisgarantie typischerweise?</h2>
<p>Übliche Laufzeiten sind <strong>12, 24 oder 36 Monate</strong>. Längere Garantien sind selten und meist auf bestimmte Tarifvarianten beschränkt.</p>
<p>Wichtig: Preisgarantie und Vertragslaufzeit sind <strong>nicht dasselbe</strong>. Ein Vertrag kann 24 Monate Laufzeit haben, aber nur 12 Monate Preisgarantie — danach kann der Preis steigen, ohne dass Sie sofort kündigen können.</p>

{_inline_cta("Tarife mit Preisgarantie filtern?",
             "Bei CHECK24 können Sie nach Tarifen mit Preisgarantie filtern und auch deren Umfang prüfen.",
             "Tarife jetzt prüfen")}

<h2>Was nicht durch eine Preisgarantie geschützt ist</h2>
<ul>
  <li><strong>Bonusveränderungen</strong> — der Bonus gilt meist nur einmalig im ersten Jahr.</li>
  <li><strong>Vertragsablauf</strong> — nach Ende der Mindestlaufzeit kann sich der Tarif verändern.</li>
  <li><strong>Anbieterinsolvenz</strong> — fällt der Anbieter aus, übernimmt der Grundversorger.</li>
  <li><strong>Tarifwechsel des Anbieters</strong> — manche Anbieter ändern ihre Tarifstruktur, ohne die Garantie technisch zu verletzen.</li>
</ul>

<h2>Was passiert bei Preiserhöhung trotz Preisgarantie?</h2>
<p>Wenn ein Anbieter trotz vereinbarter Preisgarantie den Preis erhöht, ist das vertragswidrig. Sie können der Erhöhung widersprechen. Bei eingeschränkten Garantien dagegen ist eine Erhöhung der nicht-geschützten Bestandteile (z. B. Steuern) erlaubt.</p>
<p>Bei einer regulären Preiserhöhung haben Sie meist ein <strong>Sonderkündigungsrecht</strong>. Die Frist beträgt nach Mitteilung der Erhöhung typischerweise 14 Tage. Mehr dazu bei der <a href="https://www.verbraucherzentrale.de/" target="_blank" rel="noopener nofollow">Verbraucherzentrale</a>.</p>

<h2>Worauf Sie konkret achten sollten</h2>
<ul>
  <li><strong>Umfang der Preisgarantie</strong> — eingeschränkt oder umfassend? Steht im Tarifdatenblatt.</li>
  <li><strong>Laufzeit der Garantie</strong> — und wie sie zur Vertragslaufzeit passt.</li>
  <li><strong>Was passiert nach Ablauf</strong> — wird der Preis automatisch angepasst, wird verlängert, wird gekündigt?</li>
  <li><strong>Sonderkündigungsrecht</strong> — bei Preiserhöhung trotz Garantie oder nach Ablauf.</li>
</ul>

<h2>Fazit</h2>
<p>Eine Preisgarantie ist wertvoll — aber nur, wenn ihr Umfang klar ist. Eine eingeschränkte Garantie schützt einen Teil des Preises, eine umfassende Garantie den gesamten. Lesen Sie das Tarifdatenblatt genau, bevor Sie sich auf den Begriff „Preisgarantie“ verlassen.</p>
"""

    faq_pairs = [
        ("Was bedeutet Preisgarantie beim Strom?",
         "<p>Eine Zusage des Anbieters, den Preis für eine vereinbarte Zeit nicht zu erhöhen. Der genaue Umfang variiert je nach Tarif.</p>"),
        ("Was ist der Unterschied zwischen eingeschränkter und umfassender Preisgarantie?",
         "<p>Die eingeschränkte Preisgarantie schützt nur bestimmte Preisbestandteile (z. B. die Beschaffungskosten). Die umfassende Preisgarantie deckt den gesamten Endpreis ab, inklusive Steuern und Umlagen.</p>"),
        ("Gilt eine Preisgarantie für die gesamte Vertragslaufzeit?",
         "<p>Nicht immer. Vertragslaufzeit und Preisgarantie können unterschiedlich lang sein. Achten Sie auf beide Werte im Tarifdatenblatt.</p>"),
        ("Was passiert, wenn der Anbieter trotz Preisgarantie erhöht?",
         "<p>Eine Erhöhung trotz wirksamer Preisgarantie ist vertragswidrig. Bei eingeschränkten Garantien kann der Anbieter die nicht-geschützten Bestandteile (z. B. Steuern) jedoch weitergeben.</p>"),
        ("Habe ich bei einer Preiserhöhung Sonderkündigungsrecht?",
         "<p>In der Regel ja. Bei einer Preiserhöhung greift ein Sonderkündigungsrecht — typischerweise innerhalb von 14 Tagen ab Mitteilung. Details im Vertrag oder bei der Verbraucherzentrale.</p>"),
        ("Sind Tarife mit Preisgarantie teurer?",
         "<p>Tendenziell ja, vor allem solche mit umfassender Preisgarantie. Dafür haben Sie Planungssicherheit. Der Aufschlag lohnt sich, wenn Sie das Risiko von Preissteigerungen vermeiden möchten.</p>"),
    ]

    related = [
        ("/preisgarantie-strom/", "Preisgarantie beim Strom", "Hauptseite mit Details."),
        ("/stromtarif-vergleich/", "Stromtarife vergleichen", "Alle Vergleichskriterien."),
        ("/blog/stromtarif-mit-bonus/", "Stromtarif mit Bonus", "Bonus oft mit Preisgarantie kombiniert."),
        ("/stromtarif-verstehen/", "Stromtarif verstehen", "Glossar zu allen Fachbegriffen."),
    ]

    render_blog_post(
        slug="preisgarantie-stromtarif",
        category_label="Stromtarife verstehen",
        h1="Preisgarantie beim Stromtarif: Was wirklich geschützt ist",
        seo_title="Preisgarantie Stromtarif: Eingeschränkt oder umfassend?",
        description="Eingeschränkte oder umfassende Preisgarantie? Was geschützt ist, was nicht, und wie lange typische Garantien gelten. Worauf Sie vor Vertragsabschluss achten sollten.",
        lead="Eine Preisgarantie verspricht stabile Preise — aber nur teilweise. Wir erklären, was eingeschränkte und umfassende Preisgarantie genau bedeuten und worauf Sie achten sollten.",
        summary_html="<p>Eine Preisgarantie verspricht, dass der Strompreis für eine bestimmte Zeit nicht steigt. Die eingeschränkte Variante schützt nur Teile des Preises (z. B. Beschaffung). Die umfassende Variante deckt alle Bestandteile ab, inklusive Steuern und Umlagen. Achten Sie auf Umfang, Laufzeit und Bedingungen.</p>",
        body_html=body,
        faq_pairs=faq_pairs,
        related=related,
    )


# 8. /blog/stromanbieter-wechseln-nach-umzug/
def build_post_umzug():
    body = f"""<h2>Umzug: Was passiert mit dem Stromvertrag?</h2>
<p>Ein Umzug ist ein <strong>guter Anlass</strong>, den Stromvertrag zu prüfen. Es gibt zwei mögliche Wege: Den bestehenden Vertrag an die neue Adresse mitnehmen — oder gleich zu einem neuen Anbieter wechseln. Beides ist möglich, beides hat Vor- und Nachteile.</p>
<p>Wichtig zu wissen: Sie müssen aktiv handeln. Ohne Anmeldung beliefert Sie an der neuen Adresse der örtliche <strong>Grundversorger</strong> — meist zu höheren Tarifen als auf dem freien Markt.</p>

<h2>Variante 1: Bestehenden Vertrag mitnehmen</h2>
<p>Die meisten Anbieter erlauben einen Umzug innerhalb ihres Liefergebiets. Sie melden sich beim Anbieter mit der neuen Adresse, Zählernummer und Zählerstand. Der Vertrag wird übertragen.</p>
<p><strong>Vorteile:</strong></p>
<ul>
  <li>Keine neuen Bonus-Verhandlungen, kein neuer Vertrag.</li>
  <li>Stabile Bedingungen, falls Sie zufrieden waren.</li>
</ul>
<p><strong>Nachteile:</strong></p>
<ul>
  <li>Wenn Ihr Anbieter am neuen Wohnort nicht liefert, geht es nicht.</li>
  <li>Möglicherweise verpassen Sie bessere Tarife am neuen Wohnort.</li>
</ul>

<h2>Variante 2: Beim Umzug zu einem neuen Anbieter wechseln</h2>
<p>Der Umzug ist ein <strong>Sonderkündigungsgrund</strong>: Wenn Ihr aktueller Anbieter Sie am neuen Wohnort nicht beliefern kann, haben Sie ein Sonderkündigungsrecht. Auch wenn der Anbieter weiterhin liefert, ist ein Wechsel beim Umzug oft unkompliziert — Sie schließen einen neuen Vertrag mit der neuen Adresse ab, der alte Anbieter wird gekündigt.</p>
<p><strong>Vorteile:</strong></p>
<ul>
  <li>Marktüblicher Tarif statt eventuell alter Konditionen.</li>
  <li>Bonus für Neukunden möglich.</li>
  <li>Sie vermeiden die teurere Grundversorgung.</li>
</ul>
<p><strong>Nachteile:</strong></p>
<ul>
  <li>Vergleichs- und Wechselprozess kostet etwas Zeit.</li>
  <li>Bei Bonus-Tarifen Effektivpreis im Folgejahr beachten.</li>
</ul>

<h2>Welche Daten Sie für den Wechsel brauchen</h2>
<ul>
  <li><strong>Neue Adresse mit Postleitzahl</strong></li>
  <li><strong>Einzugsdatum</strong></li>
  <li><strong>Zählernummer</strong> — steht am Stromzähler, oft mit Buchstabenkürzel</li>
  <li><strong>Zählerstand am Einzugstag</strong> — wichtig für die Abgrenzung Vor- und Nachmieter</li>
  <li><strong>Jahresverbrauch in kWh</strong> oder Schätzung (siehe <a href="/stromverbrauch-kwh/">Stromverbrauch in kWh</a>)</li>
  <li><strong>Bankverbindung</strong> — für SEPA-Lastschrift</li>
  <li><strong>Name des aktuellen Anbieters</strong> (falls vorhanden) — für die Kündigungsübernahme</li>
</ul>

{_inline_cta("Tarife für die neue Adresse prüfen?",
             "Bei CHECK24 sehen Sie sofort, welche Tarife an Ihrer neuen Postleitzahl verfügbar sind.",
             "Stromtarife jetzt vergleichen")}

<h2>Wann sollte der Wechsel passieren?</h2>
<p>Idealerweise schließen Sie den neuen Vertrag <strong>1–3 Wochen vor dem Einzug</strong> ab. Der neue Anbieter beginnt dann die Belieferung pünktlich zum Einzugstag. Wer zu spät dran ist, landet automatisch beim Grundversorger und kann später wechseln.</p>
<p>Wichtig: Notieren Sie den <strong>Zählerstand am Einzugstag</strong>. Das ist Ihre Grundlage für die korrekte Abrechnung — sowohl gegenüber dem Vermieter, dem Vormieter, dem neuen Anbieter, als auch dem bisherigen Versorger.</p>

<h2>Strom anmelden — wer muss das tun?</h2>
<p>Die Anmeldung beim neuen Anbieter ist Aufgabe des Mieters/Eigentümers. Der Vermieter ist <strong>nicht</strong> verpflichtet, einen Stromvertrag für Sie abzuschließen. Auch der Vermieter darf in der Regel keinen Stromtarif für Sie aussuchen.</p>
<p>Wer am Einzugstag keinen aktiven Vertrag hat, wird automatisch in die Grundversorgung übernommen. Das ist eine gesetzliche Auffanglösung — meistens teurer als alternative Tarife.</p>

<h2>Was tun, wenn am Einzugstag noch kein Vertrag vorliegt?</h2>
<p>Nicht in Panik geraten — der Strom fließt trotzdem, weil der örtliche Grundversorger gesetzlich beliefern muss. Sie können dann in Ruhe vergleichen und wechseln. Die Kosten in der Grundversorgung sind aber meist höher, also lohnt der Wechsel zeitnah.</p>
<p>Mehr im Ratgeber <a href="/grundversorgung-wechseln/">Grundversorgung wechseln</a>.</p>

<h2>Häufige Fehler beim Umzug</h2>
<ul>
  <li><strong>Zählerstand nicht notiert</strong> — führt zu späteren Abrechnungsproblemen.</li>
  <li><strong>Zu spät an den Vertrag gedacht</strong> — landet erstmal in der teureren Grundversorgung.</li>
  <li><strong>Falsche Zählernummer</strong> — manche Zähler haben mehrere Nummern (technisch + abrechnungsbezogen).</li>
  <li><strong>Alten Vertrag nicht gekündigt</strong> — zahlen Sie doppelt, wenn der alte Anbieter weiter liefert.</li>
</ul>
"""

    faq_pairs = [
        ("Muss ich den alten Stromvertrag bei einem Umzug kündigen?",
         "<p>Wenn Ihr Anbieter Sie am neuen Wohnort beliefert, können Sie den Vertrag mitnehmen. Wenn nicht, haben Sie ein Sonderkündigungsrecht. Wer wechseln möchte, übernimmt die Kündigung in der Regel über den neuen Anbieter.</p>"),
        ("Was passiert, wenn ich beim Einzug keinen Strom-Vertrag habe?",
         "<p>Sie werden automatisch vom örtlichen Grundversorger beliefert. Strom haben Sie also auf jeden Fall. Die Grundversorgung ist aber meist teurer als alternative Tarife — ein Wechsel lohnt sich zeitnah.</p>"),
        ("Wann sollte ich den Wechsel anstoßen?",
         "<p>Etwa 1 bis 3 Wochen vor dem Einzug. So beginnt der neue Anbieter die Belieferung pünktlich zum Einzugsdatum.</p>"),
        ("Was passiert mit meinem alten Vertrag bei einem Umzug?",
         "<p>Wenn Sie den Vertrag nicht mitnehmen können oder wollen und Ihr Anbieter Sie am neuen Wohnort nicht beliefert, greift ein Sonderkündigungsrecht. Die Frist beträgt typischerweise 14 Tage ab Mitteilung des Umzugs.</p>"),
        ("Wer ist beim Umzug für den Stromvertrag verantwortlich?",
         "<p>Sie selbst. Der Vermieter ist nicht verpflichtet, einen Stromvertrag abzuschließen. Auch eine Vorgabe des Anbieters durch den Vermieter ist nicht zulässig.</p>"),
        ("Welche Daten brauche ich für den Stromanbieter-Wechsel beim Umzug?",
         "<p>Neue Adresse, Einzugsdatum, Zählernummer, Zählerstand am Einzugstag und idealerweise eine Schätzung des Jahresverbrauchs in kWh.</p>"),
    ]

    related = [
        ("/stromanbieter-bei-umzug/", "Stromanbieter bei Umzug", "Hauptseite zum Thema."),
        ("/grundversorgung-wechseln/", "Grundversorgung wechseln", "Falls Sie nach dem Umzug erstmal in der Grundversorgung sind."),
        ("/stromanbieter-wechseln/", "Stromanbieter wechseln", "Allgemeiner Wechselablauf."),
        ("/stromverbrauch-kwh/", "Stromverbrauch in kWh", "Richtwerte für die Tarifsuche."),
    ]

    render_blog_post(
        slug="stromanbieter-wechseln-nach-umzug",
        category_label="Umzug & Grundversorgung",
        h1="Stromanbieter wechseln nach Umzug: So gehen Sie vor",
        seo_title="Stromanbieter wechseln nach Umzug: Schritte und Fristen",
        description="Stromvertrag mitnehmen oder neu abschließen? Welche Daten Sie für den Wechsel beim Umzug brauchen und wie Sie die Grundversorgung vermeiden.",
        lead="Ein Umzug ist ein guter Moment, den Stromtarif zu prüfen. Wir zeigen, welche Optionen Sie haben, welche Daten Sie brauchen — und wie Sie die teure Grundversorgung vermeiden.",
        summary_html="<p>Bei einem Umzug haben Sie zwei Optionen: den bestehenden Stromvertrag mitnehmen (wenn der Anbieter am neuen Wohnort liefert) oder zu einem neuen Anbieter wechseln. Wer nicht aktiv handelt, landet automatisch beim Grundversorger — meist teurer als alternative Tarife. Wichtig: Zählerstand notieren, Wechsel 1-3 Wochen vor Einzug anstoßen.</p>",
        body_html=body,
        faq_pairs=faq_pairs,
        related=related,
    )


# =============================================================================
# MAIN
# =============================================================================
if __name__ == "__main__":
    # Erst alle Artikel-Pages bauen — Reihenfolge bestimmt auch die Reihenfolge im Index
    build_post_arbeitspreis()
    build_post_grundpreis()
    build_post_verbrauch_1()
    build_post_verbrauch_2()
    build_post_verbrauch_familie()
    build_post_bonus()
    build_post_preisgarantie()
    build_post_umzug()

    # Dann den Index — die Reihenfolge und Excerpts sind hier zentral definiert.
    posts = [
        {
            "slug": "was-ist-arbeitspreis-strom",
            "title": "Was ist der Arbeitspreis beim Strom?",
            "excerpt": "Der Preis pro kWh: Wie er sich zusammensetzt, warum er bei hohem Verbrauch entscheidend ist und worauf Sie achten sollten.",
            "category": "stromtarife-verstehen",
            "category_label": "Stromtarife verstehen",
            "date": TODAY,
        },
        {
            "slug": "was-ist-grundpreis-strom",
            "title": "Was ist der Grundpreis beim Strom?",
            "excerpt": "Die feste monatliche Komponente Ihrer Stromkosten — wann sie besonders ins Gewicht fällt und worauf Sie achten sollten.",
            "category": "stromtarife-verstehen",
            "category_label": "Stromtarife verstehen",
            "date": TODAY,
        },
        {
            "slug": "stromverbrauch-1-person",
            "title": "Stromverbrauch 1 Person: Übliche Richtwerte",
            "excerpt": "Wie viel Strom verbraucht ein Single? Richtwerte zwischen 1.300 und 2.500 kWh — und wo Singles realistisch sparen können.",
            "category": "stromkosten-sparen",
            "category_label": "Stromkosten sparen",
            "date": TODAY,
        },
        {
            "slug": "stromverbrauch-2-personen",
            "title": "Stromverbrauch 2 Personen: Übliche Richtwerte",
            "excerpt": "Was Paare typischerweise im Jahr verbrauchen — Einflussfaktoren, Spartipps und welcher Tarif zum Verbrauch passt.",
            "category": "stromkosten-sparen",
            "category_label": "Stromkosten sparen",
            "date": TODAY,
        },
        {
            "slug": "stromverbrauch-familie",
            "title": "Stromverbrauch Familie: Richtwerte für 3, 4, 5 Personen",
            "excerpt": "Familien verbrauchen 2.500 bis 6.000 kWh pro Jahr. Die größten Hebel und worauf Familien beim Tarif achten sollten.",
            "category": "stromkosten-sparen",
            "category_label": "Stromkosten sparen",
            "date": TODAY,
        },
        {
            "slug": "stromtarif-mit-bonus",
            "title": "Stromtarif mit Bonus: Worauf Sie achten sollten",
            "excerpt": "Sofortbonus, Neukundenbonus, Effektivpreis: Wie Boni wirklich wirken und wann sie sinnvoll sind.",
            "category": "stromtarife-verstehen",
            "category_label": "Stromtarife verstehen",
            "date": TODAY,
        },
        {
            "slug": "preisgarantie-stromtarif",
            "title": "Preisgarantie beim Stromtarif",
            "excerpt": "Eingeschränkt oder umfassend? Was eine Preisgarantie wirklich schützt — und wo Sie genau hinschauen sollten.",
            "category": "stromtarife-verstehen",
            "category_label": "Stromtarife verstehen",
            "date": TODAY,
        },
        {
            "slug": "stromanbieter-wechseln-nach-umzug",
            "title": "Stromanbieter wechseln nach Umzug",
            "excerpt": "Vertrag mitnehmen oder neu abschließen? Welche Daten Sie brauchen und wie Sie die teure Grundversorgung vermeiden.",
            "category": "umzug-grundversorgung",
            "category_label": "Umzug & Grundversorgung",
            "date": TODAY,
        },
    ]

    build_blog_index(posts)
    print("\nBlog: 1 Index + 8 Artikel erstellt.")
