"""Neue SEO-Unterseiten:
- /grundversorgung-wechseln/
- /preisgarantie-strom/
- /bonus-stromtarif/
- /arbeitspreis-grundpreis/
- /stromverbrauch-kwh/
"""
import sys
sys.path.insert(0, '/home/claude/stromanbietervergleich/_build')
from templates import *

TODAY = "2026-05-17"


# =============================================================================
# 1. GRUNDVERSORGUNG WECHSELN
# =============================================================================
def build_grundversorgung_wechseln():
    path = "/grundversorgung-wechseln/"
    breadcrumb_items = [("Start", "/"), ("Grundversorgung wechseln", path)]
    breadcrumb_html, breadcrumb_jsonld = render_breadcrumb(breadcrumb_items)

    faq_pairs = [
        ("Was ist die Grundversorgung?",
         "<p>Die Grundversorgung ist der gesetzlich vorgeschriebene Standardtarif des örtlichen Grundversorgers. Wer keinen aktiven Stromvertrag mit einem Anbieter abgeschlossen hat — zum Beispiel direkt nach einem Umzug — bezieht Strom automatisch in der Grundversorgung.</p>"),
        ("Ist die Grundversorgung teuer?",
         "<p>In der Regel ja. Grundversorgungstarife sind häufig teurer als alternative Tarife auf dem freien Markt. Konkrete Preise hängen jedoch vom örtlichen Grundversorger ab und sollten direkt geprüft werden.</p>"),
        ("Wie schnell kann ich aus der Grundversorgung wechseln?",
         "<p>Die Kündigungsfrist in der Grundversorgung beträgt gesetzlich zwei Wochen. Oft koordiniert der neue Anbieter den Wechsel automatisch — Sie müssen sich nur für einen passenden Tarif entscheiden.</p>"),
        ("Bleibt mein Strom während des Wechsels an?",
         "<p>Ja. Die Stromversorgung ist gesetzlich auch während eines Anbieterwechsels gesichert. Falls ein Wechselvertrag nicht zustande kommt, beliefert weiterhin der örtliche Grundversorger.</p>"),
        ("Was brauche ich für den Wechsel aus der Grundversorgung?",
         "<p>Postleitzahl, ungefährer Jahresverbrauch in kWh, Zählernummer und der Name des aktuellen Grundversorgers. Diese Angaben werden im Wechselantrag des neuen Anbieters abgefragt.</p>"),
    ]
    faq_jsonld = render_faq_jsonld(faq_pairs)
    article_ld = article_jsonld(
        headline="Grundversorgung wechseln: Wann ein Tarifcheck sinnvoll ist",
        description="So funktioniert der Wechsel aus der Strom-Grundversorgung — Fristen, Schritte und worauf Sie achten sollten.",
        path=path,
        date_published=TODAY,
    )

    head = render_head(
        title="Grundversorgung wechseln: So funktioniert der Tarifwechsel",
        description="Grundversorgung kündigen und zu einem günstigeren Stromtarif wechseln — Fristen, Ablauf und Tipps. Vergleich über CHECK24.",
        path=path,
        extra_jsonld=[breadcrumb_jsonld, faq_jsonld, article_ld],
    )

    summary = "<p>Wer keinen aktiven Stromvertrag hat, wird vom örtlichen Grundversorger beliefert — meist zu höheren Preisen. Ein Wechsel ist mit kurzer Frist möglich und reduziert oft die laufenden Stromkosten. Für den Vergleich genügen Postleitzahl und Jahresverbrauch.</p>"

    body = f"""<body>
{render_header(path)}
<main id="main">

  {article_header(
      eyebrow="Grundversorgung",
      h1="Grundversorgung wechseln: Wann ein Tarifcheck sinnvoll ist",
      lead="So funktioniert der Wechsel aus der Grundversorgung in einen alternativen Stromtarif. Mit Erklärung zu Fristen, Ablauf und Schritten.",
      breadcrumb_html=breadcrumb_html,
      date_iso=TODAY,
  )}

  <section class="article-body">
    <div class="container-narrow">
      {kurz_erklaert(summary)}

      <h2>Was bedeutet Grundversorgung beim Strom?</h2>
      <p>Die Grundversorgung ist der gesetzlich geregelte Auffangtarif für Haushalte ohne aktiven Stromvertrag. Verantwortlich ist der jeweilige Grundversorger des Netzgebiets — meist das größte regionale Energieunternehmen. Wer in eine Wohnung zieht und nichts unternimmt, landet automatisch dort.</p>
      <p>Das ist im Energiewirtschaftsgesetz so vorgesehen, damit niemand ohne Strom dasteht. Die Grundversorgung erfüllt also einen wichtigen Zweck — sie ist aber selten der günstigste verfügbare Tarif.</p>

      {cta_inline(
          "Tarif jetzt einordnen",
          "Mit Postleitzahl und Jahresverbrauch sehen Sie bei CHECK24, welche Tarife in Ihrer Region als Alternative verfügbar sind.",
          "Tarife bei CHECK24 prüfen"
      )}

      <h2>Wann ist ein Wechsel aus der Grundversorgung sinnvoll?</h2>
      <p>Ein Wechsel kann sich in diesen Fällen anbieten:</p>
      <ul class="checklist">
        <li>Sie sind kürzlich umgezogen und werden automatisch vom Grundversorger beliefert.</li>
        <li>Ihr letzter Vertrag ist ausgelaufen und Sie sind in die Grundversorgung gerutscht.</li>
        <li>Sie haben den Grundversorgertarif seit mehreren Jahren — ohne ihn je zu prüfen.</li>
        <li>Ihre letzte Stromrechnung war deutlich höher als erwartet.</li>
      </ul>
      <p>Wichtig: Eine pauschale Aussage „Wechsel lohnt immer" gibt es nicht. Was ein günstiger Tarif ist, hängt von Region, Verbrauch und aktuellen Marktbedingungen ab. Ein Vergleich zeigt, ob in Ihrer Postleitzahl überhaupt günstigere Alternativen verfügbar sind.</p>

      <h2>Welche Frist gilt für die Kündigung?</h2>
      <p>Die Kündigungsfrist in der Grundversorgung beträgt nach gängiger Auslegung zwei Wochen. In der Praxis übernimmt der neue Anbieter die Kündigung beim bisherigen Grundversorger — Sie müssen meist nichts Eigenes unternehmen.</p>
      <p>Bei Tarifen außerhalb der Grundversorgung gelten andere Fristen, oft mehrere Monate. Bei einer Preiserhöhung gibt es ein Sonderkündigungsrecht — siehe <a href="/preisgarantie-strom/">Preisgarantie beim Strom</a>.</p>

      <h2>So läuft der Wechsel ab</h2>
      <ol class="checklist">
        <li>Postleitzahl und Jahresverbrauch (in kWh) bereithalten — Verbrauch steht auf der letzten Abrechnung.</li>
        <li>Bei CHECK24 die verfügbaren Tarife für Ihre Region einsehen und Tarifdetails prüfen.</li>
        <li>Wunschtarif auswählen und Wechselantrag online ausfüllen.</li>
        <li>Der neue Anbieter kündigt beim Grundversorger und meldet den Wechsel beim Netzbetreiber.</li>
        <li>Stromfluss läuft ohne Unterbrechung weiter — der Wechsel dauert in der Regel zwei bis sechs Wochen.</li>
      </ol>

      <h2>Worauf Sie beim neuen Tarif achten sollten</h2>
      <p>Auch ein Tarif außerhalb der Grundversorgung kann ungünstige Details haben. Prüfen Sie:</p>
      <ul class="checklist">
        <li><strong>Arbeitspreis und Grundpreis</strong> getrennt — beide ergeben zusammen die Jahreskosten. <a href="/arbeitspreis-grundpreis/">Mehr dazu im Detail</a>.</li>
        <li><strong>Vertragslaufzeit</strong> — kürzere Laufzeiten (12 Monate) bieten mehr Flexibilität.</li>
        <li><strong>Preisgarantie</strong> — Umfang und Dauer prüfen. <a href="/preisgarantie-strom/">Was Preisgarantie wirklich bedeutet</a>.</li>
        <li><strong>Bonus</strong> — Boni reduzieren oft nur das erste Jahr. <a href="/bonus-stromtarif/">Bonus-Fallen verstehen</a>.</li>
        <li><strong>Kündigungsfrist und Verlängerung</strong> — damit Sie nicht ungewollt im nächsten Jahr feststecken.</li>
      </ul>

      {related_links_box(
          "Weiterführende Themen",
          [
              ("/stromanbieter-wechseln/", "Stromanbieter wechseln", "Ausführliche Anleitung für den Anbieterwechsel"),
              ("/stromtarif-vergleich/", "Stromtarife vergleichen", "Worauf Sie beim Tarifvergleich achten sollten"),
              ("/stromtarif-verstehen/", "Stromtarif verstehen", "Glossar der wichtigsten Begriffe"),
          ]
      )}

      {AFFILIATE_NOTICE_INLINE}

      {sources_box([
          ("https://www.verbraucherzentrale.de/wissen/energie/anbieterwechsel-und-tarife",
           "Verbraucherzentrale — Anbieterwechsel und Tarife"),
          ("https://www.bundesnetzagentur.de/DE/Vportal/Energie/Stromversorgung/start.html",
           "Bundesnetzagentur — Stromversorgung"),
      ])}

    </div>
  </section>

  {render_faq_section(faq_pairs, "Häufig gestellte Fragen zur Grundversorgung")}

  {final_cta(
      title="Bereit, einen Alternativtarif zu prüfen?",
      text="Geben Sie bei CHECK24 Postleitzahl und Jahresverbrauch ein und sehen Sie, welche Tarife verfügbar sind.",
      button="Jetzt bei CHECK24 prüfen"
  )}

</main>
{render_footer()}"""

    write_page(path, head + body)


# =============================================================================
# 2. PREISGARANTIE STROM
# =============================================================================
def build_preisgarantie_strom():
    path = "/preisgarantie-strom/"
    breadcrumb_items = [("Start", "/"), ("Preisgarantie", path)]
    breadcrumb_html, breadcrumb_jsonld = render_breadcrumb(breadcrumb_items)

    faq_pairs = [
        ("Was bedeutet Preisgarantie beim Strom?",
         "<p>Eine Preisgarantie ist die Zusage des Anbieters, den Tarifpreis für eine festgelegte Zeitspanne nicht zu erhöhen. Sie kann sich aber je nach Tarif auf unterschiedliche Preisbestandteile beziehen — und nicht jede Preisgarantie deckt alle Bestandteile ab.</p>"),
        ("Was ist eine eingeschränkte Preisgarantie?",
         "<p>Bei der eingeschränkten Preisgarantie ist nur ein Teil des Strompreises festgeschrieben — meistens der Energieanteil. Steuern, Abgaben und Netzentgelte können sich trotz Garantie verändern und an den Kunden weitergegeben werden.</p>"),
        ("Was ist eine umfassende Preisgarantie?",
         "<p>Eine umfassende oder vollständige Preisgarantie deckt den gesamten Strompreis ab — inklusive Steuern, Abgaben und Netzentgelten. Sie ist seltener und oft an höhere Tarife geknüpft.</p>"),
        ("Wie lange gilt eine Preisgarantie üblicherweise?",
         "<p>Üblich sind 12 oder 24 Monate. Manche Tarife bieten kürzere oder längere Garantien — der Zeitraum sollte in den Tarifbedingungen klar genannt sein.</p>"),
        ("Kann ich kündigen, wenn der Anbieter den Preis erhöht?",
         "<p>Bei einer Preiserhöhung haben Verbraucher in der Regel ein Sonderkündigungsrecht. Die Frist ist meist 14 Tage ab Mitteilung des neuen Preises. Prüfen Sie das Schreiben Ihres Anbieters sorgfältig.</p>"),
    ]
    faq_jsonld = render_faq_jsonld(faq_pairs)
    article_ld = article_jsonld(
        headline="Preisgarantie beim Strom: Was sie wirklich bedeutet",
        description="Eingeschränkte versus umfassende Preisgarantie beim Strom verständlich erklärt — mit Hinweisen zum Vergleich.",
        path=path,
        date_published=TODAY,
    )

    head = render_head(
        title="Preisgarantie Strom: Eingeschränkt vs. umfassend erklärt",
        description="Preisgarantie beim Strom verständlich erklärt. Unterschied eingeschränkt vs. umfassend, Laufzeiten, Sonderkündigungsrecht.",
        path=path,
        extra_jsonld=[breadcrumb_jsonld, faq_jsonld, article_ld],
    )

    summary = "<p>Eine Preisgarantie ist die Zusage des Stromanbieters, den Tarif für eine festgelegte Zeit nicht zu erhöhen. Wichtig ist der Umfang: Eine eingeschränkte Preisgarantie schützt nur einen Teil des Preises. Eine umfassende Preisgarantie deckt alle Bestandteile ab — auch Steuern und Netzentgelte. Beim Tarifvergleich sollte beides genau geprüft werden.</p>"

    body = f"""<body>
{render_header(path)}
<main id="main">

  {article_header(
      eyebrow="Vertragsdetails",
      h1="Preisgarantie beim Strom: Was sie wirklich bedeutet",
      lead="Eingeschränkte oder umfassende Preisgarantie — der Unterschied entscheidet, wie viel Schutz der Tarif tatsächlich bietet.",
      breadcrumb_html=breadcrumb_html,
      date_iso=TODAY,
  )}

  <section class="article-body">
    <div class="container-narrow">
      {kurz_erklaert(summary)}

      <h2>Was ist eine Preisgarantie?</h2>
      <p>Eine Preisgarantie ist eine vertragliche Zusage Ihres Stromanbieters, den Tarifpreis für einen festgelegten Zeitraum nicht zu erhöhen. Sie soll Verbrauchern Planungssicherheit geben — vor allem in Zeiten, in denen sich Energiepreise schnell ändern können.</p>
      <p>Allerdings ist „Preisgarantie" nicht gleich „Preisgarantie". Der Begriff wird in unterschiedlichen Tarifen unterschiedlich ausgelegt. Das wichtigste Unterscheidungsmerkmal ist der Umfang.</p>

      <h2>Eingeschränkte Preisgarantie</h2>
      <p>Bei der eingeschränkten Preisgarantie ist nur ein Teil des Strompreises festgeschrieben — typischerweise der Energieanteil, also der reine Beschaffungspreis. Andere Bestandteile bleiben veränderlich:</p>
      <ul>
        <li>Steuern (Umsatzsteuer, Stromsteuer)</li>
        <li>Gesetzliche Abgaben und Umlagen</li>
        <li>Netzentgelte</li>
        <li>Konzessionsabgaben</li>
      </ul>
      <p>Steigen diese Bestandteile, kann der Anbieter die Erhöhung weitergeben — trotz Garantie. Das bedeutet: Eine eingeschränkte Preisgarantie schützt nicht vor allen Preiserhöhungen.</p>

      <h2>Umfassende (vollständige) Preisgarantie</h2>
      <p>Eine umfassende Preisgarantie sichert den Gesamtpreis pro kWh — inklusive aller Steuern, Abgaben und Netzentgelte. Steigen einzelne Bestandteile, trägt das der Anbieter. Diese Garantieform ist seltener, weil sie für den Anbieter ein höheres Risiko bedeutet, und oft an etwas höhere Grundpreise geknüpft.</p>

      {cta_inline(
          "Tarife mit Preisgarantie filtern",
          "Beim CHECK24-Vergleich lässt sich gezielt nach Tarifen mit Preisgarantie sortieren — wählen Sie den Filter, der zu Ihrer Situation passt.",
          "Stromvergleich starten"
      )}

      <h2>Welche Laufzeit ist typisch?</h2>
      <p>Üblich sind Preisgarantien von 12 oder 24 Monaten. Manche Tarife bieten kürzere Zeiträume (z. B. 6 Monate) oder längere (z. B. 36 Monate). Wichtig: Die Dauer der Preisgarantie ist nicht zwangsläufig identisch mit der Vertragslaufzeit. Tarife können eine 12-monatige Preisgarantie und gleichzeitig eine 24-monatige Mindestvertragslaufzeit haben.</p>

      <h2>Was passiert nach Ablauf der Preisgarantie?</h2>
      <p>Nach Ablauf der Preisgarantie kann der Anbieter den Preis erhöhen — ohne dass Sie automatisch kündigen können, solange die Mindestvertragslaufzeit weiterläuft. Achten Sie deshalb darauf, ob Preisgarantie und Vertragslaufzeit übereinstimmen.</p>

      <h2>Sonderkündigungsrecht bei Preiserhöhung</h2>
      <p>Erhöht der Anbieter den Preis innerhalb der Garantiezeit oder nach deren Ablauf während der Vertragslaufzeit, haben Verbraucher in der Regel ein <strong>Sonderkündigungsrecht</strong>. Die Frist beträgt häufig 14 Tage ab Mitteilung des neuen Preises.</p>
      <p>Lesen Sie das Schreiben Ihres Anbieters genau und prüfen Sie die genaue Frist. Allgemeine Hinweise dazu finden Sie zum Beispiel bei der <a href="https://www.verbraucherzentrale.de" rel="nofollow noopener" target="_blank">Verbraucherzentrale</a> — für Detailfragen kann eine Beratungsstelle helfen.</p>

      <h2>Worauf Sie beim Vergleich achten sollten</h2>
      <ul class="checklist">
        <li>Steht in den Tarifdetails klar, welche Preisgarantie geboten wird (eingeschränkt oder umfassend)?</li>
        <li>Wie lange gilt sie?</li>
        <li>Stimmt die Garantiedauer mit der Vertragslaufzeit überein?</li>
        <li>Gibt es eine Möglichkeit zum Sonderkündigungsrecht?</li>
        <li>Wie hoch wäre der Preis ohne Preisgarantie (zum Vergleich)?</li>
      </ul>

      {related_links_box(
          "Weiterführende Themen",
          [
              ("/stromtarif-vergleich/", "Stromtarife vergleichen", "Alle Kriterien für den Tarifvergleich"),
              ("/bonus-stromtarif/", "Bonus beim Stromtarif", "Bonus-Fallen und der zweite Vertragsjahres-Effekt"),
              ("/stromtarif-verstehen/", "Stromtarif verstehen", "Begriffe verständlich erklärt"),
          ]
      )}

      {AFFILIATE_NOTICE_INLINE}

      {sources_box([
          ("https://www.verbraucherzentrale.de/wissen/energie/anbieterwechsel-und-tarife",
           "Verbraucherzentrale — Anbieterwechsel und Tarife"),
          ("https://www.bundesnetzagentur.de/DE/Vportal/Energie/Stromversorgung/start.html",
           "Bundesnetzagentur — Stromversorgung"),
      ])}

    </div>
  </section>

  {render_faq_section(faq_pairs, "Häufige Fragen zur Preisgarantie")}

  {final_cta(
      title="Tarife mit passender Preisgarantie finden",
      text="Geben Sie Postleitzahl und Jahresverbrauch ein und vergleichen Sie Tarife mit klarer Preisgarantie.",
      button="Jetzt bei CHECK24 prüfen"
  )}

</main>
{render_footer()}"""

    write_page(path, head + body)


# =============================================================================
# 3. BONUS-STROMTARIF
# =============================================================================
def build_bonus_stromtarif():
    path = "/bonus-stromtarif/"
    breadcrumb_items = [("Start", "/"), ("Bonus beim Stromtarif", path)]
    breadcrumb_html, breadcrumb_jsonld = render_breadcrumb(breadcrumb_items)

    faq_pairs = [
        ("Was ist ein Sofortbonus?",
         "<p>Ein Sofortbonus wird kurz nach Vertragsbeginn ausgezahlt — meist nach 60 bis 90 Tagen. Er reduziert die Kosten im ersten Jahr, hat aber keinen Einfluss auf den Tarif im zweiten Jahr.</p>"),
        ("Was ist ein Neukundenbonus?",
         "<p>Ein Neukundenbonus (manchmal auch Treuebonus) wird am Ende des ersten Vertragsjahres gutgeschrieben. Bedingung: Der Vertrag muss bis dahin bestehen.</p>"),
        ("Warum ist Bonus nicht gleich Bonus?",
         "<p>Boni sind einmalig. Sie senken die Kosten im ersten Jahr — danach gilt der reguläre Tarif, der oft deutlich höher liegt. Wer im zweiten Jahr nicht erneut prüft, zahlt manchmal mehr als ohne Bonus-Tarif.</p>"),
        ("Wann verfällt ein Bonus?",
         "<p>Wenn der Vertrag vor der Bonus-Auszahlung gekündigt wird oder wenn vertragliche Bedingungen nicht erfüllt sind (z. B. termingerechte Zahlung, Mindestlaufzeit). Lesen Sie die Bonusbedingungen vor Abschluss.</p>"),
        ("Wonach sollte ich beim Vergleich sortieren?",
         "<p>Nicht nur nach dem höchsten Bonus. Aussagekräftiger ist der Effektivpreis im ersten und vor allem im zweiten Jahr. CHECK24 zeigt diese Berechnung in den Tarifdetails an.</p>"),
    ]
    faq_jsonld = render_faq_jsonld(faq_pairs)
    article_ld = article_jsonld(
        headline="Bonus beim Stromtarif: Wann er sich lohnt — und wann nicht",
        description="Sofortbonus, Neukundenbonus und der zweite Vertragsjahres-Effekt — worauf Sie bei Bonus-Tarifen achten sollten.",
        path=path,
        date_published=TODAY,
    )

    head = render_head(
        title="Bonus beim Stromtarif: Worauf Sie achten sollten",
        description="Sofortbonus und Neukundenbonus im Stromtarif erklärt. Wie der Bonus den Preis im 1. vs. 2. Jahr beeinflusst — Tipps zum Vergleich.",
        path=path,
        extra_jsonld=[breadcrumb_jsonld, faq_jsonld, article_ld],
    )

    summary = "<p>Boni machen Stromtarife im ersten Jahr günstig — danach gilt aber der reguläre Preis, der oft höher liegt. Wer nur nach dem Bonus sortiert, wählt nicht zwangsläufig den günstigsten Tarif. Aussagekräftiger ist der Effektivpreis im ersten und zweiten Jahr.</p>"

    body = f"""<body>
{render_header(path)}
<main id="main">

  {article_header(
      eyebrow="Tarifdetails",
      h1="Bonus beim Stromtarif: Warum der günstigste Tarif nicht immer der beste ist",
      lead="Sofortbonus, Neukundenbonus, Treuebonus — alle senken die Kosten im ersten Jahr. Was im zweiten Jahr passiert, ist oft entscheidender.",
      breadcrumb_html=breadcrumb_html,
      date_iso=TODAY,
  )}

  <section class="article-body">
    <div class="container-narrow">
      {kurz_erklaert(summary)}

      <h2>Was sind Boni beim Stromtarif?</h2>
      <p>Boni sind einmalige Gutschriften, die ein Stromanbieter Neukunden zu Beginn oder am Ende des ersten Vertragsjahres gewährt. Sie reduzieren die Kosten im ersten Jahr — manchmal deutlich. Es gibt verschiedene Arten:</p>
      <ul>
        <li><strong>Sofortbonus</strong> — wird kurz nach Vertragsbeginn ausgezahlt, meist nach 60–90 Tagen.</li>
        <li><strong>Neukundenbonus</strong> — wird am Ende des ersten Vertragsjahres gutgeschrieben.</li>
        <li><strong>Wechselbonus / Treuebonus</strong> — Begriffe, die je nach Anbieter unterschiedlich verwendet werden, oft aber für ähnliche Modelle stehen.</li>
      </ul>
      <p>Boni sind ein Marketing-Instrument: Sie machen Tarife im ersten Jahr attraktiv und beeinflussen die Reihenfolge in Vergleichsportalen.</p>

      <h2>Der entscheidende Punkt: zweites Jahr</h2>
      <p>Ein Bonus gilt einmalig. Im zweiten Vertragsjahr greift der reguläre Tarifpreis — der oft deutlich höher liegt als der Bonus-bereinigte Effektivpreis im ersten Jahr.</p>
      <p>Wenn der Bonus nicht erneuert wird (was die Regel ist) und Sie nicht aktiv wechseln, kann der zweite Vertragsjahres-Preis das vermeintliche Schnäppchen relativieren — oder sogar teurer machen als ein durchschnittlicher Tarif ohne Bonus.</p>

      <h3>Beispielrechnung (illustrativ, keine konkreten Tarife)</h3>
      <p>Angenommen, Tarif A hat einen Bonus von 200 Euro und einen regulären Jahrespreis von 1.500 Euro. Tarif B hat keinen Bonus und einen Jahrespreis von 1.350 Euro.</p>
      <ul>
        <li>Tarif A im Jahr 1 effektiv: 1.500 − 200 = 1.300 Euro</li>
        <li>Tarif A im Jahr 2: 1.500 Euro (kein Bonus mehr)</li>
        <li>Tarif B im Jahr 1: 1.350 Euro</li>
        <li>Tarif B im Jahr 2: 1.350 Euro</li>
      </ul>
      <p>Über zwei Jahre: Tarif A = 2.800 Euro, Tarif B = 2.700 Euro. Trotz hohem Bonus ist Tarif B insgesamt günstiger — wenn Sie nicht wechseln. Konkrete Zahlen Ihrer Tarife sehen Sie nur beim aktuellen Vergleich.</p>

      {cta_inline(
          "Tarif jetzt einordnen",
          "Vergleichen Sie Tarife bei CHECK24 mit aktueller Berechnung für Jahr 1 und Jahr 2 — so sehen Sie den tatsächlichen Effektivpreis.",
          "Tarife bei CHECK24 prüfen"
      )}

      <h2>Bonusbedingungen sorgfältig prüfen</h2>
      <p>Boni sind oft an Bedingungen geknüpft. Vor Vertragsabschluss prüfen:</p>
      <ul class="checklist">
        <li><strong>Wann wird der Bonus ausgezahlt?</strong> Sofortbonus deutlich vor Neukundenbonus.</li>
        <li><strong>Wie hoch ist der Bonus?</strong> Pauschalsumme oder prozentual?</li>
        <li><strong>Welche Vertragslaufzeit ist Voraussetzung?</strong> Oft 12 Monate.</li>
        <li><strong>Welche Zahlungsmodalitäten gelten?</strong> Manche Boni nur bei SEPA-Lastschrift.</li>
        <li><strong>Was passiert bei vorzeitiger Kündigung?</strong> Bonus kann verfallen.</li>
        <li><strong>Wie geht es im 2. Jahr weiter?</strong> Wie hoch ist der reguläre Preis ohne Bonus?</li>
      </ul>

      <h2>Worauf Sie statt nur auf den Bonus achten sollten</h2>
      <p>Aussagekräftiger als die Höhe des Bonus sind:</p>
      <ul class="checklist">
        <li><strong>Arbeitspreis</strong> pro kWh — siehe <a href="/arbeitspreis-grundpreis/">Arbeitspreis und Grundpreis</a>.</li>
        <li><strong>Grundpreis</strong> pro Monat — fixe Kosten unabhängig vom Verbrauch.</li>
        <li><strong>Preisgarantie</strong> — siehe <a href="/preisgarantie-strom/">Preisgarantie</a>.</li>
        <li><strong>Vertragslaufzeit und Kündigungsfrist</strong>.</li>
        <li><strong>Effektivpreis im 2. Jahr</strong> — wird im Tarifdetail oft separat ausgewiesen.</li>
      </ul>
      <p>Wer aktiv und einmal jährlich vergleicht, kann auch Bonus-Tarife sinnvoll nutzen — nur eben mit Plan für das Vertragsende.</p>

      {related_links_box(
          "Weiterführende Themen",
          [
              ("/preisgarantie-strom/", "Preisgarantie beim Strom", "Eingeschränkt vs. umfassend — die Unterschiede"),
              ("/arbeitspreis-grundpreis/", "Arbeitspreis und Grundpreis", "Die Hauptkostenbestandteile verstehen"),
              ("/stromtarif-vergleich/", "Stromtarife vergleichen", "Worauf Sie beim Vergleich achten sollten"),
          ]
      )}

      {AFFILIATE_NOTICE_INLINE}

      {sources_box([
          ("https://www.verbraucherzentrale.de/wissen/energie/anbieterwechsel-und-tarife",
           "Verbraucherzentrale — Bonus-Tarife verstehen"),
      ])}

    </div>
  </section>

  {render_faq_section(faq_pairs, "Häufige Fragen zu Bonus-Tarifen")}

  {final_cta(
      title="Effektivpreis statt Bonus-Schlagzeile vergleichen",
      text="Beim CHECK24-Vergleich sehen Sie für jeden Tarif den Effektivpreis in Jahr 1 und Jahr 2 — so können Sie die Bonus-Wirkung realistisch einordnen.",
      button="Jetzt bei CHECK24 prüfen"
  )}

</main>
{render_footer()}"""

    write_page(path, head + body)


# =============================================================================
# 4. ARBEITSPREIS & GRUNDPREIS
# =============================================================================
def build_arbeitspreis_grundpreis():
    path = "/arbeitspreis-grundpreis/"
    breadcrumb_items = [("Start", "/"), ("Arbeitspreis & Grundpreis", path)]
    breadcrumb_html, breadcrumb_jsonld = render_breadcrumb(breadcrumb_items)

    faq_pairs = [
        ("Was ist der Arbeitspreis beim Strom?",
         "<p>Der Arbeitspreis ist der Betrag pro verbrauchter Kilowattstunde Strom, meist in Cent pro kWh angegeben. Er ist verbrauchsabhängig: Wer mehr Strom nutzt, zahlt einen höheren Arbeitspreis-Anteil.</p>"),
        ("Was ist der Grundpreis beim Strom?",
         "<p>Der Grundpreis ist ein fester Betrag pro Monat oder Jahr — unabhängig vom Verbrauch. Er deckt vor allem Kosten für Zähler, Abrechnung und Vertragsverwaltung.</p>"),
        ("Was ist wichtiger — Arbeitspreis oder Grundpreis?",
         "<p>Beides zählt, aber je nach Verbrauch unterschiedlich stark. Bei hohem Jahresverbrauch wirkt sich der Arbeitspreis stärker aus. Bei niedrigem Verbrauch hat ein hoher Grundpreis relativ mehr Gewicht.</p>"),
        ("Wie berechnen sich die Jahreskosten?",
         "<p>Arbeitspreis (Cent/kWh) × Jahresverbrauch (kWh) + Grundpreis (12 Monate × monatlicher Grundpreis). Das Ergebnis ergibt die Bruttojahreskosten — vor Abzug eventueller Boni.</p>"),
        ("Was bedeutet ein hoher Grundpreis bei niedrigem Verbrauch?",
         "<p>Wer wenig Strom verbraucht, sollte besonders auf den Grundpreis achten. Ein hoher Grundpreis macht günstige Arbeitspreis-Tarife in Summe oft unattraktiv.</p>"),
    ]
    faq_jsonld = render_faq_jsonld(faq_pairs)
    article_ld = article_jsonld(
        headline="Arbeitspreis und Grundpreis beim Strom einfach erklärt",
        description="Was Arbeitspreis und Grundpreis beim Strom bedeuten und wie sie zusammen die Jahreskosten ergeben.",
        path=path,
        date_published=TODAY,
    )

    head = render_head(
        title="Arbeitspreis & Grundpreis Strom: Einfach erklärt",
        description="Arbeitspreis und Grundpreis verständlich erklärt. So setzen sich Stromkosten zusammen — mit Beispielrechnung.",
        path=path,
        extra_jsonld=[breadcrumb_jsonld, faq_jsonld, article_ld],
    )

    summary = "<p>Ein Stromtarif besteht in der Regel aus zwei Hauptpreisen: dem Arbeitspreis pro Kilowattstunde und dem Grundpreis pro Monat. Der Arbeitspreis ist verbrauchsabhängig, der Grundpreis fix. Zusammen ergeben sie die Jahreskosten. Welche Komponente stärker zählt, hängt vom Jahresverbrauch ab.</p>"

    body = f"""<body>
{render_header(path)}
<main id="main">

  {article_header(
      eyebrow="Stromkosten",
      h1="Arbeitspreis und Grundpreis beim Strom einfach erklärt",
      lead="Wer Stromtarife versteht, kann sie sinnvoll vergleichen. Die zwei wichtigsten Kostenbestandteile: Arbeitspreis und Grundpreis.",
      breadcrumb_html=breadcrumb_html,
      date_iso=TODAY,
  )}

  <section class="article-body">
    <div class="container-narrow">
      {kurz_erklaert(summary)}

      <h2>Was ist der Arbeitspreis?</h2>
      <p>Der Arbeitspreis ist der Betrag, den Sie pro verbrauchter Kilowattstunde (kWh) Strom zahlen. Er wird in Cent pro kWh angegeben — typische Größenordnung im freien Markt zwischen rund 25 und 45 Cent pro kWh, abhängig von Region, Tarif und Marktphase (eine konkrete aktuelle Übersicht finden Sie bei der <a href="https://www.bundesnetzagentur.de" rel="nofollow noopener" target="_blank">Bundesnetzagentur</a>).</p>
      <p>Der Arbeitspreis ist <strong>verbrauchsabhängig</strong>: Wer doppelt so viel Strom verbraucht, zahlt etwa doppelt so viel im Arbeitspreis-Anteil.</p>
      <p>Im Arbeitspreis sind verschiedene Komponenten enthalten — Energiebeschaffung, Netzentgelte (anteilig), Steuern, gesetzliche Abgaben.</p>

      <h2>Was ist der Grundpreis?</h2>
      <p>Der Grundpreis ist ein fester Betrag — unabhängig vom Verbrauch. Er wird meist als monatlicher Betrag in Euro angegeben (z. B. 8–15 Euro pro Monat) oder als Jahresbetrag.</p>
      <p>Der Grundpreis deckt fixe Kosten ab:</p>
      <ul>
        <li>Zähler und Messstellenbetrieb</li>
        <li>Abrechnung und Kundenservice</li>
        <li>Vertragsverwaltung</li>
      </ul>
      <p>Auch wer im Urlaub keinen Strom verbraucht, zahlt den Grundpreis weiter. Das ist normal — die Kosten für Zähler und Abrechnung entstehen unabhängig vom Verbrauch.</p>

      {cta_inline(
          "Tarife mit Arbeitspreis und Grundpreis vergleichen",
          "Im CHECK24-Vergleich werden Arbeitspreis und Grundpreis getrennt ausgewiesen — so sehen Sie, wie sich der Preis zusammensetzt.",
          "Stromvergleich starten"
      )}

      <h2>So berechnen Sie Ihre Jahreskosten</h2>
      <p>Die Bruttojahreskosten ergeben sich aus:</p>
      <p><strong>(Arbeitspreis × Jahresverbrauch) + (Grundpreis × 12)</strong></p>

      <h3>Beispiel</h3>
      <p>Ein 2-Personen-Haushalt mit 2.500 kWh Jahresverbrauch:</p>
      <ul>
        <li>Arbeitspreis: 0,35 Euro/kWh × 2.500 kWh = 875 Euro</li>
        <li>Grundpreis: 10 Euro × 12 = 120 Euro</li>
        <li>Gesamtkosten: <strong>995 Euro pro Jahr</strong> (Beispielrechnung, keine konkreten aktuellen Tarife)</li>
      </ul>
      <p>Diese Werte dienen nur der Illustration. Die tatsächlichen Tarife in Ihrer Region sehen Sie nur beim aktuellen Vergleich.</p>

      <h2>Wann ist Arbeitspreis wichtiger, wann der Grundpreis?</h2>
      <p>Welche der beiden Komponenten stärker zählt, hängt vom Jahresverbrauch ab:</p>
      <ul class="checklist">
        <li><strong>Niedriger Verbrauch (Single, kleine Wohnung)</strong> — der Grundpreis fällt prozentual stärker ins Gewicht. Achten Sie auf einen moderaten Grundpreis.</li>
        <li><strong>Hoher Verbrauch (Familie, Einfamilienhaus)</strong> — der Arbeitspreis dominiert. Schon kleine Unterschiede im Arbeitspreis ergeben in Summe hohe Beträge.</li>
      </ul>
      <p>Praktischer Hinweis: Vergleichsportale zeigen die Gesamtjahreskosten als Hauptkennzahl an, aber den Aufbau aus Arbeitspreis und Grundpreis sollten Sie sich kurz anschauen.</p>

      <h2>Warum die Trennung wichtig ist</h2>
      <p>Manche Tarife haben einen sehr niedrigen Arbeitspreis und einen hohen Grundpreis — das macht sie für Haushalte mit niedrigem Verbrauch unattraktiv. Andere Tarife setzen genau umgekehrt: hoher Arbeitspreis, kein oder niedriger Grundpreis. Beim Vergleich beides zu sehen, schützt vor falschen Einschätzungen.</p>

      <h2>Wie hängen Arbeits- und Grundpreis mit Bonus und Preisgarantie zusammen?</h2>
      <p>Boni reduzieren die Gesamtkosten nur einmalig — siehe <a href="/bonus-stromtarif/">Bonus beim Stromtarif</a>. Preisgarantien betreffen die Stabilität von Arbeitspreis und/oder Grundpreis über die Zeit — siehe <a href="/preisgarantie-strom/">Preisgarantie</a>. Erst die Kombination aller vier Faktoren ergibt ein realistisches Bild eines Tarifs.</p>

      {related_links_box(
          "Weiterführende Themen",
          [
              ("/stromtarif-vergleich/", "Stromtarife vergleichen", "Alle Kriterien für den Tarifvergleich"),
              ("/stromverbrauch-kwh/", "Stromverbrauch in kWh", "So schätzen Sie Ihren Jahresverbrauch ein"),
              ("/preisgarantie-strom/", "Preisgarantie", "Eingeschränkt vs. umfassend"),
          ]
      )}

      {AFFILIATE_NOTICE_INLINE}

      {sources_box([
          ("https://www.bundesnetzagentur.de/DE/Vportal/Energie/Stromversorgung/start.html",
           "Bundesnetzagentur — Strompreise und Strommarkt"),
          ("https://www.verbraucherzentrale.de/wissen/energie/anbieterwechsel-und-tarife",
           "Verbraucherzentrale — Stromtarife und Vergleich"),
      ])}

    </div>
  </section>

  {render_faq_section(faq_pairs, "Häufige Fragen zu Arbeitspreis und Grundpreis")}

  {final_cta(
      title="Tarife transparent vergleichen",
      text="Sehen Sie Arbeitspreis und Grundpreis getrennt — und vergleichen Sie die Gesamtjahreskosten für Ihren Haushalt.",
      button="Tarife bei CHECK24 prüfen"
  )}

</main>
{render_footer()}"""

    write_page(path, head + body)


# =============================================================================
# 5. STROMVERBRAUCH IN KWH
# =============================================================================
def build_stromverbrauch_kwh():
    path = "/stromverbrauch-kwh/"
    breadcrumb_items = [("Start", "/"), ("Stromverbrauch in kWh", path)]
    breadcrumb_html, breadcrumb_jsonld = render_breadcrumb(breadcrumb_items)

    faq_pairs = [
        ("Wie viel Strom verbraucht ein Single-Haushalt?",
         "<p>Eine grobe Orientierung liegt bei rund 1.500 kWh pro Jahr für einen 1-Personen-Haushalt in einer Wohnung. Der tatsächliche Verbrauch hängt aber stark von Gewohnheiten, Elektrogeräten und Wohngröße ab.</p>"),
        ("Wie viel Strom verbraucht ein 2-Personen-Haushalt?",
         "<p>Typische Richtwerte liegen bei rund 2.500 kWh pro Jahr. Bei Elektroherd, Trockner oder Warmwasser per Strom kann der Verbrauch deutlich höher sein.</p>"),
        ("Wie viel Strom verbraucht eine Familie?",
         "<p>Eine 4-köpfige Familie verbraucht häufig zwischen 3.500 und 4.500 kWh pro Jahr. Mit Wärmepumpe oder Elektroauto entsprechend mehr.</p>"),
        ("Wo finde ich meinen Jahresverbrauch?",
         "<p>Auf Ihrer letzten Stromabrechnung. Dort ist der Jahresverbrauch der vergangenen Abrechnungsperiode in kWh ausgewiesen — meist im oberen Bereich oder im Verbrauchsverlauf.</p>"),
        ("Was, wenn ich meinen Verbrauch nicht kenne?",
         "<p>Verwenden Sie einen Richtwert nach Haushaltsgröße. Ein Vergleich auf Basis eines geschätzten Werts ist immer noch aussagekräftiger als kein Vergleich. Nach 12 Monaten kann der echte Verbrauch erneut geprüft werden.</p>"),
    ]
    faq_jsonld = render_faq_jsonld(faq_pairs)
    article_ld = article_jsonld(
        headline="Stromverbrauch in kWh: So schätzen Sie Ihren Jahresverbrauch ein",
        description="Richtwerte und Beispiele für den Stromverbrauch nach Haushaltsgröße — als Hilfe für den Tarifvergleich.",
        path=path,
        date_published=TODAY,
    )

    head = render_head(
        title="Stromverbrauch in kWh: Richtwerte für Haushalte",
        description="Wie viel Strom verbraucht ein Haushalt? Richtwerte für Single, Paar, Familie — und wie Sie Ihren Jahresverbrauch einschätzen.",
        path=path,
        extra_jsonld=[breadcrumb_jsonld, faq_jsonld, article_ld],
    )

    summary = "<p>Für den Stromvergleich brauchen Sie Ihren Jahresverbrauch in kWh. Diesen finden Sie auf der letzten Stromabrechnung. Kennen Sie den Wert nicht, helfen Richtwerte nach Haushaltsgröße: rund 1.500 kWh für eine Person, 2.500 für ein Paar, 3.500–4.500 für eine Familie.</p>"

    body = f"""<body>
{render_header(path)}
<main id="main">

  {article_header(
      eyebrow="Verbrauch",
      h1="Stromverbrauch in kWh: So schätzen Sie Ihren Jahresverbrauch ein",
      lead="Für einen Tarifvergleich brauchen Sie Ihren Jahresverbrauch. Mit ein paar Richtwerten lässt sich der Wert auch ohne Abrechnung gut einschätzen.",
      breadcrumb_html=breadcrumb_html,
      date_iso=TODAY,
  )}

  <section class="article-body">
    <div class="container-narrow">
      {kurz_erklaert(summary)}

      <h2>Warum der Jahresverbrauch wichtig ist</h2>
      <p>Stromtarife werden anhand des Jahresverbrauchs berechnet. Vergleichsportale wie CHECK24 fragen deshalb am Anfang nach zwei Werten:</p>
      <ul class="checklist">
        <li>Postleitzahl — bestimmt verfügbare Anbieter und Netzentgelte.</li>
        <li>Jahresverbrauch in kWh — bestimmt die voraussichtlichen Jahreskosten.</li>
      </ul>
      <p>Ohne Verbrauchsangabe lässt sich kein realistischer Vergleich erstellen, weil der Arbeitspreis pro kWh erst in Verbindung mit Ihrer Menge zum Jahresbetrag wird.</p>

      <h2>Wo finden Sie Ihren aktuellen Verbrauch?</h2>
      <p>Auf Ihrer letzten <strong>Jahresstromabrechnung</strong>. Dort steht in der Regel:</p>
      <ul>
        <li>der Verbrauch der letzten Abrechnungsperiode in kWh,</li>
        <li>ein Vergleich zum Vorjahr,</li>
        <li>oft eine Einordnung im Vergleich zu Haushalten ähnlicher Größe.</li>
      </ul>
      <p>Wer noch keine Jahresabrechnung erhalten hat — z. B. weil der Vertrag neu ist — kann den Zwischenzählerstand notieren und auf 12 Monate hochrechnen. Anleitung: <a href="https://www.verbraucherzentrale.de" rel="nofollow noopener" target="_blank">Verbraucherzentrale</a>.</p>

      <h2>Richtwerte nach Haushaltsgröße</h2>
      <p>Die folgenden Werte sind grobe Orientierungswerte für Haushalte in Mietwohnungen <strong>ohne</strong> elektrische Warmwasserbereitung. Bei Strom-Warmwasser, Elektroherd, Wärmepumpe oder Elektroauto liegt der Verbrauch deutlich höher:</p>
      <ul class="checklist">
        <li><strong>1 Person, Wohnung:</strong> ca. 1.500 kWh/Jahr</li>
        <li><strong>2 Personen, Wohnung:</strong> ca. 2.500 kWh/Jahr</li>
        <li><strong>3 Personen, Wohnung:</strong> ca. 3.500 kWh/Jahr</li>
        <li><strong>4 Personen, Wohnung/EFH:</strong> ca. 4.000–4.500 kWh/Jahr</li>
        <li><strong>Einfamilienhaus mit Warmwasser per Strom:</strong> ggf. 5.000+ kWh/Jahr</li>
      </ul>
      <p>Quelle für eine ausführlichere Übersicht: <a href="https://www.co2online.de" rel="nofollow noopener" target="_blank">CO2online — Stromverbrauch nach Haushaltsgröße</a> und Verbraucherzentralen.</p>

      {cta_inline(
          "Mit Richtwert vergleichen",
          "Sie können den Vergleich mit einem geschätzten Wert starten. Nach der ersten Jahresabrechnung lässt sich der Vergleich mit dem tatsächlichen Verbrauch wiederholen.",
          "Stromvergleich starten"
      )}

      <h2>Faktoren, die den Verbrauch beeinflussen</h2>
      <ul>
        <li><strong>Warmwasser per Strom</strong> — kann den Verbrauch um 800–1.500 kWh erhöhen.</li>
        <li><strong>Elektroherd</strong> versus Gasherd.</li>
        <li><strong>Trockner</strong> — ältere Modelle deutlich stromhungriger als Wärmepumpentrockner.</li>
        <li><strong>Wärmepumpe / Klimaanlage / Pool / E-Auto</strong> — separate Verbrauchsblöcke.</li>
        <li><strong>Alter der Geräte</strong> — alte Kühlschränke und Tiefkühltruhen sind oft Stromfresser.</li>
        <li><strong>Wohnsituation</strong> — Homeoffice erhöht den Tagesverbrauch.</li>
      </ul>

      <h2>So bekommen Sie einen realistischen Schätzwert</h2>
      <ol class="checklist">
        <li>Schauen Sie auf die letzte Abrechnung.</li>
        <li>Wenn die nicht greifbar ist: nehmen Sie den passenden Richtwert nach Haushaltsgröße.</li>
        <li>Korrigieren Sie nach oben, wenn Strom-Warmwasser, Trockner, Elektroauto oder Wärmepumpe vorhanden sind.</li>
        <li>Verwenden Sie diesen Wert für den ersten Vergleich.</li>
        <li>Nach 12 Monaten den Verbrauch nachprüfen und ggf. den Tarif neu vergleichen.</li>
      </ol>

      <h2>Warum sich präzises Schätzen lohnt</h2>
      <p>Ein zu hoch geschätzter Verbrauch führt zu Tarifen mit hohen monatlichen Abschlägen — und einer höheren Rückzahlung am Jahresende, falls Sie weniger verbrauchen. Ein zu niedrig geschätzter Verbrauch führt zu niedrigen Abschlägen und einer Nachzahlung. Inhaltlich ändert das nichts am Effektivpreis — finanziell ist eine realistische Schätzung aber angenehmer.</p>

      {related_links_box(
          "Weiterführende Themen",
          [
              ("/stromkosten-senken/", "Stromkosten senken", "Tipps für Haushalt und Tarif"),
              ("/arbeitspreis-grundpreis/", "Arbeitspreis und Grundpreis", "Wie der Verbrauch in die Jahreskosten einfließt"),
              ("/stromtarif-vergleich/", "Stromtarife vergleichen", "Worauf Sie achten sollten"),
          ]
      )}

      {AFFILIATE_NOTICE_INLINE}

      {sources_box([
          ("https://www.co2online.de/energie-sparen/strom-sparen/stromspar-tipps/",
           "CO2online — Stromverbrauch & Stromspar-Tipps"),
          ("https://www.verbraucherzentrale.de/wissen/energie/preise-tarife-anbieterwechsel",
           "Verbraucherzentrale — Stromverbrauch und Tarife"),
      ])}

    </div>
  </section>

  {render_faq_section(faq_pairs, "Häufige Fragen zum Stromverbrauch")}

  {final_cta(
      title="Mit Ihrem Verbrauch passende Tarife sehen",
      text="Geben Sie bei CHECK24 Postleitzahl und Jahresverbrauch ein — Sie sehen sofort, welche Tarife für Ihren Haushalt verfügbar sind.",
      button="Tarife bei CHECK24 prüfen"
  )}

</main>
{render_footer()}"""

    write_page(path, head + body)


if __name__ == "__main__":
    print("\n--- 5 neue SEO-Hauptseiten ---")
    build_grundversorgung_wechseln()
    build_preisgarantie_strom()
    build_bonus_stromtarif()
    build_arbeitspreis_grundpreis()
    build_stromverbrauch_kwh()
