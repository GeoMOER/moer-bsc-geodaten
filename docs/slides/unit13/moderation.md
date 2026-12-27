# Unit 13 – Erläuterungen und Quellen zu den Folien

## 01 · Arbeiten mit Geodaten – Rasterdaten und Geländehöhen

Rasterdaten und Geländehöhen

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit13/unit13-00_overview.html

## 02 · JiTT zu Unit 12 · Rückblick

Zählt er als Treffer, wenn das gewählte Prädikat „schneidet“ lautet? Welcher Layer liefert die Punkte? Bleibt die ganze Linie erhalten? Was bedeuten die 106 Zeilen im Ergebnis?

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit13/unit13-00_overview.html

## 03 · Wo setzen wir wieder an?

FFH-Kontakt der Punkte · 56 Meldungen · 4 Meldungen, Rand zählt
FFH-Kontakt der Linien · 412 Linien · 106 vollständige Linien
Höhe der Fundorte · 56 Meldungen · je eine Zeile mit Höhenfeld

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit13/unit13-00_overview.html

## 04 · Wo stehen wir heute im Kurs?

Rasterdaten und Geländehöhen · Eine Höhenkarte gestalten

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit13/unit13-00_overview.html

## 05 · Drei Leitfragen für Unit 13

Wie beschreibt ein Raster das Gelände?
Was sagen Zellgröße, Farbe und fehlende Werte aus?
Wie bekommt jeder Nachweis ein Höhenfeld?

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit13/unit13-00_overview.html

## 06 · Was Sie am Ende können

Das Geländemodell lesen. Sie unterscheiden Objekte und Rasterzellen. Sie prüfen Zellgröße, Ausdehnung, Bezugssystem, Einheit und fehlende Werte.
Höhen sichtbar machen und abfragen. Sie wählen einen Farbverlauf, prüfen zwei Zellen und übertragen die Höhen an die Nachweisorte.
Den gespeicherten Layer prüfen. Sie kontrollieren Tabelle und Raster an zwei Punkten und erklären, wie die Ortsunsicherheit Ihre Aussage begrenzt.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit13/unit13-00_overview.html

## 07 · Was liegt unter der Baumkrone?

Das Gelände am Firmaneiplatz liegt laut Kursraster bei rund 183,1 m. Für Fundorte interessiert uns ebenfalls der Boden unter der Vegetation.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit13/unit13-01_rasterdaten.html

## 08 · Wie groß ist eine Zelle?

Ausdehnung · 20 km × 20 km · Rechteck um Marburg
Spalten × Zeilen · 2 000 × 2 000 · 4 Millionen Zellen
Zellgröße · 10 m × 10 m · 100 m² je Zelle
Band 1 · Höhe in m über NHN · Mittel verfügbarer DGM1-Werte

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit13/unit13-02_rastereigenschaften.html

## 09 · Was bedeuten die Farben?

Eine kontinuierliche Farbskala macht Höhenunterschiede sichtbar. Die Wahl der Palette verändert die gespeicherten Zahlen nicht. Prüfen Sie die Werte im Raster.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit13/unit13-02_rastereigenschaften.html

## 10 · A · Prüfen Sie das Geländeraster

Projekt unit13_raster.qgz in EPSG:25832 anlegen. Laden Sie data_raw/dgm_marburg_10m.tif und darüber gbif_checked aus data_output/unit11_results.gpkg. Prüfen Sie die 56 Zeilen.
DGM → Eigenschaften → Information und Symbolisierung. Prüfen Sie Ausdehnung, Einheit, Zelle und NoData. Verwenden Sie für Band 1 Einkanal-Pseudofarbe und einen kontinuierlichen Verlauf.
Zwei Zellen am jeweiligen Punktmittelpunkt abfragen. Zoomen Sie zu den gbifID-Werten 5012616638 und 5012778768. DGM aktivieren → Objekte abfragen. Notieren Sie Befunde und IDs im Text.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit13/unit13-03_raster_qgis.html

## 11 · A · Was bedeutet die Lücke?

5012616638 · rund 291,8 m über NHN.

5012778768 · kein gültiger Wert. Das Raster kennzeichnet NoData mit −9999. Eine Höhe von 0 m wäre eine gültige Zahl.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit13/unit13-02_rastereigenschaften.html

## 12 · Wie gelangt der Wert an den Punkt?

Der Punkt behält seine Lage. Der Wert von Band 1 wird als Attribut ergänzt. Die 228 m in der Skizze sind ein Rechenbeispiel.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit13/unit13-03_raster_qgis.html

## 13 · B · Übertragen Sie die Höhen

Heben Sie die Punktauswahl auf. Werkzeugkiste → Rasterwerte abtasten. Eingabe gbif_checked, Raster dgm_marburg_10m.tif, Präfix hoehe_ und temporäre Ausgabe.
Werkzeugkiste → Feld umbenennen. Wählen Sie das temporäre Ergebnis. Benennen Sie hoehe_1 in hoehe_m um. Prüfen Sie den Typ Dezimalzahl. Ergebnis zunächst temporär lassen.
Den umbenannten Layer exportieren. Alle 56 Zeilen in EPSG:25832 nach data_output/unit13_results.gpkg als gbif_mit_hoehe speichern. Werkzeug und Feldwechsel im Text festhalten.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit13/unit13-03_raster_qgis.html

## 14 · B · Welcher Layer bleibt erhalten?

Abtasten von Band 1 · hoehe_1 · temporäres Ergebnis
Feld umbenennen · hoehe_m · umbenanntes Ergebnis
Alle Objekte speichern · hoehe_m · unit13_results.gpkg

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit13/unit13-03_raster_qgis.html

## 15 · Was muss die Kontrolle zeigen?

Die Tabelle enthält weiterhin 56 Zeilen. Eine fehlende Höhe bleibt als NULL erhalten. Sie darf beim Zählen nicht als 0 m eingehen. Vergleichen Sie die Zeile über die gbifID mit der Zelle unter dem Punkt. Ein Klick neben dem Mittelpunkt kann eine Nachbarzelle treffen.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit13/unit13-03_raster_qgis.html

## 16 · C · Kontrollieren Sie die Datei

Entfernen Sie die temporären Layer und die Exportkopie. Laden Sie gbif_mit_hoehe aus data_output/unit13_results.gpkg neu. Prüfen Sie die Quelle und das Feld hoehe_m.
Wählen Sie in der Tabelle jeweils neu aus. "hoehe_m" IS NOT NULL und danach "hoehe_m" IS NULL. Notieren Sie beide Zahlen und prüfen Sie die Summe.
Vergleichen Sie mit Ihren Abfragen aus A. Beide IDs prüfen. Was bedeuten 25 m Ortsunsicherheit bei 10 m Zellbreite? Satz ergänzen, Auswahl aufheben, Projekt und Text speichern.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit13/unit13-03_raster_qgis.html

## 17 · C · 35 Zahlen und 21 fehlende Werte

hoehe_m IS NOT NULL · 35 · 5012616638 · rund 291,8 m
hoehe_m IS NULL · 21 · 5012778768 · keine Höhe
Alle Meldungen · 56 · 35 + 21 = 56

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit13/unit13-03_raster_qgis.html

## 18 · Wie genau ist die Höhe am Fundort?

Die Zahl beschreibt den Mittelwert der verfügbaren Geländehöhen in dieser Zelle. Am Hang können Nachbarzellen deutlich abweichen. Der tatsächliche Ort kann in einer anderen Zelle liegen. Eine lange Dezimalzahl sagt wenig über die genaue Höhe am Tier aus.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit13/unit13-03_raster_qgis.html

## 19 · Ihre Aufgaben in ILIAS

Test Unit 13 · zehn JiTT-Fragen
Unbenotet, ab 50 % bestanden.

Bis Sonntag, 31. Januar 2027, 23:59 Uhr. Portfolio-Test 4 nach Termin 14. Er umfasst die Termine 12 bis 14 einschließlich 13.

Bis Sonntag, 7. Februar 2027, 23:59 Uhr.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit13/unit13-04_assignment.html

## 20 · Vielen Dank für Ihre Aufmerksamkeit

Arbeiten mit Geodaten

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit13/unit13-00_overview.html

