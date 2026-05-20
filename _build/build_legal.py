"""Seiten 9-12: Über uns, Impressum, Datenschutz, Affiliate-Hinweis."""
import sys
sys.path.insert(0, '/home/claude/stromanbietervergleich/_build')
from templates import *


# =============================================================================
# 9. ÜBER UNS
# =============================================================================
def build_ueber():
    breadcrumb_items = [("Start", "/"), ("Über uns", "/ueber-uns/")]
    breadcrumb_html, breadcrumb_jsonld = render_breadcrumb(breadcrumb_items)

    head = render_head(
        title="Über uns — strompreis-vergleich.de",
        description="Hintergrund zu strompreis-vergleich.de: Wer wir sind, wie unser Ratgeberportal funktioniert und warum wir mit einem Vergleichspartner zusammenarbeiten.",
        path="/ueber-uns/",
        extra_jsonld=[breadcrumb_jsonld],
    )

    body = f"""<body>
{render_header("/ueber-uns/")}
<main id="main">

  <header class="article-header">
    <div class="container-narrow">
      {breadcrumb_html}
      <h1>Über uns</h1>
      <p class="lead">strompreis-vergleich.de ist ein Ratgeberportal für Stromkunden in Deutschland. Unser Ziel ist es, Tarife verständlich zu machen und Menschen bei einer informierten Entscheidung zu unterstützen.</p>
    </div>
  </header>

  <section class="article-body">
    <div class="container-narrow">

      <h2>Was wir tun</h2>
      <p>Wir erklären in einfacher Sprache, was Stromtarife ausmacht: Arbeitspreis, Grundpreis, Bonus, Preisgarantie, Vertragslaufzeit, Kündigungsfrist. Wir helfen Ihnen, einen Tarif einzuordnen, bevor Sie ihn abschließen — und wir benennen, worauf bei einem Wechsel zu achten ist.</p>

      <h2>Was wir nicht tun</h2>
      <ul>
        <li>Wir verkaufen <strong>keinen eigenen Strom</strong>.</li>
        <li>Wir geben <strong>keine Garantie auf konkrete Ersparnisse</strong> — solche Versprechen wären unseriös, weil Tarife und Verbräuche individuell sind.</li>
        <li>Wir erfinden <strong>keine Preise und keine Anbieterrankings</strong> — den konkreten Tarifvergleich übernimmt unser Partner mit aktuellen Daten.</li>
        <li>Wir veröffentlichen <strong>keine Tarif­empfehlungen einzelner Anbieter</strong> — die passende Wahl hängt von Ihrer Postleitzahl, Ihrem Verbrauch und Ihren Präferenzen ab.</li>
      </ul>

      <h2>Wie wir uns finanzieren</h2>
      <p>Wir verkaufen keinen eigenen Strom. Unser Portal wird über die Kooperation mit unserem Vergleichspartner CHECK24 finanziert. Mehr Details dazu finden Sie auf unserer Seite <a href="/affiliate-hinweis/">Affiliate-Hinweis</a>.</p>

      <h2>Warum überhaupt ein Ratgeberportal?</h2>
      <p>Die Tariflandschaft ist groß, die Begriffe sind komplex, und viele Menschen sind unsicher, wie sie einen guten von einem schlechten Tarif unterscheiden sollen. Wir wollen diese Hürde senken — mit klaren Erklärungen, ohne aggressive Werbung und ohne falsche Versprechen.</p>

      <h2>Kontakt</h2>
      <p>Hinweise, Korrekturen, Fragen? Wir freuen uns über Rückmeldungen.</p>
      <div class="info-box">
        <p style="margin-bottom:0"><strong>Kontakt:</strong> [E-Mail einfügen]</p>
      </div>

      {AFFILIATE_NOTICE_INLINE}

    </div>
  </section>

</main>
{render_footer()}"""

    write_page("/ueber-uns/", head + body)


# =============================================================================
# 10. IMPRESSUM
# =============================================================================
def build_impressum():
    breadcrumb_items = [("Start", "/"), ("Impressum", "/impressum/")]
    breadcrumb_html, breadcrumb_jsonld = render_breadcrumb(breadcrumb_items)

    head = render_head(
        title="Impressum — strompreis-vergleich.de",
        description="Impressum und Kontaktangaben gemäß § 5 DDG für strompreis-vergleich.de.",
        path="/impressum/",
        extra_jsonld=[breadcrumb_jsonld],
    )

    body = f"""<body>
{render_header("/impressum/")}
<main id="main">

  <header class="article-header">
    <div class="container-narrow">
      {breadcrumb_html}
      <h1>Impressum</h1>
      <p class="lead">Angaben gemäß § 5 DDG (Digitale-Dienste-Gesetz, in Kraft seit 14. Mai 2024 — Nachfolger des TMG).</p>
    </div>
  </header>

  <section class="article-body">
    <div class="container-narrow">

      <div class="info-box warning">
        <h3>Hinweis</h3>
        <p style="margin-bottom:0">Dieser Text ist ein Platzhalter und muss vor Veröffentlichung rechtlich geprüft und an die tatsächliche Anbieter­situation der Website angepasst werden.</p>
      </div>

      <h2>Diensteanbieter</h2>
      <p>
        [Name / Firma einfügen]<br>
        [Straße und Hausnummer einfügen]<br>
        [PLZ und Ort einfügen]<br>
        [Land einfügen]
      </p>

      <h2>Kontakt</h2>
      <p>
        Telefon: [Telefon optional einfügen]<br>
        E-Mail: [E-Mail einfügen]
      </p>

      <h2>Vertreten durch</h2>
      <p>[Vertretungs­berechtigte Person(en) einfügen]</p>

      <h2>Umsatzsteuer-ID</h2>
      <p>Umsatzsteuer-Identifikations­nummer gemäß § 27 a Umsatzsteuer­gesetz:<br>
      [USt-ID optional einfügen]</p>

      <h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2>
      <p>
        [Name einfügen]<br>
        [Adresse einfügen]
      </p>

      <h2>Streitschlichtung</h2>
      <p>Die Europäische Kommission stellt eine Plattform zur Online-Streitbeilegung (OS) bereit: <a href="https://ec.europa.eu/consumers/odr/" rel="noopener" target="_blank">https://ec.europa.eu/consumers/odr/</a>. Unsere E-Mail-Adresse finden Sie oben im Impressum.</p>
      <p>Wir sind nicht bereit oder verpflichtet, an Streitbeilegungs­verfahren vor einer Verbraucher­schlichtungs­stelle teilzunehmen.</p>

      <h2>Haftung für Inhalte</h2>
      <p>Als Diensteanbieter sind wir gemäß § 7 Abs. 1 DDG für eigene Inhalte auf diesen Seiten nach den allgemeinen Gesetzen verantwortlich. Nach §§ 8 bis 10 DDG sind wir als Diensteanbieter jedoch nicht verpflichtet, übermittelte oder gespeicherte fremde Informationen zu überwachen oder nach Umständen zu forschen, die auf eine rechtswidrige Tätigkeit hinweisen.</p>

      <h2>Haftung für Links</h2>
      <p>Unser Angebot enthält Links zu externen Websites Dritter, auf deren Inhalte wir keinen Einfluss haben. Deshalb können wir für diese fremden Inhalte auch keine Gewähr übernehmen. Für die Inhalte der verlinkten Seiten ist stets der jeweilige Anbieter oder Betreiber der Seiten verantwortlich.</p>

      <h2>Urheberrecht</h2>
      <p>Die durch die Seitenbetreiber erstellten Inhalte und Werke auf diesen Seiten unterliegen dem deutschen Urheberrecht. Die Vervielfältigung, Bearbeitung, Verbreitung und jede Art der Verwertung außerhalb der Grenzen des Urheberrechts bedürfen der schriftlichen Zustimmung des jeweiligen Autors bzw. Erstellers.</p>

    </div>
  </section>

</main>
{render_footer()}"""

    write_page("/impressum/", head + body)


# =============================================================================
# 11. DATENSCHUTZ
# =============================================================================
def build_datenschutz():
    breadcrumb_items = [("Start", "/"), ("Datenschutz", "/datenschutz/")]
    breadcrumb_html, breadcrumb_jsonld = render_breadcrumb(breadcrumb_items)

    head = render_head(
        title="Datenschutz­erklärung — strompreis-vergleich.de",
        description="Datenschutzerklärung von strompreis-vergleich.de gemäß DSGVO. Informationen zur Verarbeitung personenbezogener Daten.",
        path="/datenschutz/",
        extra_jsonld=[breadcrumb_jsonld],
    )

    body = f"""<body>
{render_header("/datenschutz/")}
<main id="main">

  <header class="article-header">
    <div class="container-narrow">
      {breadcrumb_html}
      <h1>Datenschutz­erklärung</h1>
      <p class="lead">Information zur Verarbeitung personenbezogener Daten beim Besuch dieser Website — gemäß Datenschutz-Grundverordnung (DSGVO).</p>
    </div>
  </header>

  <section class="article-body">
    <div class="container-narrow">

      <div class="info-box warning">
        <h3>Hinweis</h3>
        <p style="margin-bottom:0">Dieser Text ist ein Platzhalter und muss vor Veröffentlichung rechtlich geprüft und an die tatsächlich eingesetzten Technologien (z. B. Hosting, Analytics, Cookies) angepasst werden.</p>
      </div>

      <h2>1. Verantwortlicher</h2>
      <p>
        [Name / Firma einfügen]<br>
        [Adresse einfügen]<br>
        E-Mail: [E-Mail einfügen]
      </p>

      <h2>2. Allgemeines zur Datenverarbeitung</h2>
      <p>Wir verarbeiten personenbezogene Daten unserer Nutzer grundsätzlich nur, soweit dies zur Bereitstellung einer funktionsfähigen Website sowie unserer Inhalte erforderlich ist. Die Verarbeitung erfolgt regelmäßig nur nach Einwilligung des Nutzers oder soweit eine Rechtsgrundlage die Verarbeitung gestattet.</p>

      <h2>3. Server-Logfiles</h2>
      <p>Bei jedem Aufruf werden vom Server automatisch Informationen erfasst, die Ihr Browser an uns übermittelt — z. B. Browsertyp, Betriebssystem, Referrer-URL, Hostname des zugreifenden Rechners und Uhrzeit der Server­anfrage. Diese Daten sind nicht bestimmten Personen zuordenbar und werden nicht mit anderen Datenquellen zusammengeführt.</p>

      <h2>4. Cookies und Zugriffe auf Endgeräte</h2>
      <p>Diese Website verwendet [ggf. Cookies einsetzen: technisch erforderliche / funktionale / Analyse-Cookies — bitte rechtlich prüfen]. Technisch erforderliche Cookies werden auf Grundlage von Art. 6 Abs. 1 lit. f DSGVO und § 25 Abs. 2 TDDDG eingesetzt. Andere Cookies sowie sonstige Zugriffe auf Informationen auf Ihrem Endgerät werden nur mit Ihrer Einwilligung gesetzt (§ 25 Abs. 1 TDDDG i. V. m. Art. 6 Abs. 1 lit. a DSGVO) — diese Einwilligung können Sie jederzeit widerrufen.</p>

      <h2>5. Externe Partner und Affiliate-Links</h2>
      <p>Diese Website enthält Links zu externen Partnern — insbesondere zu einem Stromtarif-Vergleichsportal. Wenn Sie einen solchen Link nutzen, verlassen Sie unsere Website. Die Datenverarbeitung beim externen Partner unterliegt dessen eigener Datenschutz­erklärung. Wir haben darauf keinen Einfluss.</p>
      <p>Beim Anklicken eines Affiliate-Links kann eine Identifikations­nummer übermittelt werden, damit der Partner die Vermittlung uns zuordnen kann. Diese Information wird in der Regel über einen Cookie oder Parameter abgewickelt.</p>

      <h2>6. Kontaktaufnahme</h2>
      <p>Wenn Sie uns per E-Mail kontaktieren, werden Ihre Angaben zur Bearbeitung Ihrer Anfrage verarbeitet (Art. 6 Abs. 1 lit. b oder f DSGVO). Wir speichern diese Daten nur, solange dies für die Beantwortung Ihrer Anfrage erforderlich ist.</p>

      <h2>7. Ihre Rechte</h2>
      <p>Sie haben gegenüber dem Verantwortlichen folgende Rechte:</p>
      <ul>
        <li>Recht auf Auskunft (Art. 15 DSGVO)</li>
        <li>Recht auf Berichtigung (Art. 16 DSGVO)</li>
        <li>Recht auf Löschung (Art. 17 DSGVO)</li>
        <li>Recht auf Einschränkung der Verarbeitung (Art. 18 DSGVO)</li>
        <li>Recht auf Datenübertragbarkeit (Art. 20 DSGVO)</li>
        <li>Widerspruchsrecht (Art. 21 DSGVO)</li>
        <li>Recht auf Beschwerde bei einer Aufsichtsbehörde (Art. 77 DSGVO)</li>
      </ul>

      <h2>8. Datensicherheit</h2>
      <p>Wir setzen technische und organisatorische Maßnahmen ein, um Ihre Daten gegen Manipulation, Verlust und unberechtigten Zugriff zu schützen. Die Verbindung zu dieser Website ist per TLS verschlüsselt.</p>

      <h2>9. Änderungen dieser Datenschutz­erklärung</h2>
      <p>Wir behalten uns vor, diese Datenschutz­erklärung anzupassen, damit sie stets den aktuellen rechtlichen Anforderungen entspricht.</p>

    </div>
  </section>

</main>
{render_footer()}"""

    write_page("/datenschutz/", head + body)


# =============================================================================
# 12. AFFILIATE-HINWEIS
# =============================================================================
def build_affiliate_hinweis():
    breadcrumb_items = [("Start", "/"), ("Affiliate-Hinweis", "/affiliate-hinweis/")]
    breadcrumb_html, breadcrumb_jsonld = render_breadcrumb(breadcrumb_items)

    head = render_head(
        title="Affiliate-Hinweis — Transparenz bei strompreis-vergleich.de",
        description="Transparenz über Affiliate-Links, Provisionen und unsere Zusammenarbeit mit dem Vergleichspartner bei strompreis-vergleich.de.",
        path="/affiliate-hinweis/",
        extra_jsonld=[breadcrumb_jsonld],
    )

    body = f"""<body>
{render_header("/affiliate-hinweis/")}
<main id="main">

  <header class="article-header">
    <div class="container-narrow">
      {breadcrumb_html}
      <h1>Affiliate-Hinweis</h1>
      <p class="lead">Transparenz ist uns wichtig. Hier erklären wir, wie wir mit unserem Vergleichspartner zusammen­arbeiten — und was das für Sie als Nutzerin oder Nutzer bedeutet.</p>
    </div>
  </header>

  <section class="article-body">
    <div class="container-narrow">

      <div class="summary-box">
        <span class="summary-label">Kurz erklärt</span>
        <p>strompreis-vergleich.de verdient nichts am Stromverkauf. Wir verlinken auf einen externen Vergleichspartner. Wenn Sie über unsere Links dorthin gehen und einen Tarif abschließen, kann der Partner uns eine Provision zahlen. Für Sie entstehen dadurch keine zusätzlichen Kosten. Die Information, die wir hier bereitstellen, bleibt davon unberührt.</p>
      </div>

      <h2>1. Diese Website verkauft keinen Strom</h2>
      <p>strompreis-vergleich.de ist ein Ratgeber- und Informationsangebot. Wir sind kein Stromanbieter, kein Stromlieferant und kein Vergleichsportal mit eigenem Tarifrechner. Wir treten ausschließlich als Vermittler von Information auf.</p>

      <h2>2. Der eigentliche Vergleich findet beim Partner statt</h2>
      <p>Sobald es um konkrete Tarife mit aktuellen Preisen geht, verlinken wir auf einen externen Vergleichspartner. Dort geben Sie Ihre Postleitzahl und Ihren Jahresverbrauch ein und erhalten Angebote für Ihre Region. Den Vertragsabschluss schließen Sie nicht mit uns, sondern direkt mit dem ausgewählten Versorger über die Infrastruktur des Partners.</p>

      <h2>3. Wie die Provision funktioniert</h2>
      <p>Wenn Sie einen Link auf unserer Website nutzen, um zum Vergleichspartner zu gehen, und Sie dort einen Stromtarif abschließen, kann der Partner uns dafür eine Provision zahlen. Diese Provision ist eine Vergütung für die Vermittlung — sie wird vom Partner getragen, nicht von Ihnen.</p>
      <ul>
        <li>Für Sie entstehen <strong>keine zusätzlichen Kosten</strong>.</li>
        <li>Der von Ihnen gezahlte Strompreis ist <strong>derselbe, als wären Sie direkt zum Partner gegangen</strong>.</li>
        <li>Sie sind <strong>nicht verpflichtet</strong>, einen Link auf dieser Website zu nutzen.</li>
      </ul>

      <h2>4. Wie die Provision <em>nicht</em> funktioniert</h2>
      <p>Die Provision beeinflusst nicht die Ratgeberinhalte auf dieser Website. Wir empfehlen keine bestimmten Anbieter, weil sie höhere Provisionen zahlen — wir geben überhaupt keine Anbieter­empfehlungen aus, weil die passende Wahl von Ihrer Region, Ihrem Verbrauch und Ihren Präferenzen abhängt.</p>
      <p>Auch die Tarife, die der Partner anzeigt, werden nicht von uns sortiert oder gefiltert. Diese Aufgabe übernimmt der Partner mit seinen eigenen Kriterien.</p>

      <h2>5. Kennzeichnung von Affiliate-Links</h2>
      <p>Wir kennzeichnen Links zu unserem Vergleichspartner als Werbung / Partnerlink. Technisch werden diese Links zusätzlich mit den Attributen <code>rel="nofollow sponsored"</code> versehen, damit Suchmaschinen die Beziehung korrekt einordnen können.</p>

      <h2>6. Was wir Ihnen empfehlen</h2>
      <ul>
        <li>Prüfen Sie die <strong>Tarifdetails beim Partner</strong>, bevor Sie einen Vertrag abschließen — Arbeitspreis, Grundpreis, Bonus, Laufzeit, Preisgarantie, Kündigungsfrist.</li>
        <li>Lassen Sie sich <strong>nicht ausschließlich vom ersten Treffer leiten</strong> — Filter und Sortierung können die Reihenfolge beeinflussen.</li>
        <li>Lesen Sie unsere Ratgeber­seiten zum besseren Verständnis: <a href="/stromtarif-verstehen/">Stromtarif verstehen</a>, <a href="/stromtarif-vergleich/">Stromtarif vergleichen</a>.</li>
      </ul>

      <h2>7. Fragen zu Affiliate-Beziehungen</h2>
      <p>Wenn Sie Fragen zur Funktionsweise unserer Affiliate-Beziehungen haben, schreiben Sie uns: [E-Mail einfügen]</p>

      <div class="info-box warning">
        <h3>Hinweis</h3>
        <p style="margin-bottom:0">Dieser Text ist eine Vorabversion zur transparenten Erklärung unseres Geschäftsmodells. Er muss vor Veröffentlichung rechtlich geprüft und ggf. an die konkrete Partner­vereinbarung angepasst werden.</p>
      </div>

    </div>
  </section>

  {cta_box(
      "Sie kennen jetzt unser Modell",
      "Den Vergleich starten Sie direkt beim Partner — mit Ihrer Postleitzahl und Ihrem Jahresverbrauch.",
      "Zum Stromvergleich"
  )}

</main>
{render_footer()}"""

    write_page("/affiliate-hinweis/", head + body)


def build_redaktion():
    """Redaktions-Seite — ehrlich, ohne erfundene Personen.

    Verlinkt aus dem Article-JSON-LD (author.url). Beschreibt den
    Redaktionsprozess, die Quellenpolitik und wie Inhalte geprüft werden.
    """
    path = "/redaktion/"
    breadcrumb_items = [("Start", "/"), ("Redaktion", path)]
    breadcrumb_html, breadcrumb_jsonld = render_breadcrumb(breadcrumb_items)
    head = render_head(
        title="Redaktion und Redaktionsprozess — strompreis-vergleich.de",
        description="Wer hinter den Inhalten von strompreis-vergleich.de steht. Redaktionsprinzipien, Quellenpolitik und Aktualisierungsprozess transparent erklärt.",
        path=path,
        extra_jsonld=[breadcrumb_jsonld],
    )

    body = f"""<body>
{render_header(path)}
<main id="main">

  <section class="article-header">
    <div class="container-narrow">
      {breadcrumb_html}
      <span class="article-eyebrow">Redaktion</span>
      <h1>Wer hinter strompreis-vergleich.de steht</h1>
      <p class="lead">Wir sind kein Newsroom mit zehn Redakteur:innen — und tun auch nicht so. Diese Seite erklärt transparent, wer die Inhalte schreibt, wie wir Fakten prüfen und welchen Qualitätsanspruch wir an jeden Artikel haben.</p>
    </div>
  </section>

  <section class="article-body">
    <div class="container-narrow">

      <h2>Wer wir aktuell sind</h2>
      <p>Hinter strompreis-vergleich.de steht aktuell ein:e Betreiber:in, der/die das Portal als Marketing-Projekt aufgebaut hat. Wir arbeiten als Affiliate-Ratgeber: wir verkaufen keinen eigenen Strom, sondern erklären Tarife, Begriffe und Wechselprozesse — der eigentliche Tarifvergleich erfolgt bei unserem Partner CHECK24.</p>
      <p>Wir kommunizieren das bewusst offen. Wenn diese Seite einmal mehr Mitwirkende hat — etwa Fachautor:innen oder Reviewer:innen mit eigener Profilseite — werden wir sie hier mit Klarnamen, Rolle und Kontaktmöglichkeit aufführen. Solange das nicht der Fall ist, geben wir hier keine erfundenen Personen an.</p>

      {kurz_erklaert(
          "<p>Unsere Inhalte werden von einer Person erstellt und sorgfältig recherchiert. "
          "Wir prüfen Fakten gegen primäre Quellen (Bundesnetzagentur, Verbraucherzentrale, "
          "Gesetze im Internet) und kennzeichnen alle Affiliate-Beziehungen transparent. "
          "Auf Fake-Bewertungen, erfundene Anbieter-Rankings oder garantierte Ersparnisse "
          "verzichten wir grundsätzlich.</p>"
      )}

      <h2>Unsere Redaktionsprinzipien</h2>
      <ul>
        <li><strong>Faktenbasis vor Marketing</strong> — wir schreiben über Stromtarife so, wie wir es einem Familienmitglied erklären würden. Keine Werbe-Floskeln, keine Panikmache.</li>
        <li><strong>Keine erfundenen Daten</strong> — keine Fake-Preise, keine ausgedachten Anbieter-Rankings, keine fingierten Erfahrungsberichte, keine Pseudo-Siegel.</li>
        <li><strong>Quellen statt Meinungen</strong> — bei sachlichen Aussagen (Fristen, Gesetze, Mechanismen) verweisen wir auf Primärquellen: Bundesnetzagentur, Verbraucherzentrale, Umweltbundesamt, Gesetze im Internet.</li>
        <li><strong>Transparenz zum Geschäftsmodell</strong> — wir kennzeichnen Affiliate-Beziehungen offen und sagen direkt, dass wir Provisionen erhalten können, wenn Sie über unseren Link bei CHECK24 wechseln.</li>
        <li><strong>Keine Rechtsberatung</strong> — bei komplexen rechtlichen Fragen verweisen wir auf Verbraucherzentralen oder Fachanwält:innen.</li>
      </ul>

      <h2>Wie ein Artikel entsteht</h2>
      <ol class="checklist">
        <li><strong>Recherche</strong> — Quellen sichten, Fakten gegen mindestens zwei unabhängige Belege prüfen.</li>
        <li><strong>Entwurf</strong> — Artikel wird in einer einfachen, klaren Sprache verfasst. Keine Phrasendrescherei.</li>
        <li><strong>Review</strong> — Faktencheck, Affiliate-Transparenz, Quellenliste. Bei rechtlich heiklen Themen externer Fach-Check.</li>
        <li><strong>Veröffentlichung</strong> — erst nach bestandener Review, mit sichtbarem Datum „Zuletzt aktualisiert".</li>
        <li><strong>Aktualisierung</strong> — bei Änderungen am Strommarkt (Gesetze, Umlagen, Tarif­strukturen) prüfen wir bestehende Artikel und passen sie an.</li>
      </ol>

      <h2>Unsere bevorzugten Quellen</h2>
      <p>Wenn wir auf externe Informationen verweisen, bevorzugen wir folgende Anlaufstellen:</p>
      <ul>
        <li><a href="https://www.bundesnetzagentur.de/" target="_blank" rel="noopener nofollow">Bundesnetzagentur</a> — Aufsichts­behörde für den Energiemarkt</li>
        <li><a href="https://www.verbraucherzentrale.de/" target="_blank" rel="noopener nofollow">Verbraucherzentrale</a> — Verbraucherorganisation der Länder</li>
        <li><a href="https://www.umweltbundesamt.de/" target="_blank" rel="noopener nofollow">Umweltbundesamt</a> — bei Ökostrom- und Energie­themen</li>
        <li><a href="https://www.gesetze-im-internet.de/" target="_blank" rel="noopener nofollow">Gesetze im Internet</a> — offizielle Gesetzes­texte</li>
        <li><a href="https://www.finanztip.de/" target="_blank" rel="noopener nofollow">Finanztip</a> — gemeinnütziges Verbraucherportal</li>
      </ul>

      <h2>Was wir nicht tun</h2>
      <ul>
        <li>Wir veröffentlichen keine erfundenen Erfahrungs­berichte oder Testimonials.</li>
        <li>Wir geben keine konkreten Tarif­empfehlungen — der tatsächliche Vergleich erfolgt bei CHECK24.</li>
        <li>Wir versprechen keine garantierten Ersparnisse — wie viel Sie sparen können, hängt von Ihrem Tarif, Verbrauch und Wohnort ab.</li>
        <li>Wir nutzen keine generative KI für unkontrollierte Massen­produktion. Drafts können KI-gestützt entstehen, gehen aber niemals ohne menschliche Prüfung online.</li>
      </ul>

      <h2>Feedback und Korrekturen</h2>
      <p>Wenn Sie einen Fehler entdecken, eine Frage zu einem Artikel haben oder eine sachliche Korrektur einreichen möchten, schreiben Sie uns: <strong>[E-Mail-Adresse einfügen]</strong>. Wir prüfen jeden Hinweis und korrigieren transparent, wenn wir etwas falsch dargestellt haben.</p>

      <div class="info-box">
        <h3>Hinweis</h3>
        <p style="margin-bottom:0">Diese Seite ist bewusst ehrlich gehalten. Sobald reale Mitwirkende mit eigener Profilseite hinzukommen, werden sie hier mit Klarnamen, Rolle und Kontaktmöglichkeit ergänzt. Bis dahin verzichten wir auf Schein-Autor:innen.</p>
      </div>

    </div>
  </section>

  {final_cta(
      title="Direkt zum Tarifvergleich",
      text="Wenn Sie wissen wollen, wie Ihr aktueller Tarif im Vergleich zum Markt steht, prüfen Sie das bei unserem Partner CHECK24 — mit Postleitzahl und Jahresverbrauch.",
      button="Tarife bei CHECK24 prüfen"
  )}

</main>
{render_footer()}"""

    write_page(path, head + body)


if __name__ == "__main__":
    build_ueber()
    build_impressum()
    build_datenschutz()
    build_affiliate_hinweis()
    build_redaktion()
