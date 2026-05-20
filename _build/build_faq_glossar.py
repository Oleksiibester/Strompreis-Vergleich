"""Seiten 7-8: Stromtarif verstehen (Glossar), FAQ."""
import sys
sys.path.insert(0, '/home/claude/stromanbietervergleich/_build')
from templates import *


# =============================================================================
# 7. STROMTARIF VERSTEHEN (Glossar)
# =============================================================================
def build_verstehen():
    breadcrumb_items = [("Start", "/"), ("Stromtarif verstehen", "/stromtarif-verstehen/")]
    breadcrumb_html, breadcrumb_jsonld = render_breadcrumb(breadcrumb_items)

    head = render_head(
        title="Stromtarif verstehen: Begriffe einfach erklärt",
        description="Arbeitspreis, Grundpreis, Bonus, Preisgarantie, Grundversorgung — die wichtigsten Begriffe rund um den Stromtarif verständlich erklärt.",
        path="/stromtarif-verstehen/",
        extra_jsonld=[breadcrumb_jsonld],
    )

    body = f"""<body>
{render_header("/stromtarif-verstehen/")}
<main id="main">

  <header class="article-header">
    <div class="container-narrow">
      {breadcrumb_html}
      <h1>Stromtarif verstehen: Die wichtigsten Begriffe einfach erklärt</h1>
      <p class="lead">Strom­abrechnungen und Tarifbeschreibungen wimmeln von Fachbegriffen. Wir erklären sie hier knapp und verständlich — damit Sie beim Vergleich genau wissen, worauf Sie achten.</p>
    </div>
  </header>

  <section class="article-body">
    <div class="container-narrow">

      <div class="summary-box">
        <span class="summary-label">Kurz erklärt</span>
        <p>Ein Stromtarif setzt sich aus mehreren Bausteinen zusammen: Arbeitspreis (pro kWh), Grundpreis (fest pro Monat), oft Bonus (einmalig), Preisgarantie (für einen Zeitraum), Vertragslaufzeit und Kündigungsfrist. Wer diese Bausteine kennt, kann Tarife sinnvoll vergleichen — statt nur auf die Werbung im ersten Jahr zu schauen.</p>
      </div>

      <h2>Begriffe rund um den Stromtarif</h2>

      <dl class="glossary">

        <div class="glossary-item">
          <dt>Arbeitspreis</dt>
          <dd>Der Preis pro verbrauchter Kilowatt­stunde (kWh), meist in Cent angegeben. Multipliziert mit Ihrem Jahres­verbrauch ergibt er den verbrauchs­abhängigen Teil Ihrer Stromkosten. Beispiel: Bei einem Arbeitspreis von 30 ct/kWh und 3.000 kWh Jahresverbrauch sind das 900 € pro Jahr — vor Grundpreis und Bonus.</dd>
        </div>

        <div class="glossary-item">
          <dt>Grundpreis</dt>
          <dd>Ein fester monatlicher (oder jährlicher) Betrag, unabhängig vom Verbrauch. Er deckt vor allem die Kosten für Zähler, Abrechnung und Vertragsverwaltung. Bei niedrigem Verbrauch wirkt sich ein hoher Grundpreis stärker aus als bei hohem Verbrauch.</dd>
        </div>

        <div class="glossary-item">
          <dt>Abschlag</dt>
          <dd>Eine monatliche Vorauszahlung, geschätzt auf Basis Ihres erwarteten Jahres­verbrauchs. Am Jahresende rechnet der Anbieter ab: Wer weniger verbraucht hat, erhält Geld zurück oder kann den Abschlag senken; wer mehr verbraucht hat, zahlt nach.</dd>
        </div>

        <div class="glossary-item">
          <dt>Jahresverbrauch</dt>
          <dd>Die Strommenge, die Sie pro Jahr verbrauchen, gemessen in Kilowatt­stunden. Sie finden ihn auf Ihrer letzten Strom­abrechnung. Richtwerte: ca. 1.500 kWh (1 Person), 2.500 kWh (2 Personen), 3.500 kWh (3 Personen), 4.500 kWh (4 Personen).</dd>
        </div>

        <div class="glossary-item">
          <dt>Preisgarantie</dt>
          <dd>Eine Zusage des Anbieters, den Preis für einen bestimmten Zeitraum nicht zu erhöhen. Wichtig ist die Unterscheidung zwischen <strong>eingeschränkter</strong> Preisgarantie (gilt nur für den Beschaffungsteil; Steuern und Abgaben können sich ändern) und <strong>umfassender</strong> Preisgarantie (deckt mehr Bestandteile ab).</dd>
        </div>

        <div class="glossary-item">
          <dt>Vertragslaufzeit</dt>
          <dd>Die Mindestdauer, für die Sie den Vertrag eingehen — meist 12 oder 24 Monate. Während dieser Zeit ist eine ordentliche Kündigung in der Regel nicht möglich (Sonderkündigungsrechte bei Preiserhöhungen oder Umzug ausgenommen).</dd>
        </div>

        <div class="glossary-item">
          <dt>Kündigungsfrist</dt>
          <dd>Der Zeitraum, in dem Sie vor Vertragsende kündigen müssen, damit der Vertrag nicht automatisch verlängert wird. Übliche Fristen liegen bei 4 bis 6 Wochen. Achten Sie zusätzlich auf die Dauer der automatischen Verlängerung.</dd>
        </div>

        <div class="glossary-item">
          <dt>Bonus</dt>
          <dd>Eine einmalige Gutschrift, die der Anbieter im ersten Vertragsjahr gewährt. Boni gibt es als Sofortbonus (direkt nach Vertragsbeginn) oder als Neukundenbonus (am Ende des ersten Jahres). Beide reduzieren nur die Kosten im ersten Jahr — der reguläre Preis ab Jahr 2 ist unabhängig vom Bonus.</dd>
        </div>

        <div class="glossary-item">
          <dt>Neukundenbonus</dt>
          <dd>Ein spezieller Bonus, der nur Neukunden gewährt wird. Wechseln Sie zu einem Anbieter, bei dem Sie früher schon Kunde waren, kann dieser Bonus entfallen — prüfen Sie das im Kleingedruckten.</dd>
        </div>

        <div class="glossary-item">
          <dt>Grundversorgung</dt>
          <dd>Der gesetzlich festgelegte Standardtarif des örtlichen Grundversorgers. Wer keinen aktiven Stromvertrag hat (z. B. nach einem Umzug), wird automatisch in die Grundversorgung übernommen. Diese ist nicht günstig — meist deutlich teurer als alternative Tarife —, aber sie sichert, dass Sie nicht ohne Strom dastehen.</dd>
        </div>

        <div class="glossary-item">
          <dt>Ökostrom</dt>
          <dd>Strom aus erneuerbaren Energiequellen wie Wasserkraft, Wind, Sonne, Biomasse oder Geothermie. Die genauen Anforderungen unterscheiden sich je nach Tarif und Zertifikat. Mehr dazu im Ratgeber <a href="/oekostrom-vergleich/">Ökostrom Vergleich</a>.</dd>
        </div>

        <div class="glossary-item">
          <dt>Netzentgelt</dt>
          <dd>Der Anteil am Strompreis, der für die Nutzung der Strom­leitungen anfällt. Wird vom örtlichen Netzbetreiber festgelegt — unterscheidet sich also je nach Region. Deshalb sind Strompreise PLZ-abhängig.</dd>
        </div>

        <div class="glossary-item">
          <dt>EEG-Umlage / Konzessionsabgabe / Steuern</dt>
          <dd>Staatliche Bestandteile des Strompreises. Sie werden vom Anbieter eingezogen und weitergeleitet — er hat keinen direkten Einfluss darauf. Bei der Bewertung einer Preisgarantie ist deshalb wichtig, ob auch dieser Teil garantiert wird.</dd>
        </div>

        <div class="glossary-item">
          <dt>Zählerstand</dt>
          <dd>Der aktuelle Stand Ihres Stromzählers. Wird bei Anbieterwechsel und Umzug benötigt, damit die Verbrauchs­abrechnung korrekt gegen den vorigen Zeitraum abgegrenzt werden kann.</dd>
        </div>

        <div class="glossary-item">
          <dt>Zählernummer</dt>
          <dd>Die eindeutige Kennung Ihres Stromzählers. Sie steht auf dem Zähler selbst und wird beim Wechsel oder Umzug abgefragt.</dd>
        </div>

      </dl>

      {AFFILIATE_NOTICE_INLINE}

      <h2>Wie diese Begriffe zusammenspielen</h2>
      <p>Wenn Sie Tarife vergleichen, achten Sie nicht auf einen einzelnen Wert, sondern auf das Gesamtbild:</p>
      <ul>
        <li><strong>Jahreskosten = Arbeitspreis × Jahresverbrauch + Grundpreis × 12 − Bonus</strong></li>
        <li>Die <strong>Preisgarantie</strong> sagt aus, wie stabil dieser Preis ist.</li>
        <li>Die <strong>Vertragslaufzeit</strong> und <strong>Kündigungsfrist</strong> bestimmen, wie flexibel Sie bleiben.</li>
      </ul>
      <p>Wie Sie diese Kriterien in der Praxis abwägen, beschreibt unser Ratgeber <a href="/stromtarif-vergleich/">Stromtarif vergleichen</a>.</p>

      <div class="cta-inline">
        <div class="cta-inline-text">
          <h4>Begriffe geklärt — jetzt vergleichen</h4>
          <p>Mit dem Hintergrundwissen können Sie Tarife selbstständig einschätzen.</p>
        </div>
        <a class="btn btn-primary" href="{CHECK24_LINK}" rel="nofollow sponsored noopener" target="_blank">Stromtarife vergleichen {ICON_ARROW}</a>
      </div>

    </div>
  </section>

  {cta_box(
      "Bereit, Tarife zu vergleichen?",
      "Mit Verständnis der Tarifbestandteile lässt sich der Vergleich gezielter angehen. Geben Sie PLZ und Verbrauch beim Partner ein.",
      "Passenden Stromtarif finden"
  )}

</main>
{render_footer()}"""

    write_page("/stromtarif-verstehen/", head + body)


# =============================================================================
# 8. FAQ-Seite
# =============================================================================
def build_faq():
    breadcrumb_items = [("Start", "/"), ("FAQ", "/faq/")]
    breadcrumb_html, breadcrumb_jsonld = render_breadcrumb(breadcrumb_items)

    faq_pairs = [
        ("Was ist ein Stromanbieter Vergleich?",
         "<p>Ein Stromanbieter­vergleich zeigt Ihnen, welche Tarife für Ihre Postleitzahl und Ihren Jahresverbrauch verfügbar sind. Verglichen werden Anbieter, Tarife, Preise, Laufzeiten und Konditionen wie Preisgarantie oder Bonus.</p>"),
        ("Kostet der Vergleich etwas?",
         "<p>Nein. Der Vergleich beim Partner ist für Sie kostenlos. Auch der spätere Abschluss eines Tarifs kostet Sie nicht mehr, weil ein Vergleichsportal genutzt wurde.</p>"),
        ("Verkauft strompreis-vergleich.de selbst Strom?",
         "<p>Nein. Wir sind ein Ratgeber­portal und kein Stromanbieter. Wir erklären Tarife und Begriffe und verweisen für den eigentlichen Vergleich auf unseren externen Partner.</p>"),
        ("Wo findet der eigentliche Abschluss statt?",
         "<p>Der Abschluss eines Stromtarifs erfolgt immer direkt beim ausgewählten Versorger — entweder über die Vergleichsseite des Partners oder über die Website des Anbieters.</p>"),
        ("Warum wird CHECK24 als Partnerlink genutzt?",
         "<p>Wir arbeiten mit einem etablierten Vergleichsportal zusammen, damit Sie Zugriff auf eine breite Tariflandschaft erhalten. Der Vergleich erfolgt direkt dort — am Tarif ändert sich für Sie nichts.</p>"),
        ("Welche Angaben brauche ich für den Stromvergleich?",
         "<p>Postleitzahl und ungefährer Jahresverbrauch in kWh genügen. Für den späteren Wechsel kommen Zählernummer, Zählerstand und Bankverbindung dazu.</p>"),
        ("Was ist der Arbeitspreis?",
         "<p>Der Preis pro verbrauchter Kilowatt­stunde, meist in Cent. Multipliziert mit Ihrem Jahresverbrauch ergibt er den verbrauchsabhängigen Teil Ihrer Stromkosten.</p>"),
        ("Was ist der Grundpreis?",
         "<p>Ein fester monatlicher (oder jährlicher) Betrag, unabhängig von Ihrem Verbrauch. Er deckt unter anderem Kosten für Zähler und Vertragsverwaltung.</p>"),
        ("Was bedeutet Preisgarantie?",
         "<p>Eine Zusage des Anbieters, den Preis für eine festgelegte Zeit nicht zu erhöhen. Unterschieden wird zwischen eingeschränkter Preisgarantie (gilt nur für bestimmte Preisbestandteile) und umfassender Preisgarantie.</p>"),
        ("Was bedeutet Mindestvertragslaufzeit?",
         "<p>Die Mindestdauer, für die Sie den Vertrag eingehen — meist 12 oder 24 Monate. Während dieser Zeit ist eine ordentliche Kündigung in der Regel nicht möglich.</p>"),
        ("Kann ich bei Umzug den Anbieter wechseln?",
         "<p>Ja. Ein Umzug ist ein guter Anlass für einen Wechsel. Liefert Ihr Anbieter an der neuen Adresse nicht, besteht oft ein Sonderkündigungsrecht. Mehr dazu im Ratgeber <a href=\"/stromanbieter-bei-umzug/\">Stromanbieter bei Umzug</a>.</p>"),
        ("Was ist Grundversorgung?",
         "<p>Der gesetzlich festgelegte Standardtarif des örtlichen Grundversorgers. Wer keinen aktiven Stromvertrag hat, wird automatisch in die Grundversorgung übernommen. Sie ist teurer als alternative Tarife, sichert aber die Strom­versorgung.</p>"),
        ("Sollte ich nur nach Bonus sortieren?",
         "<p>Nein. Boni fallen einmalig im ersten Jahr an und sagen wenig über die laufenden Kosten aus. Achten Sie zusätzlich auf den Arbeitspreis, den Grundpreis und die Bedingungen ab dem zweiten Vertragsjahr.</p>"),
        ("Ist Ökostrom immer teurer?",
         "<p>Nein. Es gibt günstige Ökostromtarife. Tarife mit strengen Zusätzlichkeits­kriterien können allerdings teurer sein, weil der Anbieter mehr in den Ausbau erneuerbarer Energien investiert.</p>"),
        ("Wie erkenne ich einen seriösen Tarif?",
         "<p>Achten Sie auf transparente Preise (Arbeitspreis und Grundpreis getrennt ausgewiesen), eine sinnvolle Vertragslaufzeit, eine klare Preisgarantie und nachvollziehbare Kundenbewertungen. Tarife mit Vorkasse oder Kaution sollten Sie kritisch prüfen.</p>"),
        ("Wie lange dauert der Wechsel?",
         "<p>In der Regel zwei bis sechs Wochen. Der neue Anbieter koordiniert den Wechsel­termin mit dem alten Versorger. Ihr Strom fließt während des gesamten Vorgangs ohne Unterbrechung.</p>"),
        ("Muss ich selbst kündigen?",
         "<p>In den meisten Fällen übernimmt der neue Anbieter die Kündigung. Ausnahmen können bei Grundversorgung und bestimmten Sondertarifen bestehen — prüfen Sie die Angaben im Wechselantrag.</p>"),
        ("Gibt es ein Sonderkündigungsrecht?",
         "<p>Ja, in zwei häufigen Fällen: bei einer Preiserhöhung Ihres aktuellen Anbieters und beim Umzug, wenn der Anbieter Sie am neuen Wohnort nicht beliefern kann. Die Frist beträgt meist 14 Tage ab Mitteilung.</p>"),
    ]
    faq_jsonld = render_faq_jsonld(faq_pairs)

    head = render_head(
        title="FAQ: Häufige Fragen zum Stromanbieter Vergleich",
        description="Antworten auf die wichtigsten Fragen rund um Stromtarif, Anbieterwechsel, Grundversorgung, Preisgarantie, Bonus und Ökostrom.",
        path="/faq/",
        extra_jsonld=[breadcrumb_jsonld, faq_jsonld],
    )

    body = f"""<body>
{render_header("/faq/")}
<main id="main">

  <header class="article-header">
    <div class="container-narrow">
      {breadcrumb_html}
      <h1>FAQ — Häufig gestellte Fragen</h1>
      <p class="lead">Antworten auf die Fragen, die uns am häufigsten begegnen — rund um Vergleich, Wechsel, Tarifdetails und unsere Rolle als Ratgeberportal.</p>
    </div>
  </header>

  <section class="section">
    <div class="container-narrow">
      <div class="faq-list">
"""
    for q, a in faq_pairs:
        body += f'''        <details class="faq-item">
          <summary>{html_escape(q)}</summary>
          <div class="faq-answer">{a}</div>
        </details>
'''
    body += f"""      </div>
      {AFFILIATE_NOTICE_INLINE}
    </div>
  </section>

  {cta_box(
      "Bereit für den Tarifvergleich?",
      "Geben Sie beim Partnervergleich Ihre Postleitzahl und Ihren Jahresverbrauch ein und vergleichen Sie passende Tarife.",
      "Jetzt Stromtarife vergleichen"
  )}

</main>
{render_footer()}"""

    write_page("/faq/", head + body)


if __name__ == "__main__":
    build_verstehen()
    build_faq()
