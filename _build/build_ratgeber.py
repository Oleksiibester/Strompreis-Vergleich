"""Seiten 4-6: Stromkosten senken, Ökostrom Vergleich, Stromanbieter bei Umzug."""
import sys
sys.path.insert(0, '/home/claude/stromanbietervergleich/_build')
from templates import *


# =============================================================================
# 4. STROMKOSTEN SENKEN
# =============================================================================
def build_kosten_senken():
    breadcrumb_items = [("Start", "/"), ("Stromkosten senken", "/stromkosten-senken/")]
    breadcrumb_html, breadcrumb_jsonld = render_breadcrumb(breadcrumb_items)

    faq_pairs = [
        ("Was sind die größten Stromfresser im Haushalt?",
         "<p>Typische Verbraucher mit hohem Strombedarf sind ältere Kühl- und Gefriergeräte, elektrische Warmwasserbereiter, alte Trockner, Heizlüfter und Aquarien. Auch Standby-Verbrauch kann sich über das Jahr summieren.</p>"),
        ("Lohnt sich der Austausch alter Geräte?",
         "<p>Bei Geräten, die täglich oder dauerhaft laufen (z. B. Kühlschrank, Gefriertruhe), kann ein Austausch wirtschaftlich sinnvoll sein. Vergleichen Sie den Verbrauch des Altgeräts (wenn bekannt) mit der Energie­effizienzklasse eines möglichen Neugeräts.</p>"),
        ("Wie viel kann ich durch Standby-Vermeidung sparen?",
         "<p>Das hängt stark vom Gerätepark ab. Steckdosenleisten mit Schalter und smarte Steckdosen sind günstige Hilfsmittel, um echte Aus-Zustände zu erreichen.</p>"),
        ("Ist ein Anbieterwechsel günstiger als Geräteaustausch?",
         "<p>Beides kann sich lohnen — die beiden Hebel schließen sich nicht aus. Ein Anbieterwechsel ist schneller umgesetzt und kostet nichts. Ein Geräteaustausch ist eine Investition, wirkt aber langfristig.</p>"),
        ("Was ist die Differenz zwischen Abschlag und Endabrechnung?",
         "<p>Der monatliche Abschlag ist eine geschätzte Vorauszahlung. Die Jahresabrechnung gleicht aus, was Sie tatsächlich verbraucht haben. Ist Ihr Verbrauch gesunken, fällt die Abrechnung positiv aus — Sie können dann den Abschlag für das Folgejahr anpassen.</p>"),
    ]
    faq_jsonld = render_faq_jsonld(faq_pairs)

    head = render_head(
        title="Stromkosten senken: Tipps für Haushalt und Tarif",
        description="Wo lässt sich beim Strom wirklich sparen? Praktische Tipps zu Verbrauch, Geräten, Standby — plus die Stellschraube Tarifwechsel.",
        path="/stromkosten-senken/",
        extra_jsonld=[breadcrumb_jsonld, faq_jsonld],
    )

    body = f"""<body>
{render_header("/stromkosten-senken/")}
<main id="main">

  <header class="article-header">
    <div class="container-narrow">
      {breadcrumb_html}
      <h1>Stromkosten senken: Einfache Tipps für Haushalt und Tarif</h1>
      <p class="lead">Zwei Hebel entscheiden über Ihre Stromrechnung: wie viel Sie verbrauchen und welchen Tarif Sie zahlen. Wir zeigen, an welchen Stellen sich der Aufwand wirklich lohnt.</p>
    </div>
  </header>

  <section class="article-body">
    <div class="container-narrow">

      <div class="summary-box">
        <span class="summary-label">Kurz erklärt</span>
        <p>Stromkosten senken funktioniert über zwei Wege: Verbrauch reduzieren (effiziente Geräte, weniger Standby, Verhaltensanpassungen) und den Tarif optimieren (Anbieterwechsel oder besserer Tarif beim gleichen Versorger). Beides lässt sich kombinieren — und beides beginnt damit, den eigenen Jahresverbrauch in kWh zu kennen.</p>
      </div>

      <h2>Schritt 1: Den eigenen Verbrauch kennen</h2>
      <p>Ohne Kenntnis Ihres Jahresverbrauchs lässt sich weder ein Tarif sinnvoll vergleichen noch eine Einsparung beurteilen. Den Verbrauch finden Sie auf Ihrer letzten Strom­abrechnung. Grobe Richtwerte für deutsche Haushalte:</p>
      <ul>
        <li>1 Person: rund 1.500 kWh pro Jahr</li>
        <li>2 Personen: rund 2.500 kWh pro Jahr</li>
        <li>3 Personen: rund 3.500 kWh pro Jahr</li>
        <li>4 Personen: rund 4.500 kWh pro Jahr</li>
      </ul>
      <p>Liegen Sie deutlich über diesen Richtwerten, kann ein genauerer Blick auf einzelne Geräte oder Nutzungs­gewohnheiten helfen.</p>

      <h2>Schritt 2: Alte und ineffiziente Geräte erkennen</h2>
      <p>Dauerläufer im Haushalt verursachen den größten Anteil der Stromkosten. Besonders relevant sind:</p>
      <ul class="checklist">
        <li><span><strong>Kühl- und Gefriergeräte</strong> — laufen 24 Stunden, alte Modelle verbrauchen ein Vielfaches moderner Geräte.</span></li>
        <li><span><strong>Elektrische Warmwasser­bereitung</strong> — Boiler und Durchlauferhitzer sind oft die größten Einzelverbraucher.</span></li>
        <li><span><strong>Wäschetrockner</strong> — moderne Wärmepumpentrockner verbrauchen deutlich weniger als ältere Kondensations- oder Ablufttrockner.</span></li>
        <li><span><strong>Beleuchtung</strong> — wer noch Halogen-Spots in größerer Zahl betreibt, hat hier Einsparpotenzial durch LED.</span></li>
        <li><span><strong>Aquarien, Spielekonsolen, Server</strong> — Geräte mit Dauerlast werden oft unterschätzt.</span></li>
      </ul>

      <h2>Schritt 3: Standby vermeiden</h2>
      <p>Viele Geräte verbrauchen Strom, auch wenn sie ausgeschaltet scheinen — Fernseher, Receiver, Spielkonsolen, Netzteile von Laptops und Druckern. Eine Steckdosenleiste mit Schalter oder eine smarte Steckdose macht es einfach, ganze Gerätegruppen wirklich vom Netz zu trennen.</p>

      {AFFILIATE_NOTICE_INLINE}

      <h2>Schritt 4: Tarif prüfen</h2>
      <p>Der zweite Hebel ist der Tarif selbst. Wer noch in der Grundversorgung ist oder seit Jahren denselben Tarif hat, zahlt häufig mehr als nötig. Ein Vergleich kostet nichts und dauert wenige Minuten.</p>

      <div class="cta-inline">
        <div class="cta-inline-text">
          <h4>Tarif kurz prüfen</h4>
          <p>Geben Sie PLZ und Jahresverbrauch beim Partner ein — der Vergleichsrechner zeigt Tarife für Ihre Region.</p>
        </div>
        <a class="btn btn-primary" href="{CHECK24_LINK}" rel="nofollow sponsored noopener" target="_blank">Jetzt Stromtarife vergleichen {ICON_ARROW}</a>
      </div>

      <h2>Schritt 5: Tarifdetails prüfen, nicht nur den Bonus</h2>
      <p>Wenn Sie wechseln, achten Sie nicht nur auf den Preis im ersten Jahr. Entscheidend sind:</p>
      <ul>
        <li>Arbeitspreis ohne Bonus</li>
        <li>Grundpreis pro Monat</li>
        <li>Vertragslaufzeit und Kündigungsfrist</li>
        <li>Art der Preisgarantie</li>
      </ul>
      <p>Was die einzelnen Begriffe bedeuten, erklären wir auf <a href="/stromtarif-verstehen/">Stromtarif verstehen</a>. Worauf Sie beim Vergleich besonders achten sollten: <a href="/stromtarif-vergleich/">Stromtarif vergleichen</a>.</p>

      <h2>Schritt 6: Abschlag im Auge behalten</h2>
      <p>Ihr monatlicher Abschlag ist eine Schätzung. Verbrauchen Sie deutlich weniger als angenommen, können Sie nach der Jahresabrechnung beim Anbieter eine <strong>Anpassung des Abschlags</strong> beantragen. Das verbessert Ihre Liquidität — die jährlichen Gesamtkosten ändert das natürlich nicht.</p>

      <div class="info-box note">
        <h3>Realistisch bleiben</h3>
        <p>Garantierte Ersparnis­versprechen wie „Sie sparen 500 € im Jahr" sind unseriös, weil sie Ihren tatsächlichen Tarif, Verbrauch und Wohnort nicht kennen. Welche Ersparnis bei <em>Ihnen</em> möglich ist, sehen Sie nur im Vergleich auf Basis Ihrer realen Daten.</p>
      </div>

    </div>
  </section>

  {render_faq_section(faq_pairs, "Häufige Fragen zur Senkung der Stromkosten")}

  {cta_box(
      "Tarifteil Ihrer Stromkosten optimieren",
      "Sie haben den Verbrauch im Blick — jetzt prüfen Sie unverbindlich, welche Tarife in Ihrer Region für Sie infrage kommen.",
      "Passenden Tarif finden"
  )}

</main>
{render_footer()}"""

    write_page("/stromkosten-senken/", head + body)


# =============================================================================
# 5. ÖKOSTROM VERGLEICH
# =============================================================================
def build_oekostrom():
    breadcrumb_items = [("Start", "/"), ("Ökostrom Vergleich", "/oekostrom-vergleich/")]
    breadcrumb_html, breadcrumb_jsonld = render_breadcrumb(breadcrumb_items)

    faq_pairs = [
        ("Was ist Ökostrom?",
         "<p>Ökostrom ist Strom, der aus erneuerbaren Energiequellen wie Wasserkraft, Wind, Sonne oder Biomasse stammt. Der genaue Anspruch und die Kriterien können je nach Anbieter und Zertifikat unterschiedlich sein.</p>"),
        ("Ist Ökostrom immer teurer?",
         "<p>Nicht zwangsläufig. Es gibt günstige Ökostromtarife — vor allem dann, wenn der Anbieter Ökostromzertifikate aus dem Ausland zukauft. Tarife mit strengen Zusätzlichkeits­kriterien können dagegen teurer sein.</p>"),
        ("Wie erkenne ich glaubwürdige Ökostromtarife?",
         "<p>Achten Sie auf unabhängige Zertifikate. Sehr unterschiedliche Anforderungen werden zum Beispiel von Labels wie &bdquo;Grüner Strom&ldquo; und &bdquo;ok-power&ldquo; gestellt &mdash; beide gelten als anspruchsvoller als rein gesetzliche Mindestkriterien. Lesen Sie die Tarifbeschreibung sorgfältig.</p>"),
        ("Was bedeutet Zusätzlichkeit beim Ökostrom?",
         "<p>Zusätzlichkeit beschreibt den Anspruch, dass ein Ökostromtarif zum Ausbau erneuerbarer Energien beiträgt — etwa, indem der Anbieter selbst in neue Anlagen investiert oder den Bau fördert. Reine Zertifikatskäufe erfüllen diesen Anspruch nicht automatisch.</p>"),
        ("Bleibt mein Strom physikalisch derselbe?",
         "<p>Ja. Aus der Steckdose kommt immer der Strommix Ihres Netzgebiets. Der Tarif bestimmt aber, welche Menge Ökostrom in das Netz eingespeist und Ihrem Verbrauch buchhalterisch zugeordnet wird. Indirekt steuern Sie damit die Nachfrage.</p>"),
    ]
    faq_jsonld = render_faq_jsonld(faq_pairs)

    head = render_head(
        title="Ökostrom vergleichen: Tarife und Zertifikate verstehen",
        description="Ökostrom Vergleich verständlich erklärt: Was Ökostrom ausmacht, welche Zertifikate es gibt und worauf Sie beim Ökostromtarif achten sollten.",
        path="/oekostrom-vergleich/",
        extra_jsonld=[breadcrumb_jsonld, faq_jsonld],
    )

    body = f"""<body>
{render_header("/oekostrom-vergleich/")}
<main id="main">

  <header class="article-header">
    <div class="container-narrow">
      {breadcrumb_html}
      <h1>Ökostrom vergleichen: Nachhaltige Tarife besser verstehen</h1>
      <p class="lead">Ökostromtarife unterscheiden sich teils erheblich — in Preis, Herkunft und Anspruch. Wir erklären, worauf es ankommt, ohne einzelne Anbieter zu bewerten.</p>
    </div>
  </header>

  <section class="article-body">
    <div class="container-narrow">

      <div class="summary-box">
        <span class="summary-label">Kurz erklärt</span>
        <p>Ökostrom wird aus erneuerbaren Energien gewonnen — Wasserkraft, Windkraft, Photovoltaik, Biomasse. Wichtig sind nicht nur Preis und Laufzeit, sondern auch die Glaubwürdigkeit des Tarifs: Wer einfach Zertifikate aus dem Ausland zukauft, leistet weniger Beitrag zum Ausbau der Erneuerbaren als ein Anbieter, der selbst in neue Anlagen investiert. Der konkrete Tarifvergleich erfolgt beim Partner.</p>
      </div>

      <h2>Was ist Ökostrom?</h2>
      <p>Als Ökostrom wird Strom bezeichnet, der ausschließlich oder überwiegend aus erneuerbaren Energiequellen erzeugt wird. Dazu zählen Wasserkraft, Windenergie, Photovoltaik, Biomasse und Geothermie. Aus der Steckdose kommt für alle Haushalte derselbe physikalische Strommix — der Tarif entscheidet darüber, welche Menge Ökostrom Ihrem Verbrauch buchhalterisch zugeordnet wird.</p>

      <h2>Worauf Sie beim Ökostromtarif achten sollten</h2>
      <ul class="checklist">
        <li><span><strong>Herkunft</strong> — stammt der Strom aus deutschen oder europäischen Anlagen? Wird neu gebaut oder nur bestehendes Zertifikat gekauft?</span></li>
        <li><span><strong>Anteil erneuerbarer Energien</strong> — 100 % Ökostrom ist möglich, aber nicht überall Standard.</span></li>
        <li><span><strong>Zertifikat oder Label</strong> — unabhängige Labels stellen oft strengere Anforderungen als gesetzliche Mindestkriterien.</span></li>
        <li><span><strong>Zusätzlichkeit</strong> — investiert der Anbieter selbst in neue Anlagen, oder kauft er ausschließlich Zertifikate?</span></li>
        <li><span><strong>Preis und Laufzeit</strong> — wie bei jedem Tarif zählen auch hier Arbeitspreis, Grundpreis, Vertragslaufzeit und Preisgarantie.</span></li>
      </ul>

      <h2>Zertifikate und Labels — allgemein erklärt</h2>
      <p>Es gibt verschiedene Ökostrom-Zertifikate und -Labels in Deutschland. Sie unterscheiden sich darin, wie streng die Anforderungen an Erzeugung, Zusätzlichkeit und Transparenz sind. Bekannte Beispiele sind Labels mit dem Anspruch, dass ein Teil des Tarifpreises in den Ausbau neuer erneuerbarer Anlagen fließt. Welche Kriterien für Sie wichtig sind, hängt von Ihren persönlichen Prioritäten ab. Wir nennen hier bewusst keine konkreten Bewertungen einzelner Labels — die Anforderungen entwickeln sich weiter, und ein seriöser Vergleich findet aktuelle Informationen direkt beim jeweiligen Label.</p>

      {AFFILIATE_NOTICE_INLINE}

      <h2>Ist Ökostrom teurer?</h2>
      <p>Pauschal lässt sich das nicht sagen. Ökostromtarife können günstiger oder teurer als konventionelle Tarife sein. Anbieter, die in eigenen Anlagenbau investieren und strengere Kriterien erfüllen, haben meist höhere Preise. Tarife, die fast nur auf Zertifikatskauf basieren, können sehr günstig sein — leisten aber weniger Beitrag zum tatsächlichen Ausbau.</p>

      <div class="cta-inline">
        <div class="cta-inline-text">
          <h4>Ökostromtarife in Ihrer Region prüfen</h4>
          <p>Filtern Sie beim Partnervergleich nach Ökostrom und sehen Sie Tarife mit unterschiedlichen Schwerpunkten.</p>
        </div>
        <a class="btn btn-primary" href="{CHECK24_LINK}" rel="nofollow sponsored noopener" target="_blank">Ökostromtarife beim Partner prüfen {ICON_ARROW}</a>
      </div>

      <h2>So gehen Sie beim Ökostromvergleich vor</h2>
      <ol>
        <li>Setzen Sie im Vergleichsrechner den Filter <strong>Ökostrom</strong>.</li>
        <li>Sortieren Sie zunächst nach Jahrespreis, um eine Orientierung zu bekommen.</li>
        <li>Achten Sie zusätzlich auf <strong>Vertragslaufzeit</strong>, <strong>Preisgarantie</strong> und <strong>Bewertung des Anbieters</strong>.</li>
        <li>Vergleichen Sie Tarife mit strengeren Labels gegen rein gesetzlich konformen Ökostrom — hier zeigt sich oft der größere Unterschied.</li>
        <li>Prüfen Sie die <strong>Tarifdetails</strong> beim Anbieter, bevor Sie unterschreiben.</li>
      </ol>

      <p>Allgemeine Tarifkriterien finden Sie auch unter <a href="/stromtarif-vergleich/">Stromtarif vergleichen</a>. Wenn Sie wechseln möchten, lesen Sie <a href="/stromanbieter-wechseln/">Stromanbieter wechseln</a>.</p>

    </div>
  </section>

  {render_faq_section(faq_pairs, "Häufige Fragen zu Ökostrom")}

  {cta_box(
      "Ökostromtarif für Ihre Region finden",
      "Sehen Sie Ökostromangebote beim geprüften Partner und vergleichen Sie sie unverbindlich.",
      "Ökostrom vergleichen"
  )}

</main>
{render_footer()}"""

    write_page("/oekostrom-vergleich/", head + body)


# =============================================================================
# 6. STROMANBIETER BEI UMZUG
# =============================================================================
def build_umzug():
    breadcrumb_items = [("Start", "/"), ("Stromanbieter bei Umzug", "/stromanbieter-bei-umzug/")]
    breadcrumb_html, breadcrumb_jsonld = render_breadcrumb(breadcrumb_items)

    faq_pairs = [
        ("Muss ich meinen Stromanbieter beim Umzug wechseln?",
         "<p>Nein. Sie können Ihren bestehenden Anbieter in vielen Fällen mit an die neue Adresse nehmen — sofern der Anbieter dort liefert. Ein Wechsel ist aber ein guter Anlass, den Tarif zu prüfen.</p>"),
        ("Was passiert, wenn ich keinen Stromvertrag für die neue Wohnung habe?",
         "<p>Dann beliefert Sie automatisch der örtliche Grundversorger. Die Grundversorgung ist gesetzlich geregelt — Sie stehen also nicht ohne Strom da. Die Grundversorgung ist allerdings häufig teurer als andere Tarife.</p>"),
        ("Welche Daten brauche ich beim Umzug?",
         "<p>Neue Adresse, Einzugsdatum, Zählernummer und Zählerstand am Übergabetag. Bei vielen Anbietern kann der Umzug bequem online gemeldet werden.</p>"),
        ("Wann sollte ich den Stromanbieter informieren?",
         "<p>Idealerweise zwei bis sechs Wochen vor dem Umzug. So bleibt genug Zeit für Wechsel oder Anpassungen. Spätestens kurz nach dem Einzug sollten Sie den Zählerstand melden.</p>"),
        ("Kann ich beim Umzug die Anbieter-Mindestlaufzeit umgehen?",
         "<p>Manche Verträge sehen ein Sonderkündigungsrecht bei Umzug vor, wenn der Anbieter Sie an der neuen Adresse nicht beliefern kann. Prüfen Sie Ihre Vertragsbedingungen oder fragen Sie direkt beim Anbieter nach.</p>"),
    ]
    faq_jsonld = render_faq_jsonld(faq_pairs)

    head = render_head(
        title="Stromanbieter bei Umzug: Das müssen Sie beachten",
        description="Stromanbieter bei Umzug richtig regeln: Zählerstand, Grundversorgung, Wechsel an neuer Adresse und Sonderkündigungsrecht — Schritt für Schritt.",
        path="/stromanbieter-bei-umzug/",
        extra_jsonld=[breadcrumb_jsonld, faq_jsonld],
    )

    body = f"""<body>
{render_header("/stromanbieter-bei-umzug/")}
<main id="main">

  <header class="article-header">
    <div class="container-narrow">
      {breadcrumb_html}
      <h1>Stromanbieter bei Umzug: Was Sie beachten sollten</h1>
      <p class="lead">Ein Umzug ist ein guter Anlass, den Stromtarif zu prüfen. Wir erklären, wie Sie Ihren Anbieter mitnehmen, wechseln oder die Grundversorgung vermeiden — ohne dass Sie zwischendurch ohne Strom stehen.</p>
    </div>
  </header>

  <section class="article-body">
    <div class="container-narrow">

      <div class="summary-box">
        <span class="summary-label">Kurz erklärt</span>
        <p>Beim Umzug haben Sie drei Optionen: bestehenden Anbieter mitnehmen, in einen neuen Tarif wechseln oder vorübergehend in die Grundversorgung gehen. Den Anbieterwechsel können Sie schon vor dem Umzug vorbereiten. Wichtige Daten: Einzugsdatum, neue Adresse, Zählernummer und Zählerstand am Stichtag.</p>
      </div>

      <h2>Warum sich der Umzug für eine Tarifprüfung anbietet</h2>
      <p>Wer umzieht, ändert ohnehin viele Verträge — und steht beim Strom vor einer Entscheidung. Wenn Sie nichts tun, beliefert Sie an der neuen Adresse automatisch der örtliche <strong>Grundversorger</strong>. Diese Belieferung ist gesetzlich gesichert, der Tarif ist aber häufig teurer als andere Angebote. Der Umzug ist deshalb ein guter Moment, einmal aktiv zu vergleichen.</p>

      <h2>Drei mögliche Wege</h2>

      <h3>1. Bestehenden Anbieter mitnehmen</h3>
      <p>Sofern Ihr aktueller Anbieter auch an der neuen Adresse liefert, können Sie den Vertrag in der Regel einfach mitnehmen. Melden Sie den Umzug rechtzeitig (zwei bis sechs Wochen vorher). Die Konditionen können sich ändern, da die Netzentgelte im neuen Gebiet andere sind.</p>

      <h3>2. Zum neuen Anbieter wechseln</h3>
      <p>Ein Umzug ist der einfachste Zeitpunkt für einen Wechsel, weil oft kein Sonderkündigungsrecht nötig ist: Wenn Ihr bisheriger Anbieter Sie an der neuen Adresse <em>nicht</em> beliefern kann, greift häufig ein Sonderkündigungsrecht. Vergleichen Sie Tarife rechtzeitig — die Anmeldung beim neuen Anbieter funktioniert ähnlich wie bei einem normalen Wechsel.</p>

      <h3>3. Grundversorgung als Übergang</h3>
      <p>Wenn Sie keinen Vertrag abschließen, beliefert Sie automatisch der Grundversorger. Damit stehen Sie nicht ohne Strom da — der Tarif ist aber selten der günstigste. Diese Lösung kann sinnvoll sein, wenn der Umzug kurzfristig erfolgt. Suchen Sie danach in Ruhe einen passenden Tarif.</p>

      {AFFILIATE_NOTICE_INLINE}

      <h2>Diese Daten sollten Sie bereit halten</h2>
      <ul class="checklist">
        <li><span><strong>Neue Adresse</strong> mit Postleitzahl</span></li>
        <li><span><strong>Einzugsdatum</strong></span></li>
        <li><span><strong>Zählernummer</strong> der neuen Wohnung (findet sich auf dem Zähler oder im Übergabe­protokoll)</span></li>
        <li><span><strong>Zählerstand am Einzugstag</strong> (bei der Wohnungsübergabe ablesen und festhalten)</span></li>
        <li><span><strong>Zählerstand der alten Wohnung am Auszugstag</strong> für die Schluss­abrechnung</span></li>
        <li><span><strong>Geschätzter Jahresverbrauch</strong> — wichtig für die Tarifwahl in der neuen Wohnung</span></li>
      </ul>

      <h2>Fristen im Blick behalten</h2>
      <p>Folgende Fristen sind beim Umzug wichtig:</p>
      <ul>
        <li><strong>Kündigungs- bzw. Umzugsmeldung</strong> beim bisherigen Anbieter: idealerweise zwei bis sechs Wochen vor dem Auszug.</li>
        <li><strong>Anmeldung neuer Tarif</strong>: vor dem Einzug — die meisten Anbieter brauchen wenige Tage Vorlauf.</li>
        <li><strong>Zählerstandsmeldung</strong>: schnell nach Einzug, damit die Abrechnung sauber abgegrenzt werden kann.</li>
      </ul>

      <div class="cta-inline">
        <div class="cta-inline-text">
          <h4>Tarif für die neue Adresse prüfen</h4>
          <p>Geben Sie beim Partnervergleich die PLZ der neuen Wohnung und Ihren erwarteten Jahresverbrauch ein.</p>
        </div>
        <a class="btn btn-primary" href="{CHECK24_LINK}" rel="nofollow sponsored noopener" target="_blank">Tarife für neue Adresse prüfen {ICON_ARROW}</a>
      </div>

      <h2>Was tun, wenn der Verbrauch in der neuen Wohnung anders ist?</h2>
      <p>Ändert sich Ihre Haushaltsgröße oder Wohnsituation deutlich (neuer Mitbewohner, Haushaltsgründung, größere Wohnung), kann der Verbrauch stark variieren. Schätzen Sie ihn realistisch ein — sehr niedrige Angaben können zu Abschlägen führen, die später nachgezahlt werden müssen. Ein zu hoher Abschlag bindet unnötig Liquidität, gleicht sich aber bei der Jahresabrechnung aus.</p>

      <p>Allgemeines zum Tarifvergleich finden Sie unter <a href="/stromtarif-vergleich/">Stromtarif vergleichen</a>, die Grundlagen zum Wechsel unter <a href="/stromanbieter-wechseln/">Stromanbieter wechseln</a>.</p>

    </div>
  </section>

  {render_faq_section(faq_pairs, "Häufige Fragen rund um den Umzug")}

  {cta_box(
      "Tarifvergleich für Ihre neue Adresse",
      "Vergleichen Sie unverbindlich, welche Stromtarife für Ihre neue Postleitzahl verfügbar sind. So gehen Sie nicht versehentlich in die teurere Grundversorgung.",
      "Tarife für neuen Wohnort prüfen"
  )}

</main>
{render_footer()}"""

    write_page("/stromanbieter-bei-umzug/", head + body)


if __name__ == "__main__":
    build_kosten_senken()
    build_oekostrom()
    build_umzug()
