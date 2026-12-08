# Unit 10 – Erläuterungen und Quellen zu den Folien

## 01 · Geodatenmodelle, QGIS und Datenquellen

Die Sitzung verbindet Vektor- und Rastermodelle mit einem lokalen Projekt in QGIS 3.44.15 „Solothurn“. Der Arbeitsordner enthält Projektdatei, Geodaten und Dokumentation.

Quellen / Anschluss an die HTML-Lernumgebung:
GeoMOER · Universität Marburg, FB19 · Präsentationsvorlagen.

## 02 · JiTT · Rückblick auf Unit 09

Die Besprechung knüpft an die tatsächlichen Rückmeldungen zu Unit 09 an.

## 03 · Von Datenmodellen zum ersten QGIS-Projekt

Das Ergebnis ist ein gespeichertes Projekt, das beide lokalen Datenquellen beim erneuten Öffnen wiederfindet.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-00_overview.html

## 04 · Zwei Modelle räumlicher Wirklichkeit

Ein Vektorfeature beschreibt ein einzelnes Objekt mit Geometrie und Attributen. In einem Raster steht jeder Zelle ein Wert zu. Das Modell hängt von der Frage, dem Maßstab und den verfügbaren Daten ab.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-01_datenmodelle.html
Bild: assets/images/unit10/datenmodelle.svg

## 05 · Wie lässt sich ein Fluss darstellen?

Ein Fluss kann als Linie seinen Verlauf beschreiben. Erfasst man seine Ufer als Grenze einer Fläche, lässt sich die Wasserfläche darstellen.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-01_datenmodelle.html

## 06 · Vom Fluss zur Rasterzelle

Die Flusslinie gibt den Verlauf an. Ein Polygon zeigt die Ausdehnung zwischen den Ufern. In einem Raster kann ein Zellwert beispielsweise eine Höhe in Metern oder eine Landbedeckungsklasse bezeichnen.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-01_datenmodelle.html

## 07 · Welches Modell passt zu welcher Frage?

Die Modellauswahl folgt der Information, die die jeweilige Frage verlangt.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-01_datenmodelle.html

## 08 · Welche Information liefert das Modell?

Einzelbeobachtungen haben Positionen, Radwege einen Verlauf, Schutzgebiete eine Fläche und Grenze. Höhenwerte und Landbedeckungsklassen können als Zellwerte vorliegen.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-01_datenmodelle.html

## 09 · Projekt, Layer und Datenquelle

Die QGZ-Datei speichert unter anderem Projekt-CRS, Layerreihenfolge, Darstellungsregeln, Kartenausschnitt und Verweise auf Datenquellen.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html
Bild: assets/images/unit10/projekt-layer-datei.svg
https://docs.qgis.org/3.44/de/docs/user_manual/introduction/project_files.html

## 10 · Warum fehlen die Layer?

Im Beispiel liegen die beiden lokalen Geodatendateien außerhalb der QGZ-Datei.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html

## 11 · Projekt und Daten gemeinsam erhalten

Relative Pfade können auf einem anderen Rechner weiterhin funktionieren, wenn die Dateien zusammen mit dem Projekt an der erwarteten relativen Position liegen.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html

## 12 · Orientierung in QGIS 3.44.15

In QGIS 3.44.15 lassen sich Datenquellen im Browser öffnen. Die aktivierten Layer und ihre Reihenfolge bestimmen die Inhalte der Kartenansicht. Die Anordnung der Bedienfelder kann je nach Installation variieren.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html
Bild: assets/images/unit10/qgis-oberflaeche.svg
https://docs.qgis.org/3.44/de/docs/user_manual/introduction/qgis_gui.html

## 13 · Unser verbindlicher Praxisweg

Das Marburger Übungspaket enthält die lokale Vektor- und Rasterquelle. Für die spätere WMS-Demonstration ist ein Bild im Paket enthalten.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/material/qgis-kernpfade.html#unit10

## 14 · Arbeitsordner und Projekt vorbereiten

Wie in Unit 07 erschließt die README den Aufbau. documentation/quellen.md beschreibt die Herkunft der Daten. Eigene Arbeitsschritte gehören in documentation/processing_notes.md.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html
https://geomoer.github.io/moer-bsc-geodaten/material/qgis-kernpfade.html#unit10

## 15 · Gewässerlayer laden

Das Gewässernetz stammt aus der Tabelle gewaesser des GeoPackages. Die 412 Linienfeatures sind Datensätze im Ausschnitt, keine Zählung eigenständiger Flüsse.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html
https://geomoer.github.io/moer-bsc-geodaten/material/qgis-kernpfade.html#unit10

## 16 · Höhenraster laden

Das digitale Geländemodell hat 2000 × 2000 Zellen mit 10 m Kantenlänge. Die Zahlen im Raster sind Höhen in Metern. Flächen ohne Höhenwert können durchsichtig erscheinen.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html
https://geomoer.github.io/moer-bsc-geodaten/material/qgis-kernpfade.html#unit10

## 17 · Verdeckt heißt nicht gelöscht

Ein deckendes Raster über den Linien kann deren Darstellung verdecken. Ein Umordnen im Layer-Bereich lässt die Geodaten unverändert.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html
Bild: assets/images/unit10/layerreihenfolge.svg

## 18 · Beide Layer kurz bedienen

Verschwindet beim Ausblenden des Gewässerlayers nur die Linienzeichnung und beim Ausblenden des DGM nur das Höhenbild, lassen sich die beiden Informationsebenen in der Karte unterscheiden.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html
https://geomoer.github.io/moer-bsc-geodaten/material/qgis-kernpfade.html#unit10

## 19 · Feature und Tabellenzeile verbinden

Beim Gewässerlayer gehört zu jeder Feature-Geometrie genau eine Tabellenzeile. Das Feld quell_id enthält die Kennung aus der Quelle. Der Wert hängt vom ausgewählten Gewässerfeature ab.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html

## 20 · Was steht in den Layereigenschaften?

Zuerst die beiden Layer prüfen. Fragen Sie dann, welches CRS für die Kartenanzeige in Grad zu ändern ist. Stellen Sie in der Demo das Projekt kurz auf EPSG:4326. Vergleichen Sie die Statusleiste mit den Eigenschaften von gewaesser: Layer-CRS EPSG:25832 und Ausdehnung in Metern bleiben erhalten. Die Gewässer bleiben über dem Gelände ausgerichtet. Für die Zuweisung eines Layer-CRS wäre eine gesicherte Angabe zur Quelldatei nötig. Stellen Sie vor dem Speichern wieder EPSG:25832 als Projekt-CRS ein.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html
https://geomoer.github.io/moer-bsc-geodaten/material/qgis-kernpfade.html#unit10

## 21 · Kontrollen dokumentieren

Projekt, Datenquelle, Modell, Layer-CRS und räumliche Ausdehnung werden für den späteren Wiedergebrauch im Paketprotokoll dokumentiert.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html
https://geomoer.github.io/moer-bsc-geodaten/material/qgis-kernpfade.html#unit10

## 22 · QGIS beenden und das Projekt erneut öffnen

Nach dem vollständigen Beenden von QGIS liest eine neue Sitzung den gespeicherten Projektstand und die gespeicherten Datenpfade.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html
https://geomoer.github.io/moer-bsc-geodaten/material/qgis-kernpfade.html#unit10

## 23 · Nach dem Öffnen fehlt ein Layer

In diesem Fall kann QGIS eine bereits im Projekt verzeichnete Datenquelle nicht finden.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html

## 24 · Ablage prüfen – dann Ergebnis sichern

Nach einer Änderung des Datenpfads zeigt ein weiterer Öffnungstest, ob QGIS den gespeicherten Arbeitsstand einschließlich beider Quellen wiederherstellen kann.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html
https://geomoer.github.io/moer-bsc-geodaten/material/qgis-kernpfade.html#unit10

## 25 · Welche Quelle liegt auf Ihrem Rechner?

Ein Download liegt lokal vor. Ein Webdienst antwortet auf einzelne Anfragen über das Netzwerk. Datenstand, Quelle und Nutzungsbedingungen gehören bei beiden zur Dokumentation.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-03_datenquellen.html
Bild: assets/images/unit10/download-webdienst.svg

## 26 · Was liefert ein Web Map Service?

Ein Web Map Service (WMS) liefert ein gerendertes Bild für den angeforderten Ausschnitt. Ein solcher Kartendienst kann zusätzlich Objektinformationen anbieten.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-03_datenquellen.html

## 27 · Schutzgebiete aus dem WMS anzeigen

Der HLNUG-Dienst bietet unter anderem den Layer Naturschutzgebiete an. Die Verbindungsadresse sowie die Herkunfts- und Nutzungsangaben sind im Paket dokumentiert.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-03_datenquellen.html

## 28 · Was können Sie im Kartenbild untersuchen?

Die vorbereitete WMS-Abbildung und der gespeicherte Capabilities-Auszug beziehen sich auf den im Paket dokumentierten Abruf. Eine lokale Linie kann als Feature ausgewählt werden. Im WMS-Kartenbild ist dieselbe Art geometrischer Auswertung nicht verfügbar.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-03_datenquellen.html
Ersatzbild aus assets/data/marburg/marburg_geodaten.zip

## 29 · Exit-Ticket: Was speichert Ihr Projekt?

Das Exit-Ticket greift die Projektdatei und die Quellen des eigenen Öffnungstests auf.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-00_overview.html

## 30 · Was gehört zum vollständigen Arbeitsordner?

Die Projektdatei enthält Darstellungsregeln und Verweise. Die eigentlichen Gewässergeometrien und Rasterwerte liegen in den Dateien im Datenordner. Die einzige Übungsaufgabe sind die JiTT-Fragen zu Unit 10.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-04_assignment.html

## 31 · WMS oder WFS?

Ein WMS liefert Kartenbilder, ein WFS Vektorfeatures einschließlich Geometrie und Attributen.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-03_datenquellen.html
Bild: assets/images/unit10/wms-wfs.svg

## 32 · Materialien und Quellen

Die Kursabbildungen stellen fachliche Zusammenhänge schematisch dar. Das WMS-Ersatzbild stammt aus dem Marburger Übungspaket.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-00_overview.html
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-01_datenmodelle.html
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-03_datenquellen.html
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-04_assignment.html
https://geomoer.github.io/moer-bsc-geodaten/material/qgis-kernpfade.html#unit10
https://docs.qgis.org/3.44/de/docs/user_manual/
https://www.hlnug.de/themen/geografische-informationssysteme/geodienste/naturschutz
https://geodienste-umwelt.hessen.de/arcgis/services/inspire/schutzgebiete/MapServer/WmsServer

## 33 · Vielen Dank für Ihre Aufmerksamkeit

Geodaten · Unit 10 · Fachbereich 19, Philipps-Universität Marburg.

Quellen / Anschluss an die HTML-Lernumgebung:
GeoMOER · Universität Marburg, FB19 · Präsentationsvorlagen.

