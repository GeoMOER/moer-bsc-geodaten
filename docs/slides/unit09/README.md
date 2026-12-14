# Unit 09 – Folien für die Präsenzsitzung

Wie kommt die Temperaturstation Firmaneiplatz auf die Karte? Die Messreihe aus dem Marburger Sensorprojekt verbindet die Units 03–06 mit der Präsenzsitzung für Bachelor und Lehramt.

- [PowerPoint bearbeiten und präsentieren](unit09_praesenz.pptx)
- [PDF der Folien](unit09_praesenz.pdf)
- [Fachliche Erläuterungen und Quellen zu den Folien](moderation.md)

## Für die Sitzung

Lehrende und Studierende verwenden denselben Foliensatz. Auf den Titel folgen die Ergebnisse der 45 abgeschlossenen JiTT-Versuche zu Unit 08 (Folie 2), die Anordnungsfrage zu den Warnregeln im ILIAS-Wortlaut (Folie 3) und die begründete Musterlösung (Folie 4). Folie 5 zeigt den Kursfahrplan. Die drei [Leitfragen aus der HTML-Unit](https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-00_overview.html#in-dieser-lerneinheit-) stehen auf Folie 6 direkt vor den Lernzielen mit Ablauf. Den Einstieg bilden vier Temperaturmessungen vom 9.–12. Juli 2026 mit WGS-84-Koordinaten aus dem Stationsverzeichnis. Die Temperaturtabelle, die Stationskarte in OpenStreetMap, das Gradnetz und die beiden Karten zum Achsentausch verwenden Grad, Bogenminuten und Bogensekunden. Auf der Stationskarte sind der dokumentierte Messort und der vergrößerte Rundungsbereich der Angabe auf 0,01 Bogensekunden eingezeichnet. Für den Vergleich des Achsentauschs ist A der Firmaneiplatz und B der Punkt mit vertauschten Winkelwerten. Danach führt Folie 16 Dezimalgrad ein. Folie 17 zeigt das Rundungsrechteck zur Angabe auf zwei Nachkommastellen und beide Kartenpunkte.

Für die erste Partnerphase genügen Papier und die projizierte Folie. Auf Folien 18–20 erstellen die Paare in zwölf Minuten ein Prüfprotokoll für fünf Ortsangaben. Zeigen Sie die leere Zieltabelle vorab und lassen Sie während der Arbeit die Ausgangsdaten und Prüfkriterien stehen. Zwei Paare erläutern unterschiedliche Fehlerfälle. Anschließend prüfen alle ihre fünf Zeilen an der Lösung. Der Merksatz auf Folie 20 verbindet Winkelgrenzen und erwartete Lage mit der Prüfung möglicher Fehler an der Quelle.

Auf Folie 28 wählt jede Person in zehn Minuten Einzelarbeit zwei Koordinatensysteme aus. Mit der [ArcGIS-Übersicht](https://doc.esri.com/de/arcgis-pro/latest/help/mapping/properties/list-of-supported-map-projections.html) beurteilt sie, wie gut sich damit die Luftlinie zwischen Firmaneiplatz und Neuhöfe auf der Karte messen lässt. [EPSG.io](https://epsg.io/) dient bei Bedarf zur Vertiefung. Alle notieren je System den Namen, ihr Urteil und eine kurze Begründung. Die Lehrperson fragt diese Angaben im Plenum ab und sammelt die Antworten, bevor sie das Beispiel zeigt. Folie 29 zeigt am Beispiel von UTM 32N und Web Mercator, wie weit die Kartenabstände von der Luftlinie auf dem Erdellipsoid abweichen. Die Links stehen auch in der [Kursübersicht](https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-00_overview.html#organisatorisches).

Folie 30 zeigt in einer Grafik den Weg von der Datei über das zugewiesene CRS zu den umgerechneten Meterkoordinaten. Auf Folie 31 fasst die Take-home-Message zusammen, wie Raumbezug, Koordinatenprüfung und Kartenwahl zusammenwirken. Mit Folie 32 endet die Sitzung. Folie 33 dient zum Nachlesen.

## Bearbeitung und Export

Die Gestaltung und die nativen Folienmaster stammen aus der [Marburger PowerPoint-Vorlage](../Vorlagen/präs_ms02_powerpoint_de.pptx). Das Foto-/Kartenmotiv auf Titel und Abschluss stammt aus der [FB19-Vorlage](../Vorlagen/fb19-praesentationsvorlage_16-9-format.pot). Text, Tabellenzellen und die schematischen Gitter sind bearbeitbare PowerPoint-Formen. Die Kursgrafiken sind eingebettet.

Der [Builder](build_slides.py) benötigt LibreOffice und dessen Python-UNO-Anbindung. Aus dem Verzeichnis `docs/` starten.

```bash
/usr/bin/python3 slides/unit09/build_slides.py
```

Der Builder erzeugt PowerPoint und fachliche Notizen neu. Er öffnet die gespeicherte PowerPoint für den PDF-Export erneut und legt dieselbe Datei als [PDF für die Kursseite](../../assets/pdfs/Geodaten_Slides_Unit09.pdf) ab. Direkte PowerPoint-Änderungen vor einem erneuten Lauf in den Builder übertragen oder separat sichern.

Die drei ergänzenden Karten sind als PNG eingebettet. Für eine Neuzeichnung erwartet [build_maps.py](build_maps.py) in einem als Argument übergebenen Ordner die Original-ZIP-Dateien von Natural Earth mit den Verwaltungseinheiten (1:50 Mio.) sowie Orten und Flüssen (1:10 Mio.). Verwendet werden GeoPandas, Matplotlib, PyProj und Shapely. [Natural Earth – Kartendaten](https://www.naturalearthdata.com/downloads/)

Die Karte zum Firmaneiplatz ist ein statischer OpenStreetMap-Export (8,751°–8,790° O und 50,8025°–50,817° N, Exportmaßstab 1:9 000). Die Markierungen und das Rundungsrechteck sind bearbeitbare PowerPoint-Formen. [Stationspunkt](https://www.openstreetmap.org/?mlat=50.814287&mlon=8.772181#map=17/50.814287/8.772181) · [Lizenz und Quellen](https://www.openstreetmap.org/copyright)

Die Karte zur Abstandsaufgabe verwendet einen statischen OpenStreetMap-Export (8,719°–8,806° O und 50,788°–50,820° N, Exportmaßstab 1:21 500). Die beiden Markierungen stammen aus den dokumentierten WGS-84-Koordinaten des Sensorprojekts. [Lizenz und Quellen](https://www.openstreetmap.org/copyright)
