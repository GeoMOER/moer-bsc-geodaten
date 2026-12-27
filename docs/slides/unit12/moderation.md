# Unit 12 – Erläuterungen und Quellen zu den Folien

## 01 · Arbeiten mit Geodaten – Linien und Flächen

Linien und Flächen

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit12/unit12-00_overview.html

## 02 · JiTT zu Unit 11 · Rückblick

56 Meldungen mit 25 m und 23 mit 250 m Unsicherheit. Welche übernehmen wir bei einer Grenze von 100 m? Warum können weniger Symbole als Meldungen zu sehen sein? Was lässt sich aus einer Kartenlücke schließen?

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit12/unit12-00_overview.html

## 03 · Wie viele Orte, wie viele Tiere?

Zeilen der CSV · 79 · Alle Meldungen vor der Auswahl
gbif_checked · 56 · Nur Meldungen mit 25 m Radius
Koordinatenpaare · 45 · Einige Punkte liegen übereinander
Verschiedene Tiere · ? · Aus den Kennungen nicht abzulesen

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit12/unit12-00_overview.html

## 04 · Wo stehen wir heute im Kurs?

Linien und Flächen · Höhen aus dem Raster lesen

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit12/unit12-00_overview.html

## 05 · Drei Leitfragen für Unit 12

Wann brauchen wir Punkte, Linien oder Flächen?
Welche Daten eignen sich für eine räumliche Auswahl?
Welche Nachweise und Gewässer schneiden FFH-Gebiete?

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit12/unit12-00_overview.html

## 06 · Was Sie am Ende können

Geometrie und Quelle wählen. Sie unterscheiden Punkt, Linie und Polygon und prüfen anhand der Metadaten, ob sich die Quelle für den Vergleich eignet.
Zwei Arten der Auswahl anwenden. Sie laden die Layer, wählen die Gebiete nach Kategorie und prüfen die Lage von Punkten und Linien zu den ausgewählten Flächen.
Treffer sichern und deuten. Sie speichern die Ergebnisse, dokumentieren die Zahlen und erklären einen Grenzfall.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit12/unit12-00_overview.html

## 07 · Was soll ein Objekt beschreiben?

Ein Fundort ist ein Punkt. Für den Verlauf der Lahn genügt eine Linie. Für die Wasserfläche brauchen wir ein Polygon.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit12/unit12-01_vektordaten.html

## 08 · Wie viele Gebiete zählen wir?

Ein Loch ist ausgespart. Getrennte Teilflächen können dagegen zusammen zu einem Objekt gehören. Zählen Sie für das Protokoll die Zeilen der Attributtabelle.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit12/unit12-01_vektordaten.html

## 09 · Welche Daten liefert das Geoportal?

Ein Web Map Service zeigt die Lage der Gebiete. Das Bild allein liefert keine Polygongeometrien für die räumliche Auswahl. Ein Vektordownload oder ein passender Web Feature Service (WFS) liefert Geometrien und Felder wie kategorie.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit12/unit12-02_geoportale.html

## 10 · Die Daten für den Vergleich

gbif_checked · Punkt · 56 · Unit 11 · NABU|naturgucker
gewaesser · Linie · 412 · HLNUG · Gewässernetz
schutzgebiete · Polygon · 22 · HMLU über HLNUG

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit12/unit12-02_geoportale.html

## 11 · A · Wählen Sie die FFH-Gebiete

Neues Projekt unit12_vectors.qgz in EPSG:25832. Aus data_output/unit11_results.gpkg laden Sie gbif_checked. Aus data_raw/marburg_basis.gpkg laden Sie gewaesser und schutzgebiete.
Prüfen Sie Typ, CRS und die 22 Gebietszeilen. Tabelle schutzgebiete → Objekte nach Ausdruck wählen. Verwenden Sie "kategorie" = 'FFH'. Notieren Sie die Anzahl in unit12.txt.
Exportieren Sie nur die gewählten Objekte. GeoPackage · data_output/unit12_results.gpkg · schutzgebiete_auswahl. Laden Sie den Layer und prüfen Sie die Kategorie in seiner Tabelle.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit12/unit12-03_vektoren_qgis.html

## 12 · A · Zehn Flächenobjekte zum Vergleich

22 Gebietsobjekte in schutzgebiete. Das Feld kategorie unterscheidet 10 FFH-Objekte und 12 Naturschutzgebiete. schutzgebiete_auswahl enthält nur die 10 FFH-Objekte. Deren Geometrien sind unverändert. Blenden Sie den ursprünglichen Layer aus.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit12/unit12-03_vektoren_qgis.html

## 13 · Was geschieht genau auf der Grenze?

„Schneidet“ erfasst A und B. „Liegt innerhalb“ erfasst nur A. Für unsere Frage zählt der Rand mit. Der Unsicherheitsradius der gemeldeten Position bleibt bestehen.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit12/unit12-01_vektordaten.html

## 14 · B · Finden Sie die Nachweise

Verarbeitung → Werkzeugkiste → Nach Position selektieren. Objekte aus gbif_checked wählen. Verwenden Sie alle 56 Nachweise und vergleichen Sie mit schutzgebiete_auswahl.
Nur „schneidet“ aktivieren, neue Auswahl erstellen. Kontrollieren Sie die markierten Zeilen. Notieren Sie Regel, Anzahl und die Entscheidung für einen Punkt genau auf der Grenze.
Speichern Sie nur die markierten Punkte. Fügen Sie gbif_in_schutzgebieten zu data_output/unit12_results.gpkg hinzu. Prüfen Sie die Zeilenzahl des neuen Layers.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit12/unit12-03_vektoren_qgis.html

## 15 · B · Vier Meldungen treffen die Flächen

56 Nachweise · 10 FFH-Objekte · schneidet
Beispieltreffer · gbifID 5017842469 · mindestens ein Kontakt
Ergebnis · 4 Meldungen · jede Zeile nur einmal

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit12/unit12-03_vektoren_qgis.html

## 16 · Wie viel der Linie bleibt erhalten?

Die Auswahl behält das ganze Linienobjekt. Für die Gewässerlänge im Gebiet müssten Sie den innen liegenden Teil bestimmen. Das Zuschneiden ist hier nur ein Vergleich.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit12/unit12-03_vektoren_qgis.html

## 17 · C · Prüfen Sie die Gewässerlinien

Nach Position selektieren. Wählen Sie aus gewaesser alle Linien, die schutzgebiete_auswahl schneiden. Vergleichen Sie eine markierte Linie mit dem Gebietsrand.
Nur die Auswahl exportieren. Fügen Sie gewaesser_an_schutzgebieten zu data_output/unit12_results.gpkg hinzu. Entfernen Sie die drei Ergebnislayer aus dem Projekt und laden Sie sie neu.
Vergleichen und protokollieren. Prüfen Sie Quelle, CRS und die drei Anzahlen. Muss eine Linie ganz im Gebiet liegen? Begründen Sie Ihren Satz. Speichern Sie Projekt und Text.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit12/unit12-03_vektoren_qgis.html

## 18 · C · Drei Layer in einer Datei

schutzgebiete_auswahl · 10 · FFH-Objekte
gbif_in_schutzgebieten · 4 · Nachweise mit Kontakt
gewaesser_an_schutzgebieten · 106 · vollständige Linienobjekte

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit12/unit12-03_vektoren_qgis.html

## 19 · Was sagen die 106 Treffer aus?

106 Linienobjekte haben mindestens einen Ort mit den FFH-Flächen gemeinsam. Ein einzelner Fluss kann aus mehreren Linien bestehen. Wie hoch liegt jeder Fundort? Für diese Frage benötigen wir wieder alle 56 Nachweise in gbif_checked aus Unit 11.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit12/unit12-03_vektoren_qgis.html

## 20 · Ihre Aufgaben in ILIAS

Test Unit 12 · zehn JiTT-Fragen
Unbenotet, ab 50 % bestanden.

Bis Sonntag, 24. Januar 2027, 23:59 Uhr. Portfolio-Test 4 nach Termin 14. Er umfasst die Termine 12 bis 14 einschließlich 13.

Bis Sonntag, 7. Februar 2027, 23:59 Uhr.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit12/unit12-04_assignment.html

## 21 · Vielen Dank für Ihre Aufmerksamkeit

Arbeiten mit Geodaten

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit12/unit12-00_overview.html

