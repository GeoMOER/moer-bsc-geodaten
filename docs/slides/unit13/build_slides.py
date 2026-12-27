#!/usr/bin/python3
"""Build the Unit 13 classroom deck and matching PDF with LibreOffice UNO."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from praesenz import (ROOT, SITE, TEAL, ORANGE, INK, MUTED, page, picture, text, band,
                       hyperlink, graphic, explain, matrix, pair, opening, roadmap, closing, main)

TITLE = 'Rasterdaten und Geländehöhen'


def build():
    opening(TITLE)
    pair('JiTT zu Unit 12 · Rückblick', 'Offene Fragen · Auswahl nach Lage',
         ('Ein Punkt am Rand', 'Zählt er als Treffer, wenn das gewählte Prädikat „schneidet“ lautet? Welcher Layer liefert die Punkte?'),
         ('Eine Linie durch das Gebiet', 'Bleibt die ganze Linie erhalten? Was bedeuten die 106 Zeilen im Ergebnis?'),
         'Welche Fragen sind beim Test zu Unit 12 offen geblieben?', 0)
    matrix('Wo setzen wir wieder an?', 'Rückblick · Zwei verschiedene Fragen',
           ['Fragestellung', 'Eingabe', 'Ergebnis'],
           [['FFH-Kontakt der Punkte', '56 Meldungen', '4 Meldungen, Rand zählt'],
            ['FFH-Kontakt der Linien', '412 Linien', '106 vollständige Linien'],
            ['Höhe der Fundorte', '56 Meldungen', 'je eine Zeile mit Höhenfeld']],
           [504,345,581], 'Die Höhenabfrage beginnt wieder mit gbif_checked aus Unit 11.', 0)
    roadmap(TITLE, 'Eine Höhenkarte gestalten',
            ['Wie beschreibt ein Raster das Gelände?', 'Was sagen Zellgröße, Farbe und fehlende Werte aus?', 'Wie bekommt jeder Nachweis ein Höhenfeld?'])
    explain('Was Sie am Ende können', 'Lernziele · Vom Raster zur Attributtabelle',
            [('Das Geländemodell lesen', 'Sie unterscheiden Objekte und Rasterzellen. Sie prüfen Zellgröße, Ausdehnung, Bezugssystem, Einheit und fehlende Werte.'),
             ('Höhen sichtbar machen und abfragen', 'Sie wählen einen Farbverlauf, prüfen zwei Zellen und übertragen die Höhen an die Nachweisorte.'),
             ('Den gespeicherten Layer prüfen', 'Sie kontrollieren Tabelle und Raster an zwei Punkten und erklären, wie die Ortsunsicherheit Ihre Aussage begrenzt.')],
            'Das Ergebnis ist ein dauerhaftes Dezimalfeld hoehe_m für alle 56 Meldungen.', 0)
    graphic('Was liegt unter der Baumkrone?', 'Geländehöhe · Vom Firmaneiplatz zum Fundort',
            'dgm-dom-profil', 'Der Boden zählt', 'Das Gelände am Firmaneiplatz liegt laut Kursraster bei rund 183,1 m. Für Fundorte interessiert uns ebenfalls der Boden unter der Vegetation.')
    matrix('Wie groß ist eine Zelle?', 'DGM · Digitales Geländemodell · data_raw/dgm_marburg_10m.tif',
           ['Eigenschaft','Kursraster','Bedeutung'],
           [['Ausdehnung','20 km × 20 km','Rechteck um Marburg'],
            ['Spalten × Zeilen','2 000 × 2 000','4 Millionen Zellen'],
            ['Zellgröße','10 m × 10 m','100 m² je Zelle'],
            ['Band 1','Höhe in m über NHN','Mittel verfügbarer DGM1-Werte']],
           [360,410,660], 'Quelle · Hessen Geodatenmanagement, ATKIS DGM1 · dl-de/zero-2-0', 2)
    graphic('Was bedeuten die Farben?', 'Rasterdarstellung · Band 1',
            'rasterwerte-farben', 'Gleiche Daten, andere Farben',
            'Eine kontinuierliche Farbskala macht Höhenunterschiede sichtbar. Die Wahl der Palette verändert die gespeicherten Zahlen nicht. Prüfen Sie die Werte im Raster.', 2)
    explain('A · Prüfen Sie das Geländeraster', 'Einzelarbeit · 12 Minuten · QGIS und documentation/unit13.txt',
            [('Projekt unit13_raster.qgz in EPSG:25832 anlegen', 'Laden Sie data_raw/dgm_marburg_10m.tif und darüber gbif_checked aus data_output/unit11_results.gpkg. Prüfen Sie die 56 Zeilen.'),
             ('DGM → Eigenschaften → Information und Symbolisierung', 'Prüfen Sie Ausdehnung, Einheit, Zelle und NoData. Verwenden Sie für Band 1 Einkanal-Pseudofarbe und einen kontinuierlichen Verlauf.'),
             ('Zwei Zellen am jeweiligen Punktmittelpunkt abfragen', 'Zoomen Sie zu den gbifID-Werten 5012616638 und 5012778768. DGM aktivieren → Objekte abfragen. Notieren Sie Befunde und IDs im Text.')],
            'Eine Person nennt beide Befunde. Alle vergleichen Einheit und fehlenden Wert.', task=True)
    graphic('A · Was bedeutet die Lücke?', 'Auflösung · Zahl und fehlender Wert',
            'zellgroesse-nodata-genauigkeit', 'Zwei Kontrollpunkte',
            '5012616638 · rund 291,8 m über NHN.\n\n5012778768 · kein gültiger Wert. Das Raster kennzeichnet NoData mit −9999. Eine Höhe von 0 m wäre eine gültige Zahl.', 2)
    graphic('Wie gelangt der Wert an den Punkt?', 'Rasterwerte abtasten · Prinzip',
            'raster-workflow', 'Trefferzelle', 'Der Punkt behält seine Lage. Der Wert von Band 1 wird als Attribut ergänzt. Die 228 m in der Skizze sind ein Rechenbeispiel.', 3)
    explain('B · Übertragen Sie die Höhen', 'Einzelarbeit · 15 Minuten · QGIS und documentation/unit13.txt',
            [('Heben Sie die Punktauswahl auf', 'Werkzeugkiste → Rasterwerte abtasten. Eingabe gbif_checked, Raster dgm_marburg_10m.tif, Präfix hoehe_ und temporäre Ausgabe.'),
             ('Werkzeugkiste → Feld umbenennen', 'Wählen Sie das temporäre Ergebnis. Benennen Sie hoehe_1 in hoehe_m um. Prüfen Sie den Typ Dezimalzahl. Ergebnis zunächst temporär lassen.'),
             ('Den umbenannten Layer exportieren', 'Alle 56 Zeilen in EPSG:25832 nach data_output/unit13_results.gpkg als gbif_mit_hoehe speichern. Werkzeug und Feldwechsel im Text festhalten.')],
            'Eine Person zeigt die Quelle. Alle prüfen Feldname und Datei.', task=True)
    matrix('B · Welcher Layer bleibt erhalten?', 'Auflösung · Ein Feld, drei Arbeitsschritte',
           ['Schritt', 'Feld', 'Ort'], [['Abtasten von Band 1','hoehe_1','temporäres Ergebnis'],
            ['Feld umbenennen','hoehe_m','umbenanntes Ergebnis'],
            ['Alle Objekte speichern','hoehe_m','unit13_results.gpkg']],
           [515,310,605], 'Nur das zuletzt exportierte Ergebnis verwenden. Der Projektname genügt nicht.')
    pair('Was muss die Kontrolle zeigen?', 'Vollständigkeit und Stichprobe',
         ('Alle Meldungen', 'Die Tabelle enthält weiterhin 56 Zeilen. Eine fehlende Höhe bleibt als NULL erhalten. Sie darf beim Zählen nicht als 0 m eingehen.'),
         ('Dieselbe Position', 'Vergleichen Sie die Zeile über die gbifID mit der Zelle unter dem Punkt. Ein Klick neben dem Mittelpunkt kann eine Nachbarzelle treffen.'),
         'Ein passender Tabellenumfang allein belegt noch keine korrekten Höhen.')
    explain('C · Kontrollieren Sie die Datei', 'Einzelarbeit · 12 Minuten · QGIS und documentation/unit13.txt',
            [('Entfernen Sie die temporären Layer und die Exportkopie', 'Laden Sie gbif_mit_hoehe aus data_output/unit13_results.gpkg neu. Prüfen Sie die Quelle und das Feld hoehe_m.'),
             ('Wählen Sie in der Tabelle jeweils neu aus', '"hoehe_m" IS NOT NULL und danach "hoehe_m" IS NULL. Notieren Sie beide Zahlen und prüfen Sie die Summe.'),
             ('Vergleichen Sie mit Ihren Abfragen aus A', 'Beide IDs prüfen. Was bedeuten 25 m Ortsunsicherheit bei 10 m Zellbreite? Satz ergänzen, Auswahl aufheben, Projekt und Text speichern.')],
            'Eine Person erklärt die Summe. Eine zweite begründet, wie genau die Höhe ist.', task=True)
    matrix('C · 35 Zahlen und 21 fehlende Werte', 'Auflösung · gbif_mit_hoehe',
           ['Kontrolle', 'Zeilen', 'Beispiel'], [['hoehe_m IS NOT NULL', '35', '5012616638 · rund 291,8 m'],
            ['hoehe_m IS NULL', '21', '5012778768 · keine Höhe'],
            ['Alle Meldungen', '56', '35 + 21 = 56']],
           [510,215,705], 'Bei Problemen gbif_mit_hoehe aus ersatz/unit13_results.gpkg laden.')
    pair('Wie genau ist die Höhe am Fundort?', 'Ergebnissicherung · Von der Zahl zur Karte',
         ('10 m Zellbreite', 'Die Zahl beschreibt den Mittelwert der verfügbaren Geländehöhen in dieser Zelle. Am Hang können Nachbarzellen deutlich abweichen.'),
         ('25 m Unsicherheitsradius', 'Der tatsächliche Ort kann in einer anderen Zelle liegen. Eine lange Dezimalzahl sagt wenig über die genaue Höhe am Tier aus.'),
         'Unit 14 zeigt die 35 Meldungen mit Höhe und benennt die 21 Lücken.')
    closing('31. Januar')


if __name__ == '__main__':
    main(13, TITLE, build)
