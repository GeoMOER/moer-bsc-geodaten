# Unit 10 – Folien für die Präsenzsitzung

Auf den ersten 26 Folien führt der Weg von der JiTT09-Auswertung über den Messort Firmaneiplatz zur Frage, wie die Lahn im Marburger Gelände verläuft. Zwei Einzelarbeiten von je 15 Minuten führen zum eigenen Projekt in QGIS 3.44.15 „Solothurn“. Am Ende prüfen die Studierenden das gespeicherte Projekt nach einem Neustart und unterscheiden lokale Daten vom Kartenbild eines Webdienstes. Folie 27 schließt die Sitzung ab. Nur bei Bedarf folgen der Vergleich von WMS und WFS auf Folie 28 und die Quellen auf Folie 29.

- [PowerPoint bearbeiten und präsentieren](unit10_praesenz.pptx)
- [PDF der Folien](unit10_praesenz.pdf)
- [Erläuterungen und Quellen zu den Folien](moderation.md)

## Abgleich mit den Fachseiten

Folie 9 markiert in beiden Rastern dieselbe Zelle wie die HTML-Beispiele. Werte und Farben bleiben in PowerPoint einzeln bearbeitbar. Folie 15 verbindet den südlichen Lahnabschnitt mit der Tabellenzeile für `quell_id` 27251. Folie 19 zeigt neben dem Protokoll die Ausdehnung beider Layer und die Flächen ohne Höhenwerte. Folie 24 stellt dem WMS-Bild des Lahnknies das Polygon und seine Tabellenzeile mit der Kennung `NSG:358` gegenüber. Die spätere Prüfung von Beobachtungspunkten ist ein Ausblick auf Units 11 und 12.

Der Link auf Folie 15 führt zur interaktiven Karte. Folie 10 zeigt im QGIS-Browser, aus welchem GeoPackage die später verglichenen Flächen stammen. Folie 17 unterscheidet Zuweisen, Darstellen und Reprojizieren am Firmaneiplatz. Folie 23 zeigt den ausgefüllten Verbindungsdialog mit einem Link zur kopierbaren Dienstadresse. Für den Vortrag sind die Karten direkt in die Präsentation eingebettet.

## Für die Übungen

Öffnen Sie den vollständig entpackten Ordner des Marburger Übungspakets. Für das lokale Projekt brauchen Sie die Layer `firmaneiplatz` und `gewaesser` aus `data_raw/marburg_basis.gpkg`, das digitale Geländemodell `data_raw/dgm_marburg_10m.tif` und das Bearbeitungsprotokoll `documentation/unit10.txt`. Der Kontrollpunkt ist erreicht, wenn sich `unit10_einstieg.qgz` nach dem Beenden und Neustarten von QGIS öffnet und alle drei Layer sichtbar sind.

Die WMS-Demo verwendet den Layer `Naturschutzgebiete` des HLNUG. Für den Vergleich stehen im Paket das Kartenbild `ersatz/wms_schutzgebiete.png` und das Quellenblatt `documentation/quellen.txt` bereit. Die WMS-Einrichtung auf dem eigenen Gerät ist freiwillig. Die einzige Übungsaufgabe zur Nachbereitung sind die JiTT-Fragen zu Unit 10 in ILIAS.

## Gestaltung und Export

Die Präsentation verwendet die nativen Master, Noto Sans und die Farben der [Universitätsvorlage](../Vorlagen/präs_ms02_powerpoint_de.pptx). Das Titel- und Abschlussmotiv stammt aus der [FB19-Vorlage](../Vorlagen/fb19-praesentationsvorlage_16-9-format.pot). Texte und Tabellen bleiben bearbeitbar. Die Karten zum Firmaneiplatz und zum Layerstapel stammen wie die QGIS-Aufnahme und das WMS-Detail aus den [Abbildungen der HTML-Unit](../../assets/images/unit10/). Die [Kartengrafiken](../../../scripts/figures/unit10_marburg.py) lassen sich aus dem Marburger Übungspaket neu erzeugen.

Der [Folienbuilder](build_slides.py) benötigt LibreOffice, die Python-UNO-Anbindung, die zwei Vorlagen und das Marburger Übungspaket. Im Verzeichnis `docs/` ausführen:

```bash
/usr/bin/python3 slides/unit10/build_slides.py
```

Der Builder erzeugt PowerPoint und Foliennotizen neu. Die PDF wird aus der erneut geöffneten PowerPoint exportiert. Der Builder übernimmt dieselbe PDF für die Kursseite unter `docs/assets/pdfs/Geodaten_Slides_Unit10.pdf`. Direkte PowerPoint-Änderungen für künftige Exporte in den Builder übertragen.

## Quellen

Die fünf Kursseiten zu Unit 10 und die QGIS-Kurzcheckliste beschreiben die Übungen. Folie 29 verlinkt auf die Materialien, das deutsche [QGIS-3.44-Benutzerhandbuch](https://docs.qgis.org/3.44/de/docs/user_manual/) und die [HLNUG-Geodienste Naturschutz](https://www.hlnug.de/themen/geografische-informationssysteme/geodienste/naturschutz).
