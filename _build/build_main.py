"""Seiten 1-3: Startseite, Stromanbieter wechseln, Stromtarif vergleichen."""
import sys
sys.path.insert(0, '/home/claude/stromanbietervergleich/_build')
from templates import *


# =============================================================================
# 1. STARTSEITE (v3 — psychologisch fokussiert, Apple-Klarheit)
# =============================================================================
def build_home():
    # 5 FAQ — kompakt
    faq_pairs = [
        ("Kostet der Stromvergleich etwas?",
         "<p>Nein. Die Nutzung des Vergleichs bei CHECK24 ist für Sie kostenlos. Sie zahlen weder für den Vergleich noch entstehen zusätzliche Kosten, wenn Sie einen Tarif darüber abschließen.</p>"),
        ("Verkauft diese Website selbst Strom?",
         "<p>Nein. strompreis-vergleich.de ist ein Ratgeberportal und kein Stromanbieter. Den eigentlichen Tarifvergleich und Abschluss übernimmt CHECK24.</p>"),
        ("Welche Angaben brauche ich?",
         "<p>Für den Vergleich genügen Postleitzahl und ungefährer Jahresverbrauch in kWh. Den Verbrauch finden Sie auf Ihrer letzten Stromabrechnung. Richtwerte: rund 1.500 kWh (1 Person), 2.500 kWh (2 Personen), 3.500 kWh (3 Personen).</p>"),
        ("Muss ich meinen aktuellen Anbieter selbst kündigen?",
         "<p>In den meisten Fällen übernimmt der neue Anbieter die Kündigung beim bisherigen Versorger. Eine Ausnahme kann die Grundversorgung sein. Prüfen Sie die Angaben vor Abschluss.</p>"),
        ("Warum wird CHECK24 als Partner verwendet?",
         "<p>CHECK24 ist ein etabliertes Vergleichsportal mit breiter Tariflandschaft und aktuellen Preisen. Der Vergleich erfolgt direkt dort — am Tarif ändert sich für Sie nichts.</p>"),
    ]
    faq_jsonld = render_faq_jsonld(faq_pairs)

    head = render_head(
        title="Stromanbieter vergleichen | Tarife einfach prüfen",
        description="Strom ist teuer genug. Vergleichen Sie Stromtarife über CHECK24 — kostenlos, mit PLZ und Jahresverbrauch. Klare Preise, kein eigener Stromverkauf.",
        path="/",
        extra_jsonld=[faq_jsonld],
    )

    # Icons für "Warum jetzt prüfen?"
    icon_contract = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="9" y1="13" x2="15" y2="13"/><line x1="9" y1="17" x2="13" y2="17"/></svg>'
    icon_trend = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="22 12 18 8 13 13 9 9 2 16"/><polyline points="16 8 22 8 22 14"/></svg>'
    icon_decide = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><polyline points="9 12 11 14 15 10"/></svg>'

    body = f"""<body>
{render_header("/")}
<main id="main">

  <!-- HERO: Strom ist teuer genug. — links Statement, rechts Themen-Übersicht (nicht Verkauf).
       Headline und Supporting-Statement bleiben unverändert. -->
  <section class="hero">
    <div class="container">
      <div class="hero-grid">
        <div>
          <h1 class="hero-statement">Strom ist teuer genug.</h1>
          <p class="hero-supporting">Gerade in der wirtschaftlichen Situation verändern sich Tarife und Energiepreise ständig. Wer jetzt prüft, kann besser entscheiden und unnötige Kosten vermeiden.</p>
          <div class="hero-ctas">
            <a href="#warum-jetzt-pruefen" class="btn btn-secondary">Mehr zum Vorgehen {ICON_ARROW}</a>
          </div>
        </div>
        <aside class="hero-themen-card" aria-label="Themen-Übersicht">
          <h2 class="hero-themen-title">Worauf es beim Stromtarif wirklich ankommt</h2>
          <ul class="hero-themen-list">
            <li>
              <span class="hero-themen-text">
                <strong>Arbeitspreis</strong>
                <span>Der wichtigste Hebel bei höherem Verbrauch.</span>
              </span>
            </li>
            <li>
              <span class="hero-themen-text">
                <strong>Grundpreis</strong>
                <span>Feste Kosten unabhängig vom Verbrauch.</span>
              </span>
            </li>
            <li>
              <span class="hero-themen-text">
                <strong>Preisgarantie</strong>
                <span>Entscheidend ist der genaue Umfang.</span>
              </span>
            </li>
            <li>
              <span class="hero-themen-text">
                <strong>Bonusbedingungen</strong>
                <span>Im zweiten Jahr oft besonders wichtig.</span>
              </span>
            </li>
          </ul>
          <p class="hero-themen-footer">Diese Punkte erklären wir auf dieser Seite einfach und verständlich.</p>
        </aside>
      </div>
    </div>
  </section>

  {trust_bar()}

  <!-- WARUM JETZT PRÜFEN -->
  <section class="section" id="warum-jetzt-pruefen">
    <div class="container">
      <div class="section-header">
        <span class="eyebrow">Hintergrund</span>
        <h2>Warum jetzt prüfen?</h2>
        <p>Viele Stromverträge laufen jahrelang weiter. Tarife und Energiepreise verändern sich jedoch regelmäßig. Ein kurzer Vergleich kann helfen, den eigenen Tarif besser einzuordnen und unnötige Kosten zu vermeiden.</p>
      </div>
      <div class="why-now-grid">
        <div class="why-now-card">
          <span class="why-icon" aria-hidden="true">{icon_contract}</span>
          <h3>Bestehender Vertrag</h3>
          <p>Wer seinen Tarif länger nicht geprüft hat, weiß oft nicht, welche Konditionen gerade gelten. Ein Blick auf Arbeitspreis und Grundpreis schafft Klarheit.</p>
        </div>
        <div class="why-now-card">
          <span class="why-icon" aria-hidden="true">{icon_trend}</span>
          <h3>Markt verändert sich</h3>
          <p>Energiepreise, gesetzliche Umlagen und Anbieterangebote ändern sich regelmäßig. Was vor zwei Jahren ein guter Tarif war, muss es heute nicht mehr sein.</p>
        </div>
        <div class="why-now-card">
          <span class="why-icon" aria-hidden="true">{icon_decide}</span>
          <h3>Besser entscheiden</h3>
          <p>Wer den eigenen Tarif kennt und passende Alternativen sieht, kann ruhiger und informierter entscheiden — ohne Druck und ohne Eile.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- VERGLEICHSBOX als eigene Sektion nach dem ersten Scrollbereich
       (statt prominent im Hero) — Transparenz zu CHECK24 bleibt erhalten. -->
  <section class="section section-soft" id="vergleich-starten">
    <div class="container">
      <div class="section-header">
        <span class="eyebrow">Vergleichen</span>
        <h2>Wenn Sie bereit sind: Tarife direkt prüfen</h2>
        <p>Der eigentliche Tarifvergleich erfolgt bei unserem Partner CHECK24. Sie brauchen nur Postleitzahl und Jahresverbrauch in kWh — strompreis-vergleich.de verkauft selbst keinen Strom.</p>
      </div>
      <div class="hero-grid">
        <div>
          <h3 style="font-size:1.35rem; margin-bottom:1rem;">Was Sie bekommen</h3>
          <ul class="checklist">
            <li>Passende Tarife für Ihre Postleitzahl, sortierbar nach Effektivpreis</li>
            <li>Filter nach Laufzeit, Preisgarantie, Ökostrom und Bonus</li>
            <li>Klare Aufstellung von Arbeitspreis, Grundpreis und Bonusbedingungen</li>
            <li>Wechsel-Service direkt beim Anbieter</li>
          </ul>
          <p class="hero-disclaimer" style="margin-top:1.5rem;">Der Vergleich erfolgt über CHECK24. strompreis-vergleich.de ist ein Ratgeberportal und verkauft keinen eigenen Strom.</p>
        </div>
        {compare_box()}
      </div>
    </div>
  </section>

  <!-- SO FUNKTIONIERT ES — 3 Schritte -->
  <section class="section section-soft" id="so-funktioniert-es">
    <div class="container">
      <div class="section-header">
        <span class="eyebrow">So funktioniert es</span>
        <h2>In drei Schritten zum passenden Tarif</h2>
      </div>
      <div class="steps-3">
        <div class="step-card">
          <span class="step-num">1</span>
          <h3>PLZ und Verbrauch bereithalten</h3>
          <p>Ihre Postleitzahl bestimmt verfügbare Anbieter. Den Jahresverbrauch in kWh finden Sie auf der letzten Stromabrechnung.</p>
        </div>
        <div class="step-card">
          <span class="step-num">2</span>
          <h3>Tarife bei CHECK24 vergleichen</h3>
          <p>CHECK24 zeigt passende Tarife mit aktuellen Preisen. Filtern Sie nach Laufzeit, Preisgarantie oder Ökostrom.</p>
        </div>
        <div class="step-card">
          <span class="step-num">3</span>
          <h3>Tarifdetails prüfen und Antrag stellen</h3>
          <p>Achten Sie auf Arbeitspreis, Grundpreis, Bonusbedingungen und Kündigungsfrist. Der Anbieterwechsel läuft anschließend automatisch.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- WORAUF ACHTEN -->
  <section class="section" id="worauf-achten">
    <div class="container">
      <div class="section-header">
        <span class="eyebrow">Vor dem Abschluss</span>
        <h2>Worauf Sie beim Stromvergleich achten sollten</h2>
        <p>Der höchste Bonus ist nicht automatisch der beste Tarif. Diese Punkte lohnen einen genauen Blick.</p>
      </div>
      <div class="criteria-box">
        <ul class="criteria-list">
          <li><span class="crit-text"><strong>Arbeitspreis (pro kWh)</strong><span>Der wichtigste Hebel bei höherem Verbrauch.</span></span></li>
          <li><span class="crit-text"><strong>Grundpreis (pro Monat oder Jahr)</strong><span>Fixe Kosten unabhängig vom Verbrauch.</span></span></li>
          <li><span class="crit-text"><strong>Vertragslaufzeit</strong><span>Kürzere Laufzeit (12 Monate) bietet mehr Flexibilität.</span></span></li>
          <li><span class="crit-text"><strong>Preisgarantie</strong><span>Achten Sie auf den Umfang — nicht alle decken alle Bestandteile ab.</span></span></li>
          <li><span class="crit-text"><strong>Bonusbedingungen</strong><span>Boni nur im ersten Jahr beeinflussen den Folgepreis.</span></span></li>
          <li><span class="crit-text"><strong>Kündigungsfrist</strong><span>Übliche Fristen liegen bei 4 bis 6 Wochen.</span></span></li>
          <li><span class="crit-text"><strong>Ökostrom-Filter</strong><span>Falls gewünscht, gezielt nach Ökotarifen filtern.</span></span></li>
          <li><span class="crit-text"><strong>Seriöse Anbieter</strong><span>Klarer Kundenservice und transparente Preise als Pluspunkte.</span></span></li>
        </ul>
        <p class="criteria-footnote">Tipp: Sortieren Sie bei CHECK24 nicht nur nach Bonus, sondern nach Effektivpreis im ersten und zweiten Jahr.</p>
      </div>
    </div>
  </section>

  <!-- FAQ -->
  {render_faq_section(faq_pairs, "Häufig gestellte Fragen")}

  <!-- FINALER CTA -->
  {final_cta(
      title="Bereit, Ihren Tarif zu prüfen?",
      text="Geben Sie bei CHECK24 Postleitzahl und Jahresverbrauch ein und vergleichen Sie passende Tarife für Ihre Region.",
      button="Jetzt bei CHECK24 prüfen"
  )}

</main>
{render_footer()}"""

    write_page("/", head + body)


# =============================================================================
# 2. STROMANBIETER WECHSELN
# =============================================================================
def build_wechseln():
    breadcrumb_items = [("Start", "/"), ("Stromanbieter wechseln", "/stromanbieter-wechseln/")]
    breadcrumb_html, breadcrumb_jsonld = render_breadcrumb(breadcrumb_items)

    faq_pairs = [
        ("Wann lohnt sich ein Anbieterwechsel?",
         "<p>Ein Wechsel kann sich lohnen, wenn Sie noch in der Grundversorgung sind, Ihr aktueller Tarif teurer geworden ist oder eine Preiserhöhung angekündigt wurde. Auch wer seit Jahren beim gleichen Anbieter ist, hat oft Tarife, die nicht mehr aktuell sind.</p>"),
        ("Wie lange dauert ein Stromanbieterwechsel?",
         "<p>In der Regel dauert der Wechsel zwischen zwei und sechs Wochen. Der neue Anbieter koordiniert den Termin mit dem alten Versorger.</p>"),
        ("Bleibt mein Strom während des Wechsels an?",
         "<p>Ja. Der Stromfluss ist gesetzlich auch während eines Anbieterwechsels gesichert. Sollte der neue Vertrag nicht zustande kommen, übernimmt vorübergehend der örtliche Grundversorger.</p>"),
        ("Kann ich auch aus einem laufenden Vertrag wechseln?",
         "<p>Das hängt von Ihrer Kündigungsfrist und Vertragslaufzeit ab. Bei Preiserhöhungen besteht häufig ein Sonder­kündigungsrecht — prüfen Sie das Schreiben Ihres Anbieters genau.</p>"),
        ("Was passiert mit meinem Zähler?",
         "<p>Der Zähler bleibt unverändert. Nur der Tarif und der vertragliche Anbieter wechseln. Eine Ablesung des Zähler­stands ist üblich, damit der bisherige Versorger korrekt abrechnen kann.</p>"),
    ]
    faq_jsonld = render_faq_jsonld(faq_pairs)

    head = render_head(
        title="Stromanbieter wechseln: So funktioniert der Wechsel",
        description="Anleitung zum Stromanbieterwechsel: Kündigungsfrist, Vergleich, Wechselantrag und Sonderkündigungsrecht — Schritt für Schritt erklärt.",
        path="/stromanbieter-wechseln/",
        extra_jsonld=[breadcrumb_jsonld, faq_jsonld],
    )

    body = f"""<body>
{render_header("/stromanbieter-wechseln/")}
<main id="main">

  <header class="article-header">
    <div class="container-narrow">
      {breadcrumb_html}
      <h1>Stromanbieter wechseln: So funktioniert der Wechsel</h1>
      <p class="lead">Ein Anbieterwechsel ist heute unkomplizierter, als viele befürchten. Diese Anleitung erklärt, wann sich der Wechsel lohnt, welche Daten Sie benötigen und worauf Sie achten sollten.</p>
    </div>
  </header>

  <section class="article-body">
    <div class="container-narrow">

      <div class="summary-box">
        <span class="summary-label">Kurz erklärt</span>
        <p>Ein Stromanbieterwechsel funktioniert in vier Schritten: Verbrauchsdaten zusammenstellen, Tarife vergleichen, Vertrag online beantragen, Bestätigung abwarten. Der neue Anbieter übernimmt in der Regel die Kündigung beim alten Versorger. Der Strom fließt ohne Unterbrechung weiter.</p>
      </div>

      <h2>Wann lohnt sich ein Wechsel?</h2>
      <p>Ein Anbieterwechsel kann finanziell und vertraglich sinnvoll sein, wenn einer der folgenden Punkte zutrifft. Eine pauschale Ersparnis lässt sich nicht versprechen — wie viel Sie tatsächlich sparen, hängt von Ihrem aktuellen Tarif, Ihrem Verbrauch und Ihrer Region ab.</p>
      <ul>
        <li>Sie befinden sich noch in der <strong>Grundversorgung</strong> — diese ist häufig teurer als alternative Tarife.</li>
        <li>Ihr Anbieter hat eine <strong>Preiserhöhung</strong> angekündigt oder bereits umgesetzt.</li>
        <li>Sie haben Ihren Tarif seit <strong>mehreren Jahren nicht geprüft</strong>.</li>
        <li>Sie möchten gezielt auf <strong>Ökostrom</strong> umstellen.</li>
        <li>Sie ziehen um und haben damit ohnehin Anlass, den Tarif neu zu wählen.</li>
      </ul>

      <h2>Welche Daten brauche ich für den Wechsel?</h2>
      <p>Für den Vergleich und den späteren Wechselantrag halten Sie idealerweise folgende Angaben bereit:</p>
      <ul class="checklist">
        <li><span><strong>Postleitzahl</strong> — Tarife sind regional unterschiedlich, weil die Netzentgelte je nach Versorgungsgebiet variieren.</span></li>
        <li><span><strong>Jahresverbrauch in kWh</strong> — auf Ihrer letzten Strom­abrechnung zu finden. Richtwerte: ca. 1.500 kWh (1 Person), 2.500 kWh (2 Personen), 3.500 kWh (3 Personen), 4.500 kWh (4 Personen).</span></li>
        <li><span><strong>Aktueller Anbieter und Tarifname</strong> — hilfreich, aber für viele Vergleiche nicht zwingend nötig.</span></li>
        <li><span><strong>Zählernummer und letzter Zählerstand</strong> — werden beim Antrag abgefragt.</span></li>
        <li><span><strong>Bankverbindung</strong> — für SEPA-Lastschrift.</span></li>
      </ul>

      {AFFILIATE_NOTICE_INLINE}

      <h2>Wie funktioniert der Wechsel konkret?</h2>
      <p>Der Ablauf ist in den meisten Fällen identisch:</p>
      <ol>
        <li>Sie nutzen einen Vergleichsrechner (z. B. den unseres Partners), geben PLZ und Verbrauch ein und erhalten passende Tarife.</li>
        <li>Sie wählen einen Tarif aus und stellen den Wechselantrag online beim neuen Anbieter.</li>
        <li>Der neue Anbieter übernimmt die <strong>Kündigung Ihres bisherigen Vertrags</strong> und meldet Sie beim Netzbetreiber an.</li>
        <li>Sie erhalten eine Bestätigung — mit dem Termin, ab dem der neue Tarif gilt.</li>
        <li>Zum Wechselzeitpunkt notieren Sie den <strong>Zählerstand</strong> und übermitteln ihn dem alten Anbieter für die Schluss­abrechnung.</li>
      </ol>

      <div class="cta-inline">
        <div class="cta-inline-text">
          <h4>Tarife in Ihrer Region prüfen</h4>
          <p>Vergleichen Sie unverbindlich, welche Tarife für Ihre PLZ und Ihren Verbrauch verfügbar sind.</p>
        </div>
        <a class="btn btn-primary" href="{CHECK24_LINK}" rel="nofollow sponsored noopener" target="_blank">Wechselmöglichkeiten prüfen {ICON_ARROW}</a>
      </div>

      <h2>Muss ich selbst kündigen?</h2>
      <p>In der Regel <strong>nein</strong>. Der neue Anbieter übernimmt die Kündigung des Altvertrags. Eine Ausnahme: Wenn Sie sich noch in der <strong>Grundversorgung</strong> befinden, gilt für Sie eine kurze Kündigungsfrist von zwei Wochen — hier kann es im Einzelfall sinnvoll sein, die Kündigung selbst auszusprechen. Lesen Sie im Antrag des neuen Anbieters genau nach, welche Variante vorgesehen ist.</p>

      <div class="info-box warning">
        <h3>Sonderkündigungsrecht bei Preiserhöhungen</h3>
        <p>Hat Ihr Anbieter eine Preiserhöhung angekündigt, haben Sie in der Regel ein Sonderkündigungsrecht — meist mit einer Frist von 14 Tagen ab Mitteilung. Prüfen Sie das Schreiben Ihres Anbieters sorgfältig und reagieren Sie zeitnah, falls Sie wechseln möchten.</p>
      </div>

      <h2>Was passiert bei einem Umzug?</h2>
      <p>Ein Umzug ist ein guter Anlass, den Stromtarif neu zu prüfen. In der neuen Wohnung greift zunächst der örtliche <strong>Grundversorger</strong>, sofern Sie keinen anderen Vertrag abgeschlossen haben. Sie können aber bereits vor oder zum Einzug einen neuen Tarif wählen. Mehr dazu in unserem Ratgeber <a href="/stromanbieter-bei-umzug/">Stromanbieter bei Umzug</a>.</p>

      <h2>Worauf sollte ich bei der Vertragslaufzeit achten?</h2>
      <p>Übliche Mindestvertragslaufzeiten liegen zwischen 12 und 24 Monaten. Kürzere Laufzeiten bieten mehr Flexibilität, längere Laufzeiten können in manchen Fällen mit niedrigeren Preisen kombiniert sein. Achten Sie zusätzlich auf:</p>
      <ul>
        <li><strong>Kündigungsfrist</strong> — meist 4 bis 6 Wochen vor Vertragsende.</li>
        <li><strong>Verlängerungszeitraum</strong> — verlängert sich der Vertrag automatisch um 12 oder nur 3 Monate, wenn nicht gekündigt wird?</li>
        <li><strong>Preisgarantie</strong> — und vor allem, was genau garantiert ist (eingeschränkt vs. umfassend).</li>
      </ul>

      <p>Die einzelnen Begriffe erklären wir verständlich auf der Seite <a href="/stromtarif-verstehen/">Stromtarif verstehen</a>. Worauf Sie beim direkten Vergleich achten, lesen Sie unter <a href="/stromtarif-vergleich/">Stromtarif vergleichen</a>.</p>

    </div>
  </section>

  {render_faq_section(faq_pairs, "Häufige Fragen zum Anbieterwechsel")}

  {cta_box(
      "Tarifvergleich für Ihre PLZ",
      "Prüfen Sie unverbindlich, welche Stromtarife für Ihre Region und Ihren Verbrauch verfügbar sind. Der Vergleich ist für Sie kostenlos.",
      "Jetzt Wechselmöglichkeiten prüfen"
  )}

</main>
{render_footer()}"""

    write_page("/stromanbieter-wechseln/", head + body)


# =============================================================================
# 3. STROMTARIF VERGLEICHEN
# =============================================================================
def build_vergleich():
    breadcrumb_items = [("Start", "/"), ("Stromtarif vergleichen", "/stromtarif-vergleich/")]
    breadcrumb_html, breadcrumb_jsonld = render_breadcrumb(breadcrumb_items)

    faq_pairs = [
        ("Warum unterscheiden sich Strompreise je nach Postleitzahl?",
         "<p>Strompreise enthalten regionale Netzentgelte. Diese werden vom örtlichen Netzbetreiber erhoben und sind in jeder Region unterschiedlich hoch. Deshalb kann derselbe Anbieter in Köln einen anderen Preis aufrufen als in Rostock.</p>"),
        ("Wie wichtig ist der Bonus beim Tarifvergleich?",
         "<p>Boni reduzieren die Kosten im ersten Jahr — sind aber einmalig. Im zweiten Jahr fällt der Bonus weg, der reguläre Preis greift. Achten Sie deshalb auch auf den Preis ohne Bonus und auf die Konditionen nach Ablauf der Mindestlaufzeit.</p>"),
        ("Was bedeutet eingeschränkte Preisgarantie?",
         "<p>Eine eingeschränkte Preisgarantie deckt nur einen Teil des Strompreises ab — meist den Anteil, den der Anbieter selbst beeinflussen kann. Steuern, Abgaben und Netzentgelte können trotzdem steigen. Eine umfassende Preisgarantie schließt mehr Bestandteile ein, ist aber seltener und meist mit höherem Grundpreis verbunden.</p>"),
        ("Sollte ich Tarife mit Vorkasse oder Pakettarife wählen?",
         "<p>Vorkasse- und Pakettarife haben in der Vergangenheit zu Problemen geführt, wenn Anbieter zahlungsunfähig wurden. Die meisten Vergleichsportale schließen solche Tarife inzwischen aus der Standardliste aus. Wir empfehlen Tarife mit nachgelagerter Abrechnung.</p>"),
        ("Wie lange ist die ideale Vertragslaufzeit?",
         "<p>Das hängt von Ihrer Risikobereitschaft ab. Kurze Laufzeiten (12 Monate) bieten Flexibilität, längere Laufzeiten manchmal stabilere Preise. Eine Mindestlaufzeit über 24 Monate ist selten empfehlenswert.</p>"),
    ]
    faq_jsonld = render_faq_jsonld(faq_pairs)

    head = render_head(
        title="Stromtarife vergleichen: Worauf Sie achten sollten",
        description="Stromtarife richtig vergleichen: Arbeitspreis, Grundpreis, Bonus, Preisgarantie, Laufzeit und Kündigungsfrist verständlich erklärt.",
        path="/stromtarif-vergleich/",
        extra_jsonld=[breadcrumb_jsonld, faq_jsonld],
    )

    body = f"""<body>
{render_header("/stromtarif-vergleich/")}
<main id="main">

  <header class="article-header">
    <div class="container-narrow">
      {breadcrumb_html}
      <h1>Stromtarife vergleichen: Worauf Sie achten sollten</h1>
      <p class="lead">Der billigste Tarif ist nicht automatisch der beste. Wir erklären, welche Tarifbestandteile zusammenspielen und welche Filter beim Vergleich wirklich helfen.</p>
    </div>
  </header>

  <section class="article-body">
    <div class="container-narrow">

      <div class="summary-box">
        <span class="summary-label">Kurz erklärt</span>
        <p>Ein fairer Stromtarifvergleich berücksichtigt Arbeitspreis und Grundpreis gemeinsam, prüft die Vertragslaufzeit, die Kündigungsfrist und die Preisgarantie. Boni können kurzfristig Geld sparen, sagen aber wenig über den Tarif im zweiten Jahr aus. Konkrete Tarife sehen Sie erst beim Partnervergleich nach Eingabe von PLZ und Verbrauch.</p>
      </div>

      <h2>Warum Tarife je nach PLZ unterschiedlich sind</h2>
      <p>Der Strompreis besteht nicht aus einer einzigen Zahl. Er setzt sich zusammen aus dem reinen Energiepreis, den Netzentgelten und staatlichen Abgaben wie Steuern und Umlagen. Die <strong>Netzentgelte</strong> werden vom örtlichen Netzbetreiber erhoben und unterscheiden sich von Region zu Region. Deshalb kann derselbe Anbieter in zwei Städten unterschiedliche Preise verlangen — und deshalb braucht jeder Vergleich Ihre Postleitzahl.</p>

      <h2>Welche Angaben braucht der Vergleichsrechner?</h2>
      <ul class="checklist">
        <li><span><strong>Postleitzahl</strong> — bestimmt das Netzgebiet und damit die regionalen Tarife.</span></li>
        <li><span><strong>Jahresverbrauch in kWh</strong> — der wichtigste Faktor für die Berechnung. Auf Ihrer letzten Abrechnung zu finden.</span></li>
        <li><span><strong>Optional: Tarifart</strong> — Eintarif (ein Preis rund um die Uhr), Doppeltarif (Tag/Nacht) oder Wärmestrom für Nachtspeicherheizungen.</span></li>
        <li><span><strong>Optional: Filter</strong> — z. B. Ökostrom, kurze Laufzeit, lange Preisgarantie, kein Bonus.</span></li>
      </ul>

      <h2>Die wichtigsten Tarifbestandteile</h2>

      <h3>Arbeitspreis</h3>
      <p>Der Preis pro verbrauchter Kilowatt­stunde, angegeben in Cent. Multipliziert mit Ihrem Jahresverbrauch ergibt er den verbrauchsabhängigen Teil Ihrer Stromkosten.</p>

      <h3>Grundpreis</h3>
      <p>Ein fester monatlicher (oder jährlicher) Betrag — unabhängig davon, wie viel Strom Sie verbrauchen. Bei niedrigem Verbrauch wirkt sich ein hoher Grundpreis stärker aus.</p>

      <h3>Bonus</h3>
      <p>Viele Tarife enthalten einen Sofort- oder Neukundenbonus. Diese Boni sind einmalig — sie reduzieren die Kosten im ersten Jahr, fallen aber im zweiten Jahr weg. Achten Sie auch auf die Kosten <em>nach Ablauf der Mindestlaufzeit</em>.</p>

      <h3>Preisgarantie</h3>
      <p>Eine Preisgarantie kann vor bestimmten Preiserhöhungen schützen. Wichtig ist die Unterscheidung:</p>
      <ul>
        <li><strong>Eingeschränkte Preisgarantie:</strong> deckt nur den vom Anbieter beeinflussbaren Teil ab. Steuern, Abgaben und Netzentgelte können trotzdem steigen.</li>
        <li><strong>Umfassende Preisgarantie:</strong> schließt mehr Bestandteile ein und gibt mehr Planungssicherheit — ist aber oft an einen höheren Grundpreis gekoppelt.</li>
      </ul>

      <h3>Vertragslaufzeit und Kündigungsfrist</h3>
      <p>Kurze Laufzeiten (12 Monate) bieten Flexibilität. Längere Laufzeiten können stabilere Preise bedeuten. Die Kündigungsfrist liegt meist bei 4 bis 6 Wochen — und der Vertrag verlängert sich automatisch, wenn nicht rechtzeitig gekündigt wird.</p>

      <h3>Ökostromfilter</h3>
      <p>Wenn Ihnen die Stromherkunft wichtig ist, können Sie Ökostromtarife gezielt filtern. Beachten Sie, dass nicht jedes Ökostrom-Label gleich streng ist — Details dazu in unserem Ratgeber <a href="/oekostrom-vergleich/">Ökostrom Vergleich</a>.</p>

      {AFFILIATE_NOTICE_INLINE}

      <h2>Worauf Sie besonders achten sollten</h2>
      <ul class="checklist warn">
        <li><span><strong>Vorkasse-Tarife vermeiden</strong> — bei Anbieter­insolvenz droht Verlust.</span></li>
        <li><span><strong>Tarife mit Kaution kritisch prüfen</strong> — selten kundenfreundlich.</span></li>
        <li><span><strong>Vertragslaufzeiten über 24 Monate</strong> — selten sinnvoll.</span></li>
        <li><span><strong>Automatische Verlängerung um 12 Monate</strong> — wenn möglich kürzere Verlängerung wählen (z. B. 3 Monate).</span></li>
        <li><span><strong>Tarife mit unklarer Preisgarantie</strong> — Bedingungen vor Abschluss genau lesen.</span></li>
      </ul>

      <div class="cta-inline">
        <div class="cta-inline-text">
          <h4>Tarife jetzt unverbindlich vergleichen</h4>
          <p>Geben Sie PLZ und Verbrauch beim Partnervergleich ein — und sehen Sie reale Tarife für Ihre Adresse.</p>
        </div>
        <a class="btn btn-primary" href="{CHECK24_LINK}" rel="nofollow sponsored noopener" target="_blank">Stromtarife beim Partner prüfen {ICON_ARROW}</a>
      </div>

      <h2>So lesen Sie das Vergleichsergebnis</h2>
      <p>Die meisten Vergleiche zeigen pro Tarif den voraussichtlichen Jahrespreis (Grund- + Arbeitspreis, abzüglich Bonus). Sortieren Sie nicht nur nach Preis: filtern Sie zusätzlich nach kurzer Laufzeit, sinnvoller Preisgarantie und seriöser Bewertung. Wenn ein Tarif deutlich günstiger als die Konkurrenz ist, prüfen Sie das Kleingedruckte besonders sorgfältig.</p>

      <p>Mehr zu den einzelnen Begriffen finden Sie unter <a href="/stromtarif-verstehen/">Stromtarif verstehen</a>. Wenn Sie wirklich wechseln möchten, lesen Sie <a href="/stromanbieter-wechseln/">Stromanbieter wechseln</a>.</p>

    </div>
  </section>

  {render_faq_section(faq_pairs, "Häufige Fragen zum Tarifvergleich")}

  {cta_box(
      "Stromtarife für Ihre Region",
      "Sehen Sie sich reale Tarife auf Basis Ihrer Postleitzahl und Ihres Verbrauchs an — beim geprüften Partner.",
      "Stromvergleich starten"
  )}

</main>
{render_footer()}"""

    write_page("/stromtarif-vergleich/", head + body)


if __name__ == "__main__":
    build_home()
    build_wechseln()
    build_vergleich()
