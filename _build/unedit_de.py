# German version of /etsy-unedited-photo. The checker script is reused from the English page,
# with its visible strings swapped; each swap must match exactly once or the build fails.
SLUG = "etsy-unbearbeitetes-foto"
TITLE = "Etsy unbearbeitetes Foto: Regel 2026 und kostenloser Foto-Check"
DESC = "Etsy verlangt pro Angebot ein unbearbeitetes Foto. Prüfe deine Fotos auf KI- und Bearbeitungsspuren, sieh, was erlaubt ist, und schneide oder verkleinere ohne KI. Kostenlos."

BODY = r"""
<h1>Etsy: unbearbeitetes Foto prüfen</h1>
<p class="lead">Die meisten Etsy-Angebote brauchen jetzt mindestens ein unbearbeitetes Foto des echten Artikels. Zieh deine Fotos hierher: Das Tool sucht in der Datei nach Spuren von KI oder Bildbearbeitung und schneidet, verkleinert oder wandelt sie danach ohne KI um. Deine Fotos bleiben in deinem Browser.</p>
<div class="card">
<div id="drop" class="drop" tabindex="0" role="button">Fotos hier ablegen oder zum Auswählen klicken (JPG, PNG, WebP, HEIC)</div>
<input id="file" type="file" accept="image/*,.heic,.heif" multiple hidden>
<div class="controls">
<div><label for="shape">Format der Etsy-Kopie</label><select id="shape"><option value="keep">Originalformat behalten</option><option value="1">Quadratisch zuschneiden</option><option value="1.3333">Querformat 4:3 zuschneiden</option></select></div>
<div><label for="size">Größe</label><select id="size"><option value="2000">Kürzeste Seite 2000 px</option><option value="3000">Kürzeste Seite 3000 px</option><option value="0">Nicht verkleinern</option></select></div>
</div>
<p><button id="zip" class="btn" disabled>Alle Kopien als ZIP (Pro)</button></p>
<p id="status" class="note" aria-live="polite"></p>
<div id="res"></div>
</div>
<p class="note">Die Prüfung ist für beliebig viele Fotos kostenlos. Kopien sind für 10 Fotos pro Durchgang kostenlos und werden einzeln heruntergeladen. <a href="/de#pro">Pro</a> kostet einmalig 19 $ und bringt unbegrenzte Fotos und ZIP-Download in allen Tools von ShopPhoto Kit.</p>

<h2>Was Etsys Regel zum unbearbeiteten Foto sagt</h2>
<p>Etsy hat die Regel am 22. Oktober 2026 angekündigt und am 6. November gelockert. Viele deutschsprachige Artikel stehen noch auf dem Oktober-Stand. Stand Dezember 2026 gilt:</p>
<ul>
<li>Die meisten Angebote brauchen <strong>mindestens ein unbearbeitetes Foto des echten Artikels vor einem echten Hintergrund</strong>.</li>
<li>Eines pro Angebot reicht, auch bei mehreren Varianten.</li>
<li>Es muss nicht das erste Foto sein.</li>
<li>Ein Video zählt nicht als Ersatz.</li>
<li><strong>Seit dem 6. November erlaubt:</strong> zuschneiden, Größe ändern, Wasserzeichen hinzufügen und das Dateiformat ändern, solange dabei kein KI-Tool im Spiel ist.</li>
<li>Etsy will <strong>Anfang 2027</strong> aktiv prüfen und den Termin vorher ankündigen. Einen genauen Tag gibt es noch nicht. Wenn ein Käufer einen Fall eröffnet, weil der Artikel deutlich anders ist, und deine Fotos die Regel nicht erfüllen, kann schon jetzt eine Rückerstattung fällig werden.</li>
</ul>

<h2>Gilt das auch für Verkäufer in Deutschland?</h2>
<p>Ja. Die Bildregeln gelten für alle Etsy-Shops, und Etsy hat die Lockerung vom November auch in der deutschen Etsy-Community bekanntgegeben (Link unten). Dort steht ausdrücklich: Für diese Anpassungen bitte keine KI-gestützten Tools verwenden, sonst kann das Foto als KI-bearbeitet erkannt werden.</p>
<p>Für gewerbliche Verkäufer in der EU schreibt die P2B-Verordnung (EU) 2019/1150 vor, dass Plattformen Änderungen ihrer Bedingungen mindestens 15 Tage vorher ankündigen. Plane also mit einer Vorwarnung, aber nicht mit viel mehr Zeit.</p>

<h2>Was du mit diesem einen Foto machen darfst</h2>
<div class="tablewrap"><table>
<tr><th>Änderung</th><th>Beim unbearbeiteten Foto</th><th>Bei deinen anderen Fotos</th></tr>
<tr><td>Zuschneiden</td><td>Ja, ohne KI-Tools</td><td>Ja</td></tr>
<tr><td>Größe ändern</td><td>Ja, ohne KI-Tools</td><td>Ja</td></tr>
<tr><td>Wasserzeichen</td><td>Ja, ohne KI-Tools</td><td>Ja</td></tr>
<tr><td>Dateiformat ändern, z. B. HEIC zu JPG</td><td>Ja, ohne KI-Tools</td><td>Ja</td></tr>
<tr><td>Licht oder Farben korrigieren</td><td>Nein</td><td>Ja, wenn der Artikel weiter so aussieht wie in echt</td></tr>
<tr><td>Hintergrund entfernen oder ersetzen</td><td>Nein</td><td>Ja, wenn der Artikel weiter so aussieht wie in echt</td></tr>
<tr><td>KI-Bearbeitung</td><td>Nein. Laut Etsy kann das Foto sonst markiert werden</td><td>Ja, wenn der Artikel weiter so aussieht wie in echt</td></tr>
</table></div>
<p>Die Kopien auf dieser Seite nutzen nur die ersten vier Zeilen: einfacher Zuschnitt, einfaches Verkleinern und Speichern als JPG. Keine KI, Farben, Licht und Hintergrund bleiben unverändert. Kleine Fotos werden nie vergrößert und es werden keine Ränder angefügt.</p>

<h2>Für welche Angebote gelten andere Regeln?</h2>
<div class="tablewrap"><table>
<tr><th>Was du verkaufst</th><th>Was du zeigen solltest</th></tr>
<tr><td>Print on Demand auf Standardprodukten</td><td>Ein Stock-Mockup, wenn der Rechteinhaber des Stockfotos es erlaubt</td></tr>
<tr><td>Druckvorlagen, Templates und andere digitale Dateien</td><td>Eine Vorschau oder einen Ausschnitt dessen, was der Käufer bekommt</td></tr>
<tr><td>Digitale Artikel ohne Bild, z. B. Audio</td><td>Ein Bild, das den Artikel darstellt und nicht irreführt</td></tr>
<tr><td>Personalisierte und auf Bestellung gefertigte Artikel</td><td>Fotos von fertigen Stücken, die du schon gemacht hast</td></tr>
<tr><td>Anleitungen, Rezepte und Saatgut</td><td>Ein echtes, unbearbeitetes Foto eines fertigen Ergebnisses. Bei Rastervorlagen wie Kreuzstich reicht eine digitale Vorschau des Musters</td></tr>
</table></div>
<p class="note">Das ist eine Zusammenfassung. Lies für deine Artikelart Etsys Anforderungen an Angebotsbilder (Link unten).</p>

<h2>Wie die Prüfung funktioniert und was sie nicht erkennt</h2>
<p>Kameras, Bildbearbeitungsprogramme und KI-Tools schreiben oft Angaben in die Bilddatei. Die Prüfung liest diese Angaben: Kameramodell, Bearbeitungsprogramm, Content Credentials und die Standardkennzeichnung für KI-Bilder.</p>
<ul>
<li><strong>„KI-Kennzeichnung gefunden“</strong> heißt: Die Datei selbst sagt, dass KI verwendet wurde. Nimm ein anderes Foto.</li>
<li><strong>„Bearbeitungsprogramm gefunden“</strong> heißt: Ein Programm wie Photoshop, Lightroom oder Canva hat die Datei gespeichert. Wenn du nur zugeschnitten oder verkleinert hast, ist das erlaubt. Hast du Licht, Farbe oder Hintergrund geändert, nimm das Original.</li>
<li><strong>„Sieht aus wie eine Kameradatei“</strong> heißt: Es gibt ein Kameramodell und keine Bearbeitungsangaben. Ein gutes Zeichen, aber kein Beweis.</li>
<li><strong>„Keine Angaben in der Datei“</strong> kommt oft vor. Screenshots, Messenger und viele Websites entfernen sie, dann lässt sich nichts sagen.</li>
</ul>
<p>Etsy hat nicht veröffentlicht, wie die eigene Erkennung funktioniert. Kein Tool kann also versprechen, dass ein Foto durchgeht. Am sichersten ist ein Foto direkt aus der Kamera, in der Originaldatei.</p>

<h2>So bereitest du dich bis Anfang 2027 vor</h2>
<ol>
<li>Fang mit deinen Bestsellern an und mit Angeboten, bei denen alle Fotos einen weißen oder ersetzten Hintergrund haben.</li>
<li>Mach von jedem Artikel ein schlichtes Foto: der echte Artikel auf einem echten Tisch, Regal oder an der Wand, bei Tageslicht, ohne Filter.</li>
<li>Schalte in der Kamera-App Filter und „Verbessern“ aus und nutze keine KI-Radierer oder KI-Erweiterung.</li>
<li>Prüfe das Foto hier, lade die Etsy-Kopie herunter und füge sie an beliebiger Stelle ins Angebot ein.</li>
<li>Heb die Originaldatei auf, falls du Einspruch einlegen musst.</li>
</ol>

<h2>Häufige Fragen</h2>
<p><strong>Darf ich ein Foto mit weißem Hintergrund nehmen?</strong> Als eines der anderen Fotos ja. Wurde der weiße Hintergrund nachträglich eingefügt oder aufgehellt, kann es nicht das unbearbeitete Foto sein. Schick das unbearbeitete Foto nicht durch unser <a href="/square-white-background">Tool für weißen Hintergrund</a> (Englisch).</p>
<p><strong>Darf ich weiße Ränder anfügen, damit es quadratisch wird?</strong> In Etsys Liste der erlaubten Änderungen stehen Ränder nicht. Schneide lieber zu.</p>
<p><strong>Darf ich die Helligkeit anpassen?</strong> Etsy nennt Helligkeit nicht bei den erlaubten Änderungen, und Licht korrigieren steht bei den nicht erlaubten. Fotografiere lieber gleich bei gutem Licht.</p>
<p><strong>Funktionieren iPhone-Fotos im HEIC-Format?</strong> Ja. Sie werden hier geprüft und als JPG gespeichert. Für einen ganzen Ordner gibt es den <a href="/heic-to-jpg">HEIC-zu-JPG-Konverter</a> (Englisch).</p>
<p><strong>Behalten die Kopien die Angaben aus der Datei?</strong> Nein. Beim Speichern einer neuen Kopie fallen sie weg, auch der Aufnahmeort. Fotos mit KI-Kennzeichnung bekommen hier keine Kopie.</p>
<p>Weiter: <a href="/de">Fotos für Etsy, eBay, Amazon und Shopify auf einmal anpassen</a>, <a href="/etsy-thumbnail-crop">Vorschau, wie Etsy dein erstes Foto zuschneidet</a> (Englisch) oder <a href="/watermark-product-photos">Wasserzeichen ohne KI</a> (Englisch).</p>

<h2>Offizielle Quellen</h2>
<ul>
<li><a href="https://community.etsy.com/forum/etsys-deutsche-community-121/topic/update-zum-unbearbeiteten-foto-191647/" rel="nofollow">Etsys deutsche Community: Update zum unbearbeiteten Foto (Beitrag des Etsy-Teams)</a></li>
<li><a href="https://community.etsy.com/forum/announcements-290/topic/updated-nov-6-important-updates-to-ai-on-etsy-190573/" rel="nofollow">Etsy-Ankündigung, aktualisiert am 6. November 2026 (Englisch)</a></li>
<li><a href="https://www.etsy.com/seller-handbook/article/1522733284810" rel="nofollow">Etsy Seller Handbook: Updates zu KI auf Etsy, 22. Oktober 2026 (Englisch)</a></li>
<li><a href="https://www.etsy.com/legal/policy/listing-image-requirements/25396267" rel="nofollow">Etsy: Anforderungen an Angebotsbilder</a></li>
<li><a href="https://eur-lex.europa.eu/eli/reg/2019/1150/oj" rel="nofollow">Verordnung (EU) 2019/1150 (P2B), Artikel 3</a></li>
</ul>
<p class="note">Zuletzt geprüft am 28. Dezember 2026. ShopPhoto Kit ist nicht mit Etsy verbunden. Kein Rechtsrat. HEIC wird mit heic-to und libheif (LGPL-3.0) gelesen, siehe <a href="/vendor/LICENSES.txt">Lizenzen</a>.</p>
"""

SWAPS = [
 ("'Could not load the HEIC decoder. Check your connection and try again.'", "'Der HEIC-Decoder konnte nicht geladen werden. Bitte Verbindung prüfen und erneut versuchen.'"),
 ("'This file could not be opened.'", "'Diese Datei konnte nicht geöffnet werden.'"),
 ("'This HEIC file could not be decoded.'", "'Diese HEIC-Datei konnte nicht gelesen werden.'"),
 ("'the standard label for AI-made or AI-edited images'", "'die Standardkennzeichnung für KI-erzeugte oder KI-bearbeitete Bilder'"),
 ("'a \"made or edited with AI\" credit'", "'den Vermerk „mit KI erstellt oder bearbeitet“'"),
 ("'AI image generator settings'", "'Einstellungen eines KI-Bildgenerators'"),
 ("ai.push('the name '+m[1])", "ai.push('den Namen '+m[1])"),
 ("app='Lightroom or Camera Raw'", "app='Lightroom oder Camera Raw'"),
 ("'✗ AI label found','The file contains '+r.ai.join(' and ')+'. Don\\'t use it as your unedited photo.'", "'✗ KI-Kennzeichnung gefunden','Die Datei enthält '+r.ai.join(' und ')+'. Nimm sie nicht als unbearbeitetes Foto.'"),
 ("'! Editing app found: '+r.app,'Fine if you only cropped, resized, added a watermark or changed the format. If you changed light, color or background, go back to the original.'", "'! Bearbeitungsprogramm gefunden: '+r.app,'In Ordnung, wenn du nur zugeschnitten, verkleinert, ein Wasserzeichen hinzugefügt oder das Format geändert hast. Hast du Licht, Farbe oder Hintergrund geändert, nimm das Original.'"),
 ("'✓ Looks like a camera file','Taken with '+r.cam+', with no editing notes in the file.'", "'✓ Sieht aus wie eine Kameradatei','Aufgenommen mit '+r.cam+', ohne Bearbeitungsangaben in der Datei.'"),
 ("'? No notes in the file','Nothing shows how this photo was made. Use the original from your camera or phone if you still have it.'", "'? Keine Angaben in der Datei','Nichts zeigt, wie dieses Foto entstanden ist. Nimm das Original aus Kamera oder Handy, falls du es noch hast.'"),
 ("'No photos found in that selection.'", "'In dieser Auswahl sind keine Fotos.'"),
 ("'Checking photo '+(n+1)+' of '+files.length+(isHeic(f)?' (HEIC can take a few seconds)':'')+'…'", "'Prüfe Foto '+(n+1)+' von '+files.length+(isHeic(f)?' (HEIC dauert ein paar Sekunden)':'')+'…'"),
 ("'This file also has Content Credentials, a signed history some cameras and apps add. They don\\'t mention AI in a way this checker can read.'", "'Die Datei hat außerdem Content Credentials, einen signierten Verlauf, den manche Kameras und Apps anfügen. Einen KI-Hinweis, den diese Prüfung lesen kann, enthalten sie nicht.'"),
 ("'It\\'s '+p.w+'×'+p.h+' px. Etsy recommends at least 2000 px on both sides, so use a larger original if you have one.'", "'Das Foto hat '+p.w+'×'+p.h+' px. Etsy empfiehlt mindestens 2000 px auf beiden Seiten. Nimm ein größeres Original, falls vorhanden.'"),
 ("'Download Etsy-ready copy'", "'Etsy-Kopie herunterladen'"),
 ("', over 1 MB'", "', über 1 MB'"),
 ("el('a','Go Pro for copies of more than 10 photos');g.href='/pricing'", "el('a','Mit Pro Kopien von mehr als 10 Fotos');g.href='/de#pro'"),
 ("'Checked '+(files.length-failed)+' photo(s): '+cnt.ok+' look like camera files, '+cnt.warn+' to look at, '+cnt.bad+' with an AI label.'+(failed?' '+failed+' could not be opened.':'')", "(files.length-failed)+' Foto(s) geprüft: '+cnt.ok+' wie Kameradateien, '+cnt.warn+' zum Anschauen, '+cnt.bad+' mit KI-Kennzeichnung.'+(failed?' '+failed+' konnten nicht geöffnet werden.':'')"),
 ("if(!isPro()){location.href='/pricing';return}", "if(!isPro()){location.href='/de#pro';return}"),
 ("'etsy-unedited-photos.zip'", "'etsy-unbearbeitete-fotos.zip'"),
]

def build(unedit_en):
    js = unedit_en[unedit_en.index("<style>.row{"):]
    for a, b in SWAPS:
        assert js.count(a) == 1, a
        js = js.replace(a, b)
    return BODY + js
