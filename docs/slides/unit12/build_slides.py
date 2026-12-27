#!/usr/bin/python3
"""Build the Unit 12 classroom deck and matching PDF with LibreOffice UNO."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from praesenz import (ROOT, SITE, TEAL, ORANGE, INK, MUTED, page, picture, text, band,
                       hyperlink, graphic, explain, matrix, pair, opening, roadmap, closing, main)

TITLE = 'Linien und Flächen'


def build():
    opening(TITLE)
    pair('JiTT zu Unit 11 · Rückblick', 'Feuersalamander bei Marburg · offene Fragen',
         ('79 Meldungen', '56 Meldungen mit 25 m und 23 mit 250 m Unsicherheit. Welche übernehmen wir bei einer Grenze von 100 m?'),
         ('45 Positionen', 'Warum können weniger Symbole als Meldungen zu sehen sein? Was lässt sich aus einer Kartenlücke schließen?'),
         'Welche Fragen sind beim Test zu Unit 11 offen geblieben?', 0)
    matrix('Wie viele Orte, wie viele Tiere?', 'Rückblick · Auflösung',
           ['Im Kursdatensatz', 'Zahl', 'Bedeutung'],
           [['Zeilen der CSV', '79', 'Alle Meldungen vor der Auswahl'],
            ['gbif_checked', '56', 'Nur Meldungen mit 25 m Radius'],
            ['Koordinatenpaare', '45', 'Einige Punkte liegen übereinander'],
            ['Verschiedene Tiere', '?', 'Aus den Kennungen nicht abzulesen']],
           [440, 190, 800], 'Eine Lücke kann durch Auswahl oder fehlende Erfassung entstehen.', 0)
    roadmap(TITLE, 'Höhen aus dem Raster lesen',
            ['Wann brauchen wir Punkte, Linien oder Flächen?', 'Welche Daten eignen sich für eine räumliche Auswahl?', 'Welche Nachweise und Gewässer schneiden FFH-Gebiete?'])
    explain('Was Sie am Ende können', 'Lernziele · Vom Objekt zur Aussage',
            [('Geometrie und Quelle wählen', 'Sie unterscheiden Punkt, Linie und Polygon und prüfen anhand der Metadaten, ob sich die Quelle für den Vergleich eignet.'),
             ('Zwei Arten der Auswahl anwenden', 'Sie laden die Layer, wählen die Gebiete nach Kategorie und prüfen die Lage von Punkten und Linien zu den ausgewählten Flächen.'),
             ('Treffer sichern und deuten', 'Sie speichern die Ergebnisse, dokumentieren die Zahlen und erklären einen Grenzfall.')],
            'Das Ergebnis ist ein GeoPackage mit drei geprüften Layern.', 0)
    graphic('Was soll ein Objekt beschreiben?', 'Vektormodell · Punkt, Linie und Polygon',
            'vektor-workflow', 'An der Lahn', 'Ein Fundort ist ein Punkt. Für den Verlauf der Lahn genügt eine Linie. Für die Wasserfläche brauchen wir ein Polygon.')
    graphic('Wie viele Gebiete zählen wir?', 'Vektormodell · Ein Objekt kann mehrere Teile haben',
            'polygon-loch-multipart', 'Eine Zeile pro Objekt',
            'Ein Loch ist ausgespart. Getrennte Teilflächen können dagegen zusammen zu einem Objekt gehören. Zählen Sie für das Protokoll die Zeilen der Attributtabelle.')
    pair('Welche Daten liefert das Geoportal?', 'Anschluss an Unit 10 · Daten für die Analyse',
         ('Kartenbild per WMS', 'Ein Web Map Service zeigt die Lage der Gebiete. Das Bild allein liefert keine Polygongeometrien für die räumliche Auswahl.'),
         ('Objekte mit Attributen', 'Ein Vektordownload oder ein passender Web Feature Service (WFS) liefert Geometrien und Felder wie kategorie.'),
         'Prüfen Sie Geometrietyp, Abdeckung, Datenstand, CRS und Nutzungsrechte.', 2)
    matrix('Die Daten für den Vergleich', 'marburg_geodaten · documentation/quellen.txt · EPSG:25832',
           ['Layer', 'Geometrie', 'Zeilen', 'Herkunft'],
           [['gbif_checked','Punkt','56','Unit 11 · NABU|naturgucker'],
            ['gewaesser','Linie','412','HLNUG · Gewässernetz'],
            ['schutzgebiete','Polygon','22','HMLU über HLNUG']],
           [350, 280, 180, 620], 'FFH steht für Fauna-Flora-Habitat. 12 weitere Objekte sind Naturschutzgebiete.', 2)
    explain('A · Wählen Sie die FFH-Gebiete', 'Einzelarbeit · 15 Minuten · QGIS und documentation/unit12.txt',
            [('Neues Projekt unit12_vectors.qgz in EPSG:25832', 'Aus data_output/unit11_results.gpkg laden Sie gbif_checked. Aus data_raw/marburg_basis.gpkg laden Sie gewaesser und schutzgebiete.'),
             ('Prüfen Sie Typ, CRS und die 22 Gebietszeilen', 'Tabelle schutzgebiete → Objekte nach Ausdruck wählen. Verwenden Sie "kategorie" = \'FFH\'. Notieren Sie die Anzahl in unit12.txt.'),
             ('Exportieren Sie nur die gewählten Objekte', 'GeoPackage · data_output/unit12_results.gpkg · schutzgebiete_auswahl. Laden Sie den Layer und prüfen Sie die Kategorie in seiner Tabelle.')],
            'Eine Person nennt Feld und Anzahl. Alle prüfen ihre gespeicherte Auswahl.', task=True)
    pair('A · Zehn Flächenobjekte zum Vergleich', 'Auflösung · Attributauswahl',
         ('Quelle', '22 Gebietsobjekte in schutzgebiete. Das Feld kategorie unterscheidet 10 FFH-Objekte und 12 Naturschutzgebiete.'),
         ('Ausgabe', 'schutzgebiete_auswahl enthält nur die 10 FFH-Objekte. Deren Geometrien sind unverändert. Blenden Sie den ursprünglichen Layer aus.'),
         'Fügen Sie weitere Layer hinzu. Behalten Sie die bisherigen Layer.')
    graphic('Was geschieht genau auf der Grenze?', 'Räumliche Auswahl · Zwei mögliche Regeln',
            'punkt-auf-polygongrenze', 'Ein gemeinsamer Ort genügt',
            '„Schneidet“ erfasst A und B. „Liegt innerhalb“ erfasst nur A. Für unsere Frage zählt der Rand mit. Der Unsicherheitsradius der gemeldeten Position bleibt bestehen.')
    explain('B · Finden Sie die Nachweise', 'Einzelarbeit · 10 Minuten · QGIS und documentation/unit12.txt',
            [('Verarbeitung → Werkzeugkiste → Nach Position selektieren', 'Objekte aus gbif_checked wählen. Verwenden Sie alle 56 Nachweise und vergleichen Sie mit schutzgebiete_auswahl.'),
             ('Nur „schneidet“ aktivieren, neue Auswahl erstellen', 'Kontrollieren Sie die markierten Zeilen. Notieren Sie Regel, Anzahl und die Entscheidung für einen Punkt genau auf der Grenze.'),
             ('Speichern Sie nur die markierten Punkte', 'Fügen Sie gbif_in_schutzgebieten zu data_output/unit12_results.gpkg hinzu. Prüfen Sie die Zeilenzahl des neuen Layers.')],
            'Eine Person erklärt den Randfall. Alle vergleichen Eingabe und Trefferzahl.', task=True)
    matrix('B · Vier Meldungen treffen die Flächen', 'Auflösung · Eine Zeile je ausgewähltem Nachweis',
           ['Eingabe', 'Vergleich', 'Regel'], [['56 Nachweise', '10 FFH-Objekte', 'schneidet'],
            ['Beispieltreffer', 'gbifID 5017842469', 'mindestens ein Kontakt'],
            ['Ergebnis', '4 Meldungen', 'jede Zeile nur einmal']],
           [370,470,590], 'Vier Treffer belegen weder vier Tiere noch eine Vorliebe für Schutzgebiete.')
    graphic('Wie viel der Linie bleibt erhalten?', 'Auswahl und Zuschneiden',
            'auswahl-zuschneiden', 'Eine andere Frage',
            'Die Auswahl behält das ganze Linienobjekt. Für die Gewässerlänge im Gebiet müssten Sie den innen liegenden Teil bestimmen. Das Zuschneiden ist hier nur ein Vergleich.', 3)
    explain('C · Prüfen Sie die Gewässerlinien', 'Einzelarbeit · 15 Minuten · QGIS und documentation/unit12.txt',
            [('Nach Position selektieren', 'Wählen Sie aus gewaesser alle Linien, die schutzgebiete_auswahl schneiden. Vergleichen Sie eine markierte Linie mit dem Gebietsrand.'),
             ('Nur die Auswahl exportieren', 'Fügen Sie gewaesser_an_schutzgebieten zu data_output/unit12_results.gpkg hinzu. Entfernen Sie die drei Ergebnislayer aus dem Projekt und laden Sie sie neu.'),
             ('Vergleichen und protokollieren', 'Prüfen Sie Quelle, CRS und die drei Anzahlen. Muss eine Linie ganz im Gebiet liegen? Begründen Sie Ihren Satz. Speichern Sie Projekt und Text.')],
            'Zwei Personen zeigen eine Linie und erklären die Zähleinheit. Alle prüfen mit.', task=True)
    matrix('C · Drei Layer in einer Datei', 'Auflösung · data_output/unit12_results.gpkg · EPSG:25832',
           ['Layer', 'Zeilen', 'Was zählen wir?'], [['schutzgebiete_auswahl','10','FFH-Objekte'],
            ['gbif_in_schutzgebieten','4','Nachweise mit Kontakt'],
            ['gewaesser_an_schutzgebieten','106','vollständige Linienobjekte']],
           [684,175,571], 'Bei Problemen die gleichnamigen Layer aus ersatz/unit12_results.gpkg laden.')
    pair('Was sagen die 106 Treffer aus?', 'Ergebnissicherung · Zurück zur Frage',
         ('Begründete Aussage', '106 Linienobjekte haben mindestens einen Ort mit den FFH-Flächen gemeinsam. Ein einzelner Fluss kann aus mehreren Linien bestehen.'),
         ('Nächster Schritt', 'Wie hoch liegt jeder Fundort? Für diese Frage benötigen wir wieder alle 56 Nachweise in gbif_checked aus Unit 11.'),
         'Die vier FFH-Treffer bleiben ein eigenes Ergebnis.')
    closing('24. Januar')


if __name__ == '__main__':
    main(12, TITLE, build)
