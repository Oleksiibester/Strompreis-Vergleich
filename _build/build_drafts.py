"""Blog-Drafts gemäß SEO-Strategie.

Diese 6 Artikel sind als Entwürfe markiert (draft=True):
- noindex,nofollow im <head>
- sichtbarer Warn-Banner oben auf der Seite
- werden NICHT in der sitemap.xml gelistet
- werden NICHT im Blog-Index-Grid aufgelistet
- bekommen KEIN Article-JSON-LD (würde fälschlich Veröffentlichung suggerieren)

Workflow:
  1. KI generiert Draft.
  2. Mensch prüft anhand /scripts/content-review-checklist.md.
  3. Wenn freigegeben: draft=True → draft=False, neu builden, Sitemap aktualisieren.
  4. Vercel deployt automatisch.
"""
import sys
sys.path.insert(0, '/home/claude/stromanbietervergleich/_build')
from build_blog import render_blog_post, _inline_cta, TODAY


# 1. Grundversorgung oder Sondervertrag?
def draft_grundversorgung_oder_sondervertrag():
    body = f"""<h2>Was ist Grundversorgung beim Strom?</h2>
<p>Die <strong>Grundversorgung</strong> ist der gesetzlich geregelte Standard­tarif des örtlichen Grundversorgers. Sie greift automatisch, wenn Sie an einer Adresse Strom verbrauchen, ohne einen aktiven Vertrag mit einem alternativen Anbieter zu haben — zum Beispiel nach einem Umzug oder wenn Ihr bisheriger Versorger seinen Vertrag mit Ihnen beendet hat.</p>
<p>Wer Grundversorger ist, hängt von Ihrer Postleitzahl ab. Es ist immer das lokale Energieunternehmen, das in Ihrem Netzgebiet die meisten Haushalte beliefert. Die Grundversorgung ist gesetzlich verpflichtend — der Versorger darf Sie nicht ablehnen.</p>

<h2>Was ist ein Sondervertrag?</h2>
<p>Ein <strong>Sondervertrag</strong> ist jeder andere Stromtarif, den Sie aktiv aus dem freien Markt wählen — egal ob beim örtlichen Grundversorger oder bei einem überregionalen Anbieter. Sondervertrag heißt nicht „besonders teuer“ oder „besonders günstig“ — es ist einfach die juristische Bezeichnung für alle Verträge außerhalb der Grundversorgung.</p>

<h2>Die wichtigsten Unterschiede</h2>
<ul>
  <li><strong>Preis</strong>: Grundversorgung ist meist teurer als alternative Sondertarife. Die Preise im Grundversorgungstarif werden vom Versorger festgelegt, müssen aber öffentlich gemacht werden.</li>
  <li><strong>Kündigungsfrist</strong>: Grundversorgung lässt sich mit nur <strong>2 Wochen Frist</strong> jederzeit zum Monatsende kündigen. Sonderverträge haben oft Mindestlaufzeiten von 12 oder 24 Monaten.</li>
  <li><strong>Preisgarantien</strong>: In der Grundversorgung gibt es keine Preisgarantie — Erhöhungen sind jederzeit mit Ankündigung möglich. In Sonderverträgen können Preisgarantien fest vereinbart werden.</li>
  <li><strong>Boni und Aktionen</strong>: Nur in Sonderverträgen. Die Grundversorgung kennt keine Neukundenboni.</li>
  <li><strong>Wechselrisiko</strong>: In der Grundversorgung ist man immer abgesichert. In einem Sondervertrag kann der Anbieter im seltenen Fall insolvent werden — dann übernimmt automatisch wieder der Grundversorger.</li>
</ul>

{_inline_cta("Aus der Grundversorgung wechseln?",
             "Wenn Sie aktuell in der Grundversorgung sind, prüfen Sie bei unserem Partner CHECK24, welche alternativen Tarife für Ihre Postleitzahl verfügbar wären.",
             "Tarife bei CHECK24 prüfen")}

<h2>Wann ist welcher Vertrag sinnvoll?</h2>
<p><strong>Grundversorgung sinnvoll bei:</strong></p>
<ul>
  <li>kurzem Aufenthalt an einer Adresse (z. B. Übergangswohnung)</li>
  <li>Unsicherheit über die nächsten Monate</li>
  <li>Wunsch nach maximaler Flexibilität (2 Wochen Kündigungsfrist)</li>
</ul>
<p><strong>Sondervertrag sinnvoll bei:</strong></p>
<ul>
  <li>festem Wohnsitz mit längerer Bleibe</li>
  <li>Wunsch nach niedrigerem Preis</li>
  <li>Wunsch nach Preisgarantie oder Ökostrom-Tarif</li>
</ul>

<h2>Vorsicht bei Ersatzversorgung</h2>
<p>Es gibt noch einen dritten Begriff, der oft verwechselt wird: die <strong>Ersatzversorgung</strong>. Sie greift, wenn Ihr bisheriger Anbieter plötzlich ausfällt — zum Beispiel durch Insolvenz. Der Grundversorger beliefert Sie dann ersatzweise für maximal drei Monate, oft zu deutlich höheren Tarifen als die reguläre Grundversorgung. In dieser Zeit sollten Sie aktiv einen neuen Sondervertrag abschließen, um nicht in den teureren Ersatztarif zu rutschen.</p>
"""

    faq_pairs = [
        ("Bin ich automatisch in der Grundversorgung?",
         "<p>Ja, wenn Sie keinen aktiven Vertrag mit einem anderen Anbieter haben. Das passiert oft nach einem Umzug oder wenn ein vorheriger Vertrag gekündigt wurde, ohne dass ein Folgevertrag abgeschlossen wurde.</p>"),
        ("Welche Kündigungsfrist hat die Grundversorgung?",
         "<p>2 Wochen zum Monatsende. Das ist deutlich kürzer als bei den meisten Sonderverträgen.</p>"),
        ("Ist Grundversorgung sicherer?",
         "<p>Sicherheit der Stromversorgung ist in Deutschland in beiden Vertragsarten gleich — Stromausfälle haben nichts mit dem Tarif zu tun. Was sich unterscheidet, ist nur die Preisgestaltung und die Vertragsflexibilität.</p>"),
        ("Wo finde ich die Preise meiner Grundversorgung?",
         "<p>Jeder Grundversorger muss seine Preise öffentlich auf der eigenen Website veröffentlichen. Suchen Sie nach Ihrem örtlichen Versorger + „Grundversorgung Tarife“.</p>"),
    ]

    related = [
        ("/grundversorgung-wechseln/", "Grundversorgung wechseln", "Pillar-Seite zum Wechselprozess aus der Grundversorgung."),
        ("/stromtarif-vergleich/", "Stromtarife vergleichen", "Worauf Sie beim Vergleich von Sonderverträgen achten sollten."),
        ("/blog/stromanbieter-wechseln-nach-umzug/", "Wechseln nach Umzug", "Häufiger Anlass für Grundversorgungs-Eintritt."),
    ]

    render_blog_post(
        slug="grundversorgung-oder-sondervertrag-strom",
        category_label="Anbieterwechsel",
        h1="Grundversorgung oder Sondervertrag beim Strom?",
        seo_title="Grundversorgung vs. Sondervertrag Strom — der Unterschied",
        description="Die wichtigsten Unterschiede zwischen Grundversorgung und Sondervertrag beim Strom: Preise, Kündigungsfristen, Flexibilität und Wechsel-Anlass.",
        lead="Grundversorgung und Sondervertrag werden oft verwechselt. Beide haben spezifische Vor- und Nachteile — wir zeigen, welche Vertragsart wann passt.",
        summary_html="<p>Die Grundversorgung ist der gesetzliche Standardtarif des örtlichen Versorgers — meist teurer, dafür flexibel mit 2 Wochen Kündigungsfrist. Sonderverträge sind alle anderen Tarife, oft günstiger, aber mit längerer Bindung. Wer länger an einer Adresse wohnt, fährt mit einem Sondervertrag meist günstiger.</p>",
        body_html=body,
        faq_pairs=faq_pairs,
        related=related,
        draft=True,
    )


# 2. Kündigungsfrist Stromvertrag
def draft_kuendigungsfrist():
    body = f"""<h2>Kündigungsfristen je nach Vertragsart</h2>
<p>Wie schnell Sie einen Stromvertrag kündigen können, hängt vor allem von der <strong>Vertragsart</strong> ab. Die wichtigsten drei Konstellationen:</p>
<ul>
  <li><strong>Grundversorgung:</strong> 2 Wochen Kündigungsfrist zum Monatsende, jederzeit möglich.</li>
  <li><strong>Sondervertrag in der Erstlaufzeit:</strong> meist 12 bis 24 Monate Mindestlaufzeit. Reguläre Kündigung ist erst zum Ende der Mindestlaufzeit möglich.</li>
  <li><strong>Sondervertrag nach Mindestlaufzeit:</strong> bei automatischer Verlängerung gilt meist eine Frist von 1 Monat zum Vertragsende.</li>
</ul>
<p>Die genauen Fristen stehen immer in Ihrem individuellen Vertrag — am sichersten in der Auftragsbestätigung oder im PDF des Tarifdatenblatts.</p>

<h2>Sonderkündigungsrechte: Was sie bedeuten</h2>
<p>Unabhängig von der regulären Kündigungsfrist gibt es <strong>Sonderkündigungsrechte</strong>, die in bestimmten Situationen greifen:</p>
<ul>
  <li><strong>Preiserhöhung:</strong> Wenn Ihr Anbieter den Preis erhöht, dürfen Sie innerhalb von ca. 2 Wochen ab Mitteilung sonderkündigen — auch in einer noch laufenden Mindestlaufzeit. Achten Sie auf die genaue Frist im Mitteilungsschreiben.</li>
  <li><strong>Umzug:</strong> Wenn Ihr Anbieter Sie am neuen Wohnort nicht beliefern kann oder will, greift ein Sonderkündigungsrecht. Mitteilung an den Anbieter mit neuer Adresse und Einzugsdatum.</li>
  <li><strong>Vertragsänderungen zu Ihren Lasten:</strong> Bei wesentlichen Änderungen der Tarif­bedingungen greift ebenfalls oft ein Sonderkündigungsrecht.</li>
</ul>
<p>Details und Vorlagen finden Sie bei der <a href="https://www.verbraucherzentrale.de/" target="_blank" rel="noopener nofollow">Verbraucherzentrale</a>.</p>

{_inline_cta("Tarif wechseln?",
             "Wenn die Kündigungsfrist ansteht, prüfen Sie rechtzeitig alternative Tarife bei CHECK24 — so vermeiden Sie automatische Verlängerung zu schlechteren Konditionen.",
             "Tarife jetzt vergleichen")}

<h2>Was tun, wenn die Kündigung übersehen wurde?</h2>
<p>Wenn Sie die Kündigungsfrist verpasst haben und der Vertrag sich automatisch verlängert hat, gilt die neue Mindestlaufzeit. Aber: bei einer nachfolgenden Preiserhöhung greift wieder das Sonderkündigungsrecht. Auch ein Umzug kann eine kostenfreie Vertragsbeendigung ermöglichen.</p>
<p><strong>Tipp:</strong> Tragen Sie sich die Kündigungsfrist direkt nach Vertragsabschluss als Kalendererinnerung ein — etwa 2 Monate vor Ablauf. So bleibt genug Zeit für einen Vergleich.</p>

<h2>Welche Form muss die Kündigung haben?</h2>
<p>Seit 2022 gilt der <strong>Kündigungsbutton</strong>: Anbieter, die online Verträge abschließen lassen, müssen auf ihrer Website eine einfache Kündigungsmöglichkeit ohne Login bereitstellen. Zusätzlich ist die Kündigung per E-Mail oder Briefpost weiterhin möglich.</p>
<p>Bestätigen Sie sich die Kündigung schriftlich. Anbieter sind verpflichtet, den Eingang und das Vertragsende per Mail oder Brief zu bestätigen.</p>
"""

    faq_pairs = [
        ("Welche Kündigungsfrist hat ein normaler Stromvertrag?",
         "<p>Bei Sonderverträgen meist 1 Monat zum Ende der Mindestlaufzeit oder der Verlängerungsperiode. Bei Grundversorgung 2 Wochen zum Monatsende.</p>"),
        ("Wie kündige ich richtig?",
         "<p>Schriftlich (Brief, E-Mail) oder über den Kündigungsbutton auf der Anbieter-Website. Wichtig: Bestätigung per Mail oder Schreiben anfordern.</p>"),
        ("Was tun bei Preiserhöhung?",
         "<p>Sie haben in der Regel ein Sonderkündigungsrecht von etwa 2 Wochen ab Mitteilung. Achten Sie auf die im Schreiben genannte Frist.</p>"),
        ("Kann der neue Anbieter die Kündigung übernehmen?",
         "<p>Bei einem Wechsel über ein Vergleichsportal oder direkt beim neuen Anbieter wird die Kündigung des Altanbieters meist mit beauftragt. Bei Sonderkündigung (z. B. Preiserhöhung) sollten Sie aber selbst kündigen, um die Frist zuverlässig einzuhalten.</p>"),
    ]

    related = [
        ("/stromanbieter-wechseln/", "Stromanbieter wechseln", "Hauptseite zum Wechselprozess."),
        ("/blog/strompreiserhoehung-was-tun/", "Preiserhöhung — was tun?", "Sonderkündigungsrecht und Fristen."),
        ("/grundversorgung-wechseln/", "Grundversorgung wechseln", "Frist 2 Wochen in der Grundversorgung."),
    ]

    render_blog_post(
        slug="kuendigungsfrist-stromvertrag",
        category_label="Anbieterwechsel",
        h1="Kündigungsfrist beim Stromvertrag erklärt",
        seo_title="Kündigungsfrist Stromvertrag: Fristen und Sonderkündigung",
        description="Welche Kündigungsfristen bei Strom-Sonderverträgen und Grundversorgung gelten — plus Sonderkündigungsrechte bei Preiserhöhung und Umzug.",
        lead="Wie schnell Sie aus Ihrem Stromvertrag herauskommen, hängt von Vertragsart und Anlass ab. Wir zeigen die wichtigsten Fristen und Sonderkündigungsrechte.",
        summary_html="<p>Sonderverträge haben meist 12 bis 24 Monate Mindestlaufzeit mit 1 Monat Kündigungsfrist. Grundversorgung lässt sich mit 2 Wochen Frist kündigen. Sonderkündigungsrechte greifen bei Preiserhöhung (ca. 2 Wochen) und beim Umzug, wenn der Anbieter Sie nicht weiterbeliefern kann.</p>",
        body_html=body,
        faq_pairs=faq_pairs,
        related=related,
        draft=True,
    )


# 3. MaLo-ID Strom
def draft_malo_id():
    body = f"""<h2>Was ist die MaLo-ID?</h2>
<p>Die <strong>MaLo-ID</strong> (Marktlokations-Identifikationsnummer) ist eine 11-stellige Zahl, die seit 2018 eine eindeutige Identifizierung Ihrer Stromabnahmestelle im deutschen Energiemarkt ermöglicht. Sie wurde eingeführt, um den Datenaustausch zwischen Netzbetreibern, Stromlieferanten und Messstellenbetreibern zu vereinheitlichen.</p>
<p>Vorher wurde dieselbe Funktion über die Kombination aus Zählernummer und Zählpunktbezeichnung erledigt. Die MaLo-ID ist mittlerweile der bevorzugte Identifikator beim Anbieterwechsel und bei der Abrechnung.</p>

<h2>Wo finde ich die MaLo-ID?</h2>
<p>Die MaLo-ID steht typischerweise an folgenden Stellen:</p>
<ul>
  <li><strong>Stromrechnung</strong> — meist auf der ersten oder zweiten Seite im Kopfbereich oder unter „Vertragsdaten“</li>
  <li><strong>Vertragsbestätigung</strong> Ihres aktuellen Anbieters</li>
  <li><strong>Online-Kundenbereich</strong> bei den meisten Anbietern</li>
  <li>Bei einigen Anbietern auch im <strong>Energie­liefervertrag</strong> als PDF</li>
</ul>
<p>Sie steht <strong>nicht auf dem Stromzähler selbst</strong> — am Zähler finden Sie nur die Zählernummer.</p>

<h2>Wann brauche ich die MaLo-ID?</h2>
<p>Bei einem <strong>Anbieterwechsel</strong> kann der neue Anbieter die MaLo-ID statt der Zählernummer abfragen. Beides ist gleichwertig — wenn Sie die MaLo-ID nicht direkt finden, reicht meist die Zählernummer plus Adresse aus.</p>

{_inline_cta("Anbieterwechsel ohne Stress",
             "Bei CHECK24 können Sie den Wechsel direkt anstoßen. Die MaLo-ID ist nicht zwingend nötig — Zählernummer und Adresse reichen meist.",
             "Tarife jetzt vergleichen")}

<h2>MaLo-ID vs. Zählernummer vs. Zählpunkt</h2>
<p>Drei Begriffe, die oft verwechselt werden:</p>
<ul>
  <li><strong>Zählernummer</strong> — die individuelle Nummer Ihres Stromzählers, steht am Gerät. Wenn der Zähler ausgetauscht wird, ändert sich die Nummer.</li>
  <li><strong>Zählpunktbezeichnung</strong> — eine 33-stellige Kennung, die den Anschlusspunkt im Netz beschreibt. Sie bleibt gleich, auch wenn der Zähler getauscht wird. Wird seltener verwendet.</li>
  <li><strong>MaLo-ID</strong> — die 11-stellige Marktlokations-ID, die das Liefersystem (also „diese Wohnung wird mit Strom beliefert“) eindeutig macht. Bleibt auch bei Zählertausch konstant.</li>
</ul>

<h2>Was tun, wenn ich die MaLo-ID nicht finde?</h2>
<ol>
  <li>Schauen Sie zuerst auf die letzte Stromrechnung — meist steht sie dort.</li>
  <li>Loggen Sie sich in den Online-Bereich Ihres Anbieters ein.</li>
  <li>Fragen Sie beim Anbieter direkt nach.</li>
  <li>Beim Wechsel reicht meist Zählernummer + Adresse — der neue Anbieter findet die MaLo-ID dann selbst über den Datenaustausch.</li>
</ol>
"""

    faq_pairs = [
        ("Was ist die MaLo-ID beim Strom?",
         "<p>Eine 11-stellige Identifikationsnummer der Marktlokation, die seit 2018 für den Datenaustausch zwischen Energiemarkt-Akteuren verwendet wird.</p>"),
        ("Wo finde ich meine MaLo-ID?",
         "<p>Auf Ihrer aktuellen Stromrechnung, in der Vertragsbestätigung oder im Online-Kundenbereich des Anbieters. Nicht am Stromzähler selbst.</p>"),
        ("Brauche ich die MaLo-ID für einen Anbieterwechsel?",
         "<p>Nicht zwingend. Zählernummer und Adresse reichen meist. Der neue Anbieter ermittelt die MaLo-ID selbst über den standardisierten Datenaustausch.</p>"),
        ("Ändert sich die MaLo-ID bei Zählertausch?",
         "<p>Nein. Die MaLo-ID identifiziert die Lieferadresse, nicht das Gerät. Sie bleibt auch bei einem Zählertausch gleich.</p>"),
    ]

    related = [
        ("/stromanbieter-wechseln/", "Stromanbieter wechseln", "Welche Daten Sie für den Wechsel brauchen."),
        ("/blog/stromanbieter-wechseln-nach-umzug/", "Wechseln nach Umzug", "Hier ist die MaLo-ID besonders relevant."),
        ("/stromtarif-verstehen/", "Stromtarif verstehen", "Glossar aller Fachbegriffe."),
    ]

    render_blog_post(
        slug="malo-id-strom",
        category_label="Anbieterwechsel",
        h1="MaLo-ID beim Strom: einfach erklärt",
        seo_title="MaLo-ID Strom: Was ist das und wo finde ich sie?",
        description="Die MaLo-ID ist eine 11-stellige Marktlokations-ID, die beim Anbieterwechsel und in der Abrechnung verwendet wird. Wir erklären, wo Sie sie finden.",
        lead="Beim Stromanbieter-Wechsel taucht oft die MaLo-ID auf — viele wissen nicht, was das ist. Wir erklären den Begriff und zeigen, wo Sie die Nummer finden.",
        summary_html="<p>Die MaLo-ID ist eine 11-stellige Identifikationsnummer Ihrer Stromabnahme-Adresse. Sie steht auf der Stromrechnung oder im Online-Kundenbereich. Für den Anbieterwechsel ist sie hilfreich, aber nicht zwingend nötig — Zählernummer plus Adresse reichen meistens.</p>",
        body_html=body,
        faq_pairs=faq_pairs,
        related=related,
        draft=True,
    )


# 4. Strompreiserhöhung — was tun?
def draft_strompreiserhoehung():
    body = f"""<h2>Erste Schritte nach dem Erhöhungsschreiben</h2>
<p>Wenn Ihr Stromanbieter eine <strong>Preiserhöhung</strong> ankündigt, müssen Sie nicht in Panik geraten — aber Sie sollten auch nicht einfach ignorieren. So gehen Sie ruhig vor:</p>
<ol>
  <li><strong>Schreiben aufmerksam lesen</strong>: Wann tritt die Erhöhung in Kraft? Um wie viel steigt der Arbeitspreis, wie hoch wird der Grundpreis? Welche Frist gilt für das Sonderkündigungsrecht?</li>
  <li><strong>Frist notieren</strong>: Üblich sind 2 Wochen ab Mitteilung. Innerhalb dieser Zeit können Sie sonderkündigen.</li>
  <li><strong>Vergleichen</strong>: Prüfen Sie, ob alternative Tarife in Ihrer Region günstiger sind. Wenn nicht, bleibt der erhöhte Tarif eventuell trotzdem attraktiv.</li>
  <li><strong>Entscheiden</strong>: Wechseln oder bleiben.</li>
</ol>

<h2>Sonderkündigungsrecht: So funktioniert es</h2>
<p>Bei einer Preiserhöhung haben Sie ein gesetzliches <strong>Sonderkündigungsrecht</strong>. Das gilt auch dann, wenn Ihr Vertrag eigentlich noch in der Mindestlaufzeit ist. Die Bedingungen:</p>
<ul>
  <li><strong>Frist:</strong> meist 2 Wochen ab Zugang der Mitteilung — die genaue Frist steht im Schreiben.</li>
  <li><strong>Form:</strong> schriftlich (Brief oder E-Mail).</li>
  <li><strong>Zeitpunkt der Wirksamkeit:</strong> die Kündigung wird zum Datum der Preiserhöhung wirksam — Sie zahlen also nicht mehr den neuen, höheren Preis.</li>
</ul>
<p>Eine Vorlage und detaillierte Hinweise finden Sie bei der <a href="https://www.verbraucherzentrale.de/" target="_blank" rel="noopener nofollow">Verbraucherzentrale</a>.</p>

{_inline_cta("Alternative Tarife prüfen?",
             "Wenn Sie aufgrund der Preiserhöhung wechseln möchten, prüfen Sie bei CHECK24, welche Tarife in Ihrer Region verfügbar sind.",
             "Tarife jetzt prüfen")}

<h2>Was, wenn ich die Frist verpasse?</h2>
<p>Nach Ablauf der Frist gilt der erhöhte Tarif als akzeptiert. Sie können dann nur noch zum regulären Kündigungstermin kündigen — also zum Ende der Mindestlaufzeit oder der Verlängerungsperiode.</p>
<p>Trotzdem: Sie sind nicht für immer gebunden. Spätestens zur nächsten Vertragsverlängerung haben Sie wieder die Möglichkeit zu wechseln.</p>

<h2>Wann ist eine Preiserhöhung trotzdem akzeptabel?</h2>
<p>Nicht jede Erhöhung ist ein Grund zu wechseln. Prüfen Sie:</p>
<ul>
  <li><strong>Was steigt konkret?</strong> Bei einer reinen Anpassung wegen erhöhter Steuern oder Netzentgelte erhöhen oft auch andere Anbieter — der relative Vorteil bleibt eventuell.</li>
  <li><strong>Aktueller Marktpreis</strong>: Vergleichen Sie den neuen Preis mit alternativen Tarifen. Wenn Ihr Tarif trotz Erhöhung noch wettbewerbsfähig ist, lohnt sich Wechsel nicht zwingend.</li>
  <li><strong>Verbleibende Laufzeit</strong>: Wenn Ihre Mindestlaufzeit ohnehin bald endet, können Sie auch ohne Sonderkündigung zum regulären Termin wechseln.</li>
</ul>

<h2>Was Sie bei der Sonderkündigung beachten sollten</h2>
<ul>
  <li>Kündigung <strong>vor Ablauf der Frist</strong> abschicken — beweisbar (Einschreiben mit Rückschein oder per E-Mail mit Lesebestätigung).</li>
  <li>Kündigungsbestätigung anfordern und aufheben.</li>
  <li>Direkt einen neuen Vertrag abschließen — sonst landen Sie in der teureren Ersatzversorgung.</li>
</ul>
"""

    faq_pairs = [
        ("Wie lange ist die Frist beim Sonderkündigungsrecht?",
         "<p>In der Regel 2 Wochen ab Zugang der Preiserhöhungs-Mitteilung. Die genaue Frist steht im Schreiben des Anbieters.</p>"),
        ("Muss ich der Erhöhung widersprechen?",
         "<p>Nein. Sie können die Erhöhung schweigend hinnehmen oder sonderkündigen. Eine ausdrückliche Zustimmung ist nicht nötig.</p>"),
        ("Ist die Erhöhung rechtmäßig?",
         "<p>Anbieter dürfen Preise erhöhen, wenn der Vertrag das vorsieht (üblicherweise ja). Eine umfassende Preisgarantie schützt davor — aber nur, wenn vereinbart.</p>"),
        ("Was passiert nach der Kündigung?",
         "<p>Wenn Sie keinen neuen Vertrag abschließen, beliefert Sie der örtliche Grundversorger oder es greift die Ersatzversorgung — meist zu höheren Tarifen. Schließen Sie deshalb zeitnah einen neuen Sondervertrag ab.</p>"),
    ]

    related = [
        ("/blog/kuendigungsfrist-stromvertrag/", "Kündigungsfrist Stromvertrag", "Alle Fristen im Überblick."),
        ("/stromanbieter-wechseln/", "Stromanbieter wechseln", "Wechselablauf praktisch erklärt."),
        ("/grundversorgung-wechseln/", "Grundversorgung wechseln", "Falls Sie nach der Kündigung in der Grundversorgung landen."),
    ]

    render_blog_post(
        slug="strompreiserhoehung-was-tun",
        category_label="Markt & Verbraucherhinweise",
        h1="Strompreiserhöhung: Was tun?",
        seo_title="Strompreiserhöhung: Sonderkündigungsrecht und Wechsel",
        description="Bei Strompreiserhöhung haben Sie meist 2 Wochen Sonderkündigungsrecht. So gehen Sie strukturiert vor — Frist, Form und nächste Schritte.",
        lead="Ein Erhöhungsschreiben ist ärgerlich, aber kein Grund zur Panik. Wir zeigen, wie Sie strukturiert vorgehen und das Sonderkündigungsrecht nutzen.",
        summary_html="<p>Bei einer Strompreiserhöhung haben Sie ein Sonderkündigungsrecht — meist 2 Wochen ab Mitteilung. Erst Schreiben prüfen, Frist notieren, alternative Tarife vergleichen. Wenn der neue Preis nicht wettbewerbsfähig ist: sonderkündigen und gleich einen neuen Vertrag abschließen, um nicht in die teurere Ersatzversorgung zu rutschen.</p>",
        body_html=body,
        faq_pairs=faq_pairs,
        related=related,
        draft=True,
    )


# 5. Ökostrom-Label erklärt
def draft_oekostrom_label():
    body = f"""<h2>Warum Ökostrom-Label überhaupt nötig sind</h2>
<p>Jeder Stromanbieter darf seinen Tarif als „Ökostrom“ bezeichnen, wenn er <strong>Herkunftsnachweise</strong> für erneuerbare Energien vorlegen kann. Diese Nachweise können aus dem In- oder Ausland stammen und kommen oft aus bestehenden Wasserkraftwerken, die ohnehin produziert hätten. Das ist rechtlich Ökostrom — bringt der Energiewende aber wenig zusätzlichen Nutzen.</p>
<p><strong>Unabhängige Ökostrom-Label</strong> haben deshalb strengere Anforderungen. Sie verlangen typischerweise, dass ein Teil des Erlöses in den Ausbau neuer Anlagen fließt — das nennt man <strong>Zusätzlichkeit</strong>. So entstehen tatsächlich neue Wind- oder Solar-Kapazitäten.</p>

<h2>Die zwei wichtigsten Label in Deutschland</h2>

<h3>ok-power</h3>
<p>Das ok-power-Label wird vom <strong>EnergieVision e. V.</strong> vergeben. Anforderungen:</p>
<ul>
  <li>100 % Strom aus erneuerbaren Energien</li>
  <li>strenge Anforderungen an Zusätzlichkeit — der Anbieter muss in den Ausbau neuer Anlagen investieren</li>
  <li>Ausschluss bestimmter Strommarkt-Praktiken (z. B. Beteiligung an Atom- oder Kohlekraftwerken)</li>
  <li>jährliche unabhängige Prüfung</li>
</ul>
<p>Mehr Informationen direkt bei <a href="https://www.ok-power.de/" target="_blank" rel="noopener nofollow">ok-power.de</a>.</p>

<h3>Grüner Strom Label</h3>
<p>Das Grüner Strom Label wird vom <strong>Grüner Strom Label e. V.</strong> vergeben — gegründet von Umwelt- und Verbraucherorganisationen. Anforderungen:</p>
<ul>
  <li>100 % Strom aus erneuerbaren Energien</li>
  <li>Förderung neuer Erzeugungsanlagen — mindestens 1 Cent pro kWh fließt in den Ausbau</li>
  <li>Trennung von Atom- und Kohlestrom-Handel</li>
  <li>jährliche unabhängige Zertifizierung</li>
</ul>
<p>Mehr Informationen direkt bei <a href="https://www.gruenerstromlabel.de/" target="_blank" rel="noopener nofollow">gruenerstromlabel.de</a>.</p>

{_inline_cta("Ökostromtarife filtern?",
             "Bei CHECK24 können Sie nach zertifiziertem Ökostrom filtern — auch nach Label.",
             "Ökostromtarife prüfen")}

<h2>TÜV-Zertifikate: Was leisten sie?</h2>
<p>TÜV-Zertifikate (TÜV Süd, TÜV Nord, TÜV Rheinland) prüfen oft <strong>nur den Herkunftsnachweis</strong> — also dass der Strom aus erneuerbaren Quellen stammt. Sie verlangen aber nicht zwingend Zusätzlichkeit. Ein TÜV-Zertifikat allein sagt deshalb nichts darüber aus, ob der Tarif aktiv die Energiewende fördert.</p>

<h2>Was Herkunftsnachweise NICHT leisten</h2>
<p>Der Strom in deutschen Steckdosen ist ein Mix aus allen Quellen — physikalisch kommt bei Ihnen also nicht „grüner“ Strom an, nur weil Sie einen Ökostromtarif gebucht haben. Der Unterschied liegt in der <strong>Bilanzierung</strong>: Ihr Anbieter kauft eine Menge zertifizierten Ökostrom ein, die Ihrem Verbrauch entspricht.</p>
<p>Das ist nicht schlecht — aber es ist wichtig zu wissen, dass Ökostrom-Tarife nicht physisch in Ihrem Haushalt ankommen, sondern statistisch.</p>

<h2>Worauf Sie achten sollten</h2>
<ol>
  <li><strong>Label statt nur Beschriftung</strong>: „Ökostrom“ allein heißt wenig. ok-power oder Grüner Strom Label sind verlässliche Hinweise auf Zusätzlichkeit.</li>
  <li><strong>Anbieter-Hintergrund prüfen</strong>: Manche Anbieter sind Tochter­unternehmen großer Konzerne, die parallel auch Kohle- oder Atom-Strom vermarkten.</li>
  <li><strong>Tarifdetails</strong>: Auch bei Ökostromtarifen gelten die gleichen Kriterien — Arbeitspreis, Grundpreis, Preisgarantie, Vertragslaufzeit.</li>
  <li><strong>Quellen-Mix</strong>: Manche Anbieter bieten verschiedene Tarife mit unterschiedlichem Ökostrom-Anteil. Achten Sie auf 100 %.</li>
</ol>
"""

    faq_pairs = [
        ("Was ist der Unterschied zwischen Ökostrom und „normalem“ Strom?",
         "<p>Physikalisch kein Unterschied — der Strom in der Leitung ist ein Mix. Beim Ökostromtarif kauft Ihr Anbieter aber Strom aus erneuerbaren Quellen in entsprechender Menge ein und stellt das durch Herkunftsnachweise sicher.</p>"),
        ("Welches Ökostrom-Label ist am strengsten?",
         "<p>Sowohl Grüner Strom Label als auch ok-power haben hohe Anforderungen, insbesondere zur Zusätzlichkeit (Förderung neuer Anlagen). Beide gelten als besonders verlässlich.</p>"),
        ("Bringt Ökostrom etwas für die Umwelt?",
         "<p>Ökostromtarife mit Zusätzlichkeit (Label-Tarife) tragen aktiv zum Ausbau erneuerbarer Energien bei. Tarife ohne Zusätzlichkeit bilanzieren bestehende Erzeugung neu, ändern aber wenig am tatsächlichen Energiemix.</p>"),
        ("Sind Ökostromtarife teurer?",
         "<p>Nicht zwangsläufig. Einfache Ökostromtarife (ohne strenges Label) sind oft preislich vergleichbar mit konventionellen Tarifen. Label-Tarife mit Zusätzlichkeit liegen tendenziell etwas höher, der Aufschlag ist aber meist moderat.</p>"),
    ]

    related = [
        ("/oekostrom-vergleich/", "Ökostrom-Vergleich", "Wie Sie Ökostromtarife einordnen."),
        ("/stromtarif-vergleich/", "Stromtarife vergleichen", "Allgemeine Vergleichskriterien."),
        ("/stromtarif-verstehen/", "Stromtarif verstehen", "Glossar zu allen Tarif-Fachbegriffen."),
    ]

    render_blog_post(
        slug="oekostrom-label-erklaert",
        category_label="Ökostrom",
        h1="Ökostrom-Label erklärt: ok-power und Grüner Strom",
        seo_title="Ökostrom-Label: ok-power und Grüner Strom verstehen",
        description="ok-power und Grüner Strom Label im Vergleich. Was die Label wirklich versprechen — und wo Herkunftsnachweise an ihre Grenzen stoßen.",
        lead="Nicht jeder Ökostromtarif ist gleich grün. Die wichtigsten Label und was sie wirklich garantieren — sachlich erklärt.",
        summary_html="<p>Ökostrom-Label wie ok-power und Grüner Strom Label haben strengere Anforderungen als die bloße Bezeichnung „Ökostrom“. Wichtigster Unterschied: Zusätzlichkeit, also die Verpflichtung des Anbieters, in neue erneuerbare Anlagen zu investieren. TÜV-Zertifikate prüfen oft nur die Herkunft, nicht die Zusätzlichkeit.</p>",
        body_html=body,
        faq_pairs=faq_pairs,
        related=related,
        draft=True,
    )


# 6. Stromrechnung lesen
def draft_stromrechnung_lesen():
    body = f"""<h2>Die wichtigsten Posten Ihrer Stromrechnung</h2>
<p>Eine Stromrechnung wirkt auf den ersten Blick komplex, ist aber im Kern immer gleich aufgebaut. Diese Bestandteile finden Sie auf jeder Rechnung:</p>
<ul>
  <li><strong>Verbrauchszeitraum</strong> — der Zeitraum, für den abgerechnet wird (meist 12 Monate)</li>
  <li><strong>Zählerstand Anfang und Ende</strong> — die abgelesenen Stände</li>
  <li><strong>Verbrauch in kWh</strong> — die Differenz, also Ihr Jahres- oder Periodenverbrauch</li>
  <li><strong>Arbeitspreis</strong> — Cent pro kWh, mit dem der Verbrauch multipliziert wird</li>
  <li><strong>Grundpreis</strong> — fester monatlicher oder jährlicher Betrag</li>
  <li><strong>Boni und Abzüge</strong> — wenn vereinbart</li>
  <li><strong>Steuern und Umlagen</strong> — gesonderter Ausweis oder bereits im Arbeitspreis enthalten</li>
  <li><strong>Abschläge</strong> — was Sie monatlich vorausbezahlt haben</li>
  <li><strong>Endbetrag</strong> — Erstattung oder Nachzahlung</li>
</ul>

<h2>So rechnen Sie selbst nach</h2>
<p>Ihre Gesamtkosten setzen sich einfach zusammen:</p>
<p><strong>Gesamtkosten = (Verbrauch × Arbeitspreis) + (12 × Grundpreis)</strong></p>
<p>Beispielrechnung: Bei 3.500 kWh Verbrauch, einem Arbeitspreis von 32 ct/kWh und einem Grundpreis von 9,50 € pro Monat ergibt sich:</p>
<p>3.500 × 0,32 € + 12 × 9,50 € = 1.120 € + 114 € = <strong>1.234 € Jahreskosten</strong></p>
<p>Wenn Sie monatlich 100 € Abschlag gezahlt haben, ergeben sich 1.200 € — also eine Nachzahlung von 34 €. Dann wird der monatliche Abschlag fürs nächste Jahr meist erhöht.</p>

<h2>Arbeitspreis und Grundpreis: Was kostet was?</h2>
<p>Die Aufschlüsselung hilft beim Vergleich. Wenn Ihr Anbieter den Arbeitspreis erhöht, betrifft das jede verbrauchte kWh. Eine Erhöhung des Grundpreises ist verbrauchsunabhängig — Sie zahlen mehr, auch wenn Sie weniger Strom nutzen.</p>
<p>Beide Bestandteile zusammen ergeben Ihren echten Strompreis. Für eine Familie mit hohem Verbrauch zählt der Arbeitspreis stärker, für einen Single mit niedrigem Verbrauch der Grundpreis.</p>

{_inline_cta("Eigenen Tarif einordnen?",
             "Mit Verbrauch und Postleitzahl zeigt CHECK24, welche Tarife günstiger wären als Ihr aktueller.",
             "Tarife jetzt vergleichen")}

<h2>Steuern und Umlagen: Was ist das?</h2>
<p>Der Strompreis enthält mehrere staatliche Bestandteile, die meist in den Arbeitspreis eingerechnet sind:</p>
<ul>
  <li><strong>Stromsteuer</strong> — bundesweit einheitlich</li>
  <li><strong>KWK-Umlage</strong> — fördert Kraft-Wärme-Kopplung</li>
  <li><strong>Offshore-Netzumlage</strong> — Netzanschluss von Offshore-Windparks</li>
  <li><strong>§-19-Umlage</strong> — Industrierabatte für stromintensive Unternehmen</li>
  <li><strong>Konzessionsabgabe</strong> — an die Kommune</li>
  <li><strong>Mehrwertsteuer</strong> — auf die gesamte Summe</li>
</ul>
<p>Aktuelle Werte und Übersichten veröffentlicht die <a href="https://www.bundesnetzagentur.de/" target="_blank" rel="noopener nofollow">Bundesnetzagentur</a>.</p>

<h2>Abschlag: Was bedeutet das?</h2>
<p>Den <strong>Abschlag</strong> zahlen Sie monatlich im Voraus — er ist eine Schätzung Ihrer Jahreskosten geteilt durch 12. Am Ende des Jahres wird abgerechnet: tatsächlicher Verbrauch × Preise, abzüglich aller gezahlten Abschläge ergibt Nachzahlung oder Guthaben.</p>
<p>Wenn Ihr Verbrauch deutlich höher oder niedriger als erwartet ist, können Sie den Abschlag jederzeit anpassen lassen. Das vermeidet böse Überraschungen am Jahresende.</p>

<h2>Häufige Verständnisprobleme</h2>
<ul>
  <li><strong>„Mein Arbeitspreis hat sich geändert“</strong> — möglich bei Steuer- oder Umlagenänderungen, auch ohne explizite Mitteilung des Anbieters.</li>
  <li><strong>„Nachzahlung trotz gleichem Verbrauch“</strong> — meist gestiegener Arbeitspreis seit der letzten Abrechnung.</li>
  <li><strong>„Bonus nicht verrechnet“</strong> — Boni werden manchmal erst am Ende des Bonusjahrs gutgeschrieben — prüfen Sie die Tarifbedingungen.</li>
</ul>
"""

    faq_pairs = [
        ("Was bedeutet Abschlag auf meiner Stromrechnung?",
         "<p>Der monatliche Vorausbetrag, den Sie an Ihren Stromanbieter zahlen. Am Jahresende wird mit dem tatsächlichen Verbrauch abgerechnet — Nachzahlung oder Guthaben ergibt sich daraus.</p>"),
        ("Wieso ist der Arbeitspreis brutto so hoch?",
         "<p>Der Arbeitspreis enthält neben den reinen Beschaffungskosten auch Netzentgelte, Steuern, Umlagen und Mehrwertsteuer. Mehr als die Hälfte des Endpreises sind oft staatliche oder regulierte Bestandteile.</p>"),
        ("Warum unterscheidet sich mein Verbrauch von der Schätzung?",
         "<p>Schätzungen basieren auf Vorjahreswerten. Wenn sich Ihre Lebenssituation geändert hat (Homeoffice, Familienzuwachs, neue Geräte), kann der tatsächliche Verbrauch deutlich abweichen.</p>"),
        ("Kann ich den Abschlag selbst senken?",
         "<p>Ja. Wenn der Abschlag zu hoch ist und Sie regelmäßig Guthaben zurückbekommen, können Sie beim Anbieter eine Anpassung anfordern — meist online im Kundenbereich.</p>"),
    ]

    related = [
        ("/blog/was-ist-arbeitspreis-strom/", "Was ist der Arbeitspreis?", "Erklärung des Preises pro kWh."),
        ("/blog/was-ist-grundpreis-strom/", "Was ist der Grundpreis?", "Der fixe Kostenanteil."),
        ("/stromverbrauch-kwh/", "Stromverbrauch in kWh", "Richtwerte zum Einordnen Ihres Verbrauchs."),
    ]

    render_blog_post(
        slug="stromrechnung-lesen",
        category_label="Stromtarife verstehen",
        h1="Stromrechnung richtig lesen",
        seo_title="Stromrechnung lesen: Arbeitspreis, Grundpreis, Abschlag",
        description="So lesen Sie Ihre Stromrechnung Schritt für Schritt: Arbeitspreis, Grundpreis, Abschlag, Steuern und Umlagen — mit Rechenbeispiel.",
        lead="Stromrechnungen wirken kompliziert. Wir zerlegen sie in die wichtigsten Bestandteile und zeigen, was wo zu finden ist.",
        summary_html="<p>Eine Stromrechnung besteht aus Verbrauch (kWh) × Arbeitspreis plus 12 × Grundpreis, abzüglich gezahlter Abschläge. Steuern und Umlagen sind meist im Arbeitspreis enthalten. Wer den eigenen Verbrauch und die Preisbestandteile kennt, kann Tarife sinnvoll vergleichen.</p>",
        body_html=body,
        faq_pairs=faq_pairs,
        related=related,
        draft=True,
    )


if __name__ == "__main__":
    print("Erstelle 6 Blog-Drafts (mit noindex,nofollow + Draft-Banner):\n")
    draft_grundversorgung_oder_sondervertrag()
    draft_kuendigungsfrist()
    draft_malo_id()
    draft_strompreiserhoehung()
    draft_oekostrom_label()
    draft_stromrechnung_lesen()
    print("\nFertig: 6 Drafts gebaut. Sie erscheinen NICHT im Blog-Index und NICHT in der Sitemap.")
