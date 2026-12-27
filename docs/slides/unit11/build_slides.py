#!/usr/bin/python3
"""Build the Unit 11 classroom deck with LibreOffice UNO (no downloads).

Run with /usr/bin/python3, which provides the distro's python3-uno package.
Text, tables and diagrams remain editable PowerPoint shapes. Shared drawing
helpers are loaded from the Unit 10 builder so both decks stay consistent.
"""
from pathlib import Path
import importlib.util
import shutil
import subprocess
import tempfile
import time
import uuid
from zipfile import ZipFile

import uno

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
TEMPLATE = ROOT/'slides/Vorlagen/präs_ms02_powerpoint_de.pptx'
FB19 = ROOT/'slides/Vorlagen/fb19-praesentationsvorlage_16-9-format.pot'
FB19_IMAGE = OUT/'assets/fb19-marburg-europa.png'
PACKAGE = ROOT/'assets/data/marburg/marburg_geodaten.zip'
COURSE = 'https://geomoer.github.io/moer-bsc-geodaten/unit11/'
DATASET = 'https://doi.org/10.15468/uc1apo'
RECORDS = []

spec = importlib.util.spec_from_file_location('unit10_slide_helpers', OUT.parent/'unit10/build_slides.py')
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)

W, H, SCALE = base.W, base.H, base.SCALE
INK, TEAL, ORANGE = base.INK, base.TEAL, base.ORANGE
BG, WHITE, PALE, GRID, MUTED = base.BG, base.WHITE, base.PALE, base.GRID, base.MUTED
prop, enum = base.prop, base.enum
box, text, poly, line = base.box, base.text, base.poly, base.line
hyperlink, picture = base.hyperlink, base.picture
band, card, steps, table = base.band, base.card, base.steps, base.table


def slide(title, section, notes, source='', kind='content'):
    n = len(RECORDS) + 1
    pages = DOC.getDrawPages()
    page = pages.getByIndex(0) if n == 1 else pages.insertNewByIndex(n - 1)
    for i in range(page.Count - 1, -1, -1):
        page.remove(page.getByIndex(i))
    page.setMasterPage(MASTERS[{'title': 'Titelfolie', 'closing': 'Kontakt'}.get(kind, 'Titel und Inhalt')])
    page.IsFooterVisible = False
    page.IsPageNumberVisible = False
    page.IsDateTimeVisible = False
    page.Width, page.Height = W, H
    page.Name = f'{n:02d} {title}'
    if kind == 'content':
        text(page, 100, 48, 1400, 114, title, 34, bold=True)
        text(page, 100, 173, 1400, 30, section, 12, TEAL, True)
        text(page, 100, 852, 1100, 30,
             'Universität Marburg | Fachbereich 19 · Geographie | Geodaten · Unit 11', 10, MUTED)
        text(page, 1512, 850, 42, 25, str(n), 10, INK, False, 'CENTER')
    note_text = notes
    if source:
        note_text += '\n\nQuellen / Anschluss an die HTML-Lernumgebung:\n' + source
    notes_page = page.getNotesPage()
    for i in range(notes_page.Count):
        shape = notes_page.getByIndex(i)
        if shape.ShapeType == 'com.sun.star.presentation.NotesShape':
            shape.String = note_text
    RECORDS.append(dict(number=n, title=title, notes=note_text))
    return page


def plot_points(p, x, y, side):
    """Use the projected coordinates of the checked classroom layer at equal scale."""
    import sqlite3
    import struct
    with ZipFile(PACKAGE) as z:
        data = z.read('marburg_geodaten/ersatz/unit11_results.gpkg')
    db = sqlite3.connect(':memory:')
    db.deserialize(data)
    geometries = db.execute('SELECT geom FROM gbif_checked').fetchall()
    db.close()
    # GeoPackage header without envelope, then little-endian WKB Point.
    assert all(g[:4] == b'GP\x00\x01' and struct.unpack_from('<II', g, 4) == (25832, 257)
               for g, in geometries)
    points = [struct.unpack_from('<dd', g, 13) for g, in geometries]
    assert len(points) == 56 and len(set(points)) == 45
    box(p, x, y, side, side, PALE, TEAL)
    for k in range(1, 4):
        d = side * k / 4
        line(p, x+d, y, x+d, y+side, GRID, 20)
        line(p, x, y+d, x+side, y+d, GRID, 20)
    for east, north in points:
        px = x + (east-474000) / 20000 * side
        py = y + (5639000-north) / 20000 * side
        box(p, px-6, py-6, 12, 12, TEAL, ellipse=True)
    text(p, x, y+side+10, side+100, 50, 'Norden oben · Gitterweite 5 km', 17, MUTED)


def build():
    overview = COURSE + 'unit11-00_overview.html'
    points = COURSE + 'unit11-01_punktdaten.html'
    gbif = COURSE + 'unit11-02_gbif.html'
    practice = COURSE + 'unit11-03_punkte_qgis.html'
    assignment = COURSE + 'unit11-04_assignment.html'
    site = COURSE.removesuffix('unit11/')
    core = site + 'material/qgis-kernpfade.html#unit11'
    media = ROOT/'assets/images/unit11'
    credit = 'NABU|naturgucker über GBIF · 08.09.2026 · CC BY 4.0 · doi:10.15468/uc1apo'
    data = gbif + '\n' + credit + '\n' + DATASET
    previous = site + 'unit10/unit10-01_datenmodelle.html'

    def source(p, label=credit):
        text(p, 95, 805, 1410, 40, label, 14, MUTED)

    def task(title, section, items, share, notes):
        p = slide(title, section, notes, practice+'\n'+core)
        for i, (heading, instruction) in enumerate(items):
            y = 219 + 160*i
            box(p, 85, y, 61, 61, TEAL, ellipse=True)
            text(p, 85, y+7, 61, 48, str(i+1), 25, WHITE, True, 'CENTER')
            text(p, 180, y, 1320, 52, heading, 27, bold=True)
            text(p, 180, y+57, 1320, 100, instruction, 22, MUTED)
        band(p, share, y=710, size=21)
        hyperlink(text(p, 95, 798, 780, 42, 'Anleitung mit allen Schritten', 17, TEAL, True), practice)
        hyperlink(text(p, 970, 798, 525, 42, 'Kurzweg · Unit 11', 17, TEAL, True), core)

    p = slide('Arbeiten mit Geodaten – Punktdaten und GBIF', 'Unit 11',
              'Von der Beobachtung des Feuersalamanders zum geprüften Punktlayer.', overview, kind='title')
    picture(p, FB19_IMAGE, 44, 350, 539, 539*135/394)
    text(p, 625, 285, 850, 300, 'Arbeiten mit Geodaten\n– Punktdaten und GBIF', 36, WHITE)
    text(p, 625, 614, 840, 70, 'Unit 11', 28, WHITE)
    text(p, 625, 744, 840, 100, 'Fachbereich 19 · Geographie\nPhilipps-Universität Marburg', 19, WHITE)

    p = slide('JiTT zu Unit 10 · Rückblick', 'Offene Fragen zu Datenmodellen und QGIS',
              'Temperaturmessungen an Station 24, Firmaneiplatz in Marburg. Ein Messort kommt in mehreren Zeilen vor.', previous)
    table(p, ['Datum', 'Temperatur', 'Station'], [
        ['09.07.2026', '23,65 °C', 'Firmaneiplatz'], ['10.07.2026', '22,98 °C', 'Firmaneiplatz'],
        ['11.07.2026', '24,57 °C', 'Firmaneiplatz'], ['12.07.2026', '25,43 °C', 'Firmaneiplatz']],
        [295, 280, 325], row_h=85, size=22)
    card(p, 1030, 235, 480, 424, 'Station 24', 'Wie viele Messorte zeigt die Tabelle?\n\nWelche Datei braucht QGIS, um die Station anzuzeigen?', size=23)
    band(p, 'Welche Fragen sind beim Test zu Unit 10 offen geblieben?')

    p = slide('Vier Messungen an einem Ort', 'Rückblick · Auflösung',
              'Die Projektdatei hält Verweise auf die Datenquellen fest. Der Ordner aus Unit 10 bleibt zusammen.', previous+'\n'+site+'material/marburg.html')
    steps(p, [('Ein Messort', 'Die Station bleibt am Firmaneiplatz. Datum und Temperatur wechseln.'),
              ('Ein Punktlayer', 'In data_raw/marburg_basis.gpkg liegt der Layer firmaneiplatz.'),
              ('Ein Projekt', 'unit10_einstieg.qgz speichert die Darstellung und den Verweis auf die Datei. Beim Kopieren brauchen Sie den ganzen Ordner.')])
    band(p, 'Was passiert, wenn jede Beobachtung einen eigenen Punkt erhält?', size=23)

    p = slide('Wo stehen wir heute im Kurs?', 'Kursfahrplan · Punktdaten',
              'Auf die Punktdaten folgen räumliche Auswahlen mit Linien und Polygonen.', overview)
    picture(p, media/'Overview_Unit11-14.png', 85, 215, 1040, 585)
    box(p, 1167, 265, 8, 213, ORANGE)
    text(p, 1195, 264, 325, 60, 'Heute · Unit 11', 24, ORANGE, True)
    text(p, 1195, 330, 325, 166, 'Nachweise als Punkte laden und prüfen', 21, bold=True)
    text(p, 1195, 555, 325, 55, 'Danach · Unit 12', 19, MUTED, True)
    text(p, 1195, 616, 325, 142, 'Lage zu Schutzgebieten untersuchen', 20, MUTED)

    p = slide('Drei Leitfragen für Unit 11', 'Orientierung · Vom Fund zur Karte',
              'Die drei Leitfragen verbinden Beobachtung, Auswahl und Speicherung.', overview)
    steps(p, [('Was stellt ein Punkt auf der Karte dar?', ''),
              ('Welche Nachweise eignen sich für unsere Karte?', ''),
              ('Wie entsteht aus einer CSV-Datei ein geprüfter Punktlayer?', '')], y=276, gap=164)

    p = slide('Was Sie am Ende können', 'Lernziele · Unser Weg durch die Sitzung',
              'Am Ende liegen ein geprüfter Punktlayer und ein Protokoll mit Herkunft, Entscheidung und Aussage vor.', overview)
    steps(p, [('Einen Nachweis lesen', 'Sie unterscheiden die Position von den Angaben zur Beobachtung.'),
              ('Punkte laden und auswählen', 'Sie prüfen Koordinaten und Lage in QGIS. Sie begründen anhand der Ortsunsicherheit, welche Meldungen Sie übernehmen.'),
              ('Das Ergebnis sichern und deuten', 'Sie rechnen die Geometrien um, speichern die Auswahl und prüfen sie erneut. Sie halten Quelle, Lizenz, Auswahl und Kartenaussage fest.')], y=222, gap=157)
    band(p, 'Ihre Ergebnisse im Arbeitsordner · gbif_checked und unit11.txt', size=23)

    p = slide('Zwei Meldungen am selben Ort', 'Punktdaten · Feuersalamander bei Marburg',
              'Auszug aus der Kurstabelle. Die Kennungen bezeichnen verschiedene Records. Eine Prüfung auf Dubletten erfordert weitere Angaben.', points+'\n'+data)
    table(p, ['gbifID', 'Datum', 'Länge in Grad', 'Breite in Grad'], [
        ['5019080611', '09.10.2019', '8.822284', '50.889030'],
        ['5017740591', '06.10.2020', '8.822284', '50.889030']], [340, 330, 380, 380], row_h=84)
    box(p, 124, 548, 42, 42, TEAL, ellipse=True)
    text(p, 197, 524, 1270, 137, 'Zwei Zeilen erzeugen zwei Punktfeatures. Die Geometrien liegen genau übereinander. Datum und Kennung bleiben als Attribute erhalten.', 25)
    band(p, 'Wie viele verschiedene Tiere das waren, bleibt offen.', y=701)
    source(p)

    p = slide('Was steckt in einer Meldung?', 'Global Biodiversity Information Facility · GBIF',
              'GBIF bündelt Nachweise aus vielen Quellen. Ein Occurrence Record kann auch auf einem Sammlungsbeleg beruhen.', data)
    table(p, ['Feld', 'Wert aus der CSV', 'Bedeutung'], [
        ['gbifID', '5012616638', 'Kennung der Meldung'],
        ['species', 'Salamandra salamandra', 'Feuersalamander'],
        ['basisOfRecord', 'HUMAN_OBSERVATION', 'Menschliche Beobachtung'],
        ['eventDate', '2012-04-10T00:00', '10. April 2012']], [355, 542, 533], row_h=83, size=22)
    band(p, 'Ein solcher Nachweis heißt bei GBIF „Occurrence Record“.', y=694, size=24)
    source(p)

    p = slide('Wie genau ist der Fundort bekannt?', 'Ortsunsicherheit · Eintrag 5012616638',
              'Der gemeldete Radius beträgt 25 m. Die Symbolgröße ist frei wählbar. Der Hinweis COORDINATE_ROUNDED verweist auf eine Rundung.', data)
    box(p, 190, 262, 370, 370, PALE, TEAL, ellipse=True)
    line(p, 375, 447, 560, 447, ORANGE, 75)
    box(p, 363, 435, 24, 24, TEAL, ellipse=True)
    text(p, 434, 380, 117, 56, '25 m', 22, ORANGE, True)
    text(p, 112, 642, 600, 46, 'Gemeldete Position und Radius', 18, MUTED)
    card(p, 722, 238, 777, 416, 'Sechs Nachkommastellen',
         '8.817572° Ost und 50.807076° Nord\n\nDer Unsicherheitsradius beträgt 25 m. Auf welcher Seite eines schmalen Weges das Tier saß, bleibt unklar.', size=23)
    band(p, 'Ein größeres Kartensymbol verändert den Unsicherheitsradius nicht.', y=705, size=22)
    source(p)

    p = slide('Der Arbeitsordner aus Unit 10', 'QGIS 3.44.15 · Wiedereinstieg',
              'Das Untersuchungsgebiet ist ein für die Lehre festgelegtes Rechteck von 20 mal 20 km um Marburg.', practice)
    steps(p, [('Neues Projekt im Ordner marburg_geodaten', 'Öffnen Sie QGIS. Stellen Sie unten rechts EPSG:25832 ein. Speichern Sie das neue Projekt als unit11_punktdaten.qgz.'),
              ('Das Untersuchungsgebiet laden', 'Klappen Sie im Browser data_raw/marburg_basis.gpkg auf. Doppelklick auf untersuchungsgebiet, dann Rechtsklick → Auf Layer zoomen.'),
              ('Das Protokoll öffnen', 'Öffnen Sie documentation/unit11.txt im Editor. Dort stehen Quelle, Lizenz und die Felder für Ihre Ergebnisse.')], y=216, gap=163)
    hyperlink(text(p, 100, 738, 1360, 53, 'Zum Marburger Übungspaket und zur Ordnerübersicht', 23, TEAL, True), site+'material/marburg.html')

    p = slide('Wie liest QGIS die Tabelle?', 'CSV · Getrennte Texte',
              'Die Datei neben der CSV mit der Endung .csvt legt Feldtypen fest. Kennungen bleiben Text, Koordinaten und Unsicherheit sind Zahlen.', practice)
    picture(p, media/'qgis-csv-import.svg', 80, 222, 1030, 587)
    card(p, 1131, 244, 395, 521, 'Erste Zeile', 'x ≈ 8,82° Ost\ny ≈ 50,81° Nord\n\nDie CSV enthält Gradwerte. Ihr Geometrie-CRS ist EPSG:4326.', size=21)

    task('A · Laden Sie die Nachweise als Punkte', 'Einzelarbeit · 15 Minuten · QGIS und documentation/unit11.txt',
         [('Öffnen Sie unter „Getrennte Texte“ die Datei', 'data_raw/gbif_feuersalamander_marburg.csv · CSVT daneben lassen. UTF-8, Komma als Feldtrenner, Dezimalpunkt und Feldnamen prüfen.'),
          ('Erzeugen Sie Punkte in EPSG:4326', 'X = decimalLongitude, Y = decimalLatitude. Fügen Sie den Layer über dem Untersuchungsgebiet ein.'),
          ('Prüfen Sie Karte und Tabelle', 'Liegen die Punkte im Rechteck? Ist die Unsicherheit eine Zahl? Notieren Sie in unit11.txt die Zahl aller Zeilen und speichern Sie.')],
         'Eine Person nennt x, y und Zeilenzahl. Alle vergleichen die Lage im Rechteck.',
         'Das Ergebnis ist ein Punktlayer über dem Untersuchungsgebiet und die Zahl der importierten Zeilen im Protokoll.')

    p = slide('A · Die Lage spricht für den Import', 'Auflösung · 79 Tabellenzeilen',
              'Vertauschte Längen- und Breitengrade können gültige Zahlen sein. Die Lagekontrolle deckt die Verwechslung auf.', practice)
    table(p, ['Prüfung', 'Ergebnis', 'Begründung'], [
        ['Erste Position', '8,82° O und 50,81° N', 'passt zu Marburg'],
        ['Vertauschte Felder', '50,81° O und 8,82° N', 'weit außerhalb des Gebiets'],
        ['Zahl der Zeilen', '79 Nachweise', 'alle Meldungen geladen'],
        ['Unsicherheit', '25 oder 250 m', 'als Zahl vergleichbar']], [424, 495, 511], row_h=88, size=21)
    band(p, 'Bei einem Fehler den Textlayer entfernen und die CSV neu laden.', size=22)

    p = slide('Welche Ortsangaben reichen aus?', 'Datenqualität · Auswahl für die Übersichtskarte',
              'Die vereinbarte Grenze ist eine Entscheidung für diese Karte. Fehlende Angaben belegen keine Genauigkeit. Ein Flag ist ein Prüfhinweis.', data)
    for x, radius, label in [(272, 15, '25 m'), (726, 150, '250 m')]:
        box(p, x-radius, 422-radius, 2*radius, 2*radius, PALE, TEAL, ellipse=True)
        box(p, x-6, 416, 12, 12, TEAL, ellipse=True)
        text(p, x-120, 598, 240, 56, label, 24, TEAL, True, 'CENTER')
    card(p, 958, 233, 553, 439, 'Gleicher Maßstab', 'Beim größeren Kreis ist der Radius zehnmal so groß.\n\nFür diese Karte akzeptieren wir über 0 bis einschließlich 100 m.', size=22)
    band(p, 'Das Feld coordinateUncertaintyInMeters gibt den Radius in Metern an.', y=704, size=21)
    source(p)

    task('B · Begründen Sie Ihre Auswahl', 'Einzelarbeit · 10 Minuten · CSV-Layer und documentation/unit11.txt',
         [('Öffnen Sie „Objekte nach Ausdruck wählen“', 'Wählen Sie in der Attributtabelle des CSV-Layers alle Meldungen mit einem positiven Unsicherheitsradius bis einschließlich 100 m.'),
          ('Ersetzen Sie die Auswahl mit diesem Ausdruck', '"coordinateUncertaintyInMeters" > 0 AND\n"coordinateUncertaintyInMeters" <= 100'),
          ('Halten Sie das Ergebnis in unit11.txt fest', 'Notieren Sie beide Anzahlen und begründen Sie die Grenze in einem Satz. Lassen Sie die Auswahl bestehen.')],
         'Eine Person begründet die Regel. Alle prüfen, ob die Summe 79 ergibt.',
         'Der Ausdruck markiert geeignete Objekte. Eine gefilterte Tabellenansicht allein erzeugt keine Auswahl.')

    p = slide('B · 56 übernehmen, 23 ausschließen', 'Auflösung · Die 79 Zeilen der CSV bleiben erhalten',
              'Der Grenzwert 100 ist eingeschlossen. Null und fehlende Werte wären ausgeschlossen. Im Ausschnitt kommen nur 25 und 250 m vor.', practice)
    table(p, ['Radius', 'Anzahl', 'Entscheidung für diese Karte'], [
        ['25 m', '56', 'Die Ortsangabe erfüllt die Regel.'],
        ['250 m', '23', 'Der mögliche Bereich ist zu groß.']], [310, 260, 860])
    text(p, 100, 538, 1390, 140, 'Der Hinweis COORDINATE_ROUNDED im Feld issue bedeutet, dass die Koordinaten gerundet wurden. Prüfen Sie, ob der angegebene Radius für Ihre Frage genügt.', 24)
    band(p, 'Eine fehlende Angabe wäre kein Beleg für eine genaue Position.', size=22)

    p = slide('Was ändert sich beim Export?', 'Koordinatenreferenzsystem · Beispiel derselben Meldung',
              'Die Geometrie wird beim Export transformiert. Die ursprünglichen Koordinatenfelder bleiben Attribute. Ein Wechsel des Projekt-CRS ändert die Datei nicht.', practice+'\n'+data)
    card(p, 85, 237, 680, 413, 'CSV · EPSG:4326', 'Koordinaten in Grad\n\n8.817572° Ost\n50.807076° Nord', size=25)
    card(p, 806, 237, 700, 413, 'GeoPackage · EPSG:25832', 'Geometrie in Metern, gerundet\n\n487 146 m Rechtswert\n5 628 387 m Hochwert', size=25)
    band(p, 'QGIS rechnet die Geometrie um. Der Ort auf der Karte bleibt gleich.', y=698, size=22)
    source(p)

    task('C · Sichern und deuten Sie die Auswahl', 'Einzelarbeit · 15 Minuten · CSV-Layer und documentation/unit11.txt',
         [('Exportieren Sie nur die 56 gewählten Objekte', 'Rechtsklick auf CSV → Exportieren → Gewählte Objekte speichern als …\nGeoPackage · data_output/unit11_results.gpkg · gbif_checked · EPSG:25832'),
          ('Laden Sie gbif_checked erneut aus der Datei', 'CSV ausblenden. Export aus dem Projekt entfernen und im Browser neu laden. Quelle, Lage, CRS und Zeilenzahl prüfen.'),
          ('Vervollständigen Sie unit11.txt', 'Quelle, DOI und Lizenz prüfen, Zeilenzahl eintragen. Belegt eine Lücke, dass dort keine Tiere leben? Begründen Sie. Projekt und Text speichern.')],
         'Zwei Personen zeigen Layer und Satz. Alle prüfen die Begründung.',
         'Bei Problemen steht gbif_checked in ersatz/unit11_results.gpkg bereit. Grund im Protokoll angeben.')

    p = slide('C · Was wurde tatsächlich gespeichert?', 'Auflösung · Kontrolle nach dem erneuten Laden',
              'Die 56 geprüften Nachweise sind der Ausgangspunkt für Unit 12 und nochmals für Unit 13.', practice+'\n'+data)
    steps(p, [('Quelle des Layers', 'data_output/unit11_results.gpkg → gbif_checked. Mit ausgeblendeter CSV bleiben die Punkte im Rechteck.'),
              ('Geometrie und Zahl der Nachweise', 'Die Layereigenschaften zeigen Punktgeometrie in EPSG:25832. Die Tabelle hat 56 Zeilen. Bei 79 Zeilen wurde die ganze CSV exportiert.'),
              ('Herkunft im Protokoll', 'NABU|naturgucker über GBIF · CC BY 4.0 · Abruf vom 08.09.2026. Der DOI 10.15468/uc1apo bezeichnet den Quelldatensatz.')], y=212, gap=161)
    band(p, 'Falls nötig, laden Sie gbif_checked aus ersatz/unit11_results.gpkg.', size=22)

    p = slide('C · Was belegt eine Lücke auf der Karte?', 'Abschlussfrage · Feuersalamander im Raum Marburg',
              'Eigene Darstellung der Auswahl aus dem Kurspaket in EPSG:25832. Die 56 Zeilen liegen an 45 verschiedenen Positionen.', points+'\n'+data)
    plot_points(p, 130, 219, 502)
    card(p, 730, 228, 781, 533, '56 Nachweise an 45 Positionen',
         '„Hier liegt in unserer Auswahl kein Nachweis vor.“\n\nVielleicht hat dort niemand gesucht. Vielleicht entfiel eine Meldung mit 250 m Unsicherheit.\n\nOb dort Tiere leben, bleibt offen.', size=23)
    source(p, credit + ' · eigene Auswahl und Darstellung')

    p = slide('Zwei Tests nach Termin 11', 'ILIAS · Je ein Versuch und höchstens 30 Minuten pro Test',
              'Die Frist folgt der Leistungsseite für den Termin am 13. Januar 2027. Beide Tests werden getrennt bearbeitet.', assignment+'\n'+site+'unit00/unit00-02_Leistungen.html')
    card(p, 85, 230, 684, 431, 'Studienleistung', 'Test Unit 11\n\nZehn JiTT-Fragen zu Unit 11. Die Übungsaufgabe ist unbenotet und ab 50 % bestanden.', size=23)
    card(p, 801, 230, 706, 431, 'Prüfungsleistung', 'Portfolio-Test 3\n\nEr umfasst die Termine 8 bis 11 und zählt zu einem Viertel für das Portfolio.', ORANGE, size=23)
    band(p, 'Beide bis Sonntag, 17. Januar 2027, 23:59 Uhr bearbeiten.', size=24)

    p = slide('Vielen Dank für Ihre Aufmerksamkeit', 'Abschluss',
              'In Unit 12 prüfen wir die Lage der Nachweise zu Schutzgebieten.', overview, kind='closing')
    box(p, 44, 44, 809, 807, 0xF7DEED)
    picture(p, FB19_IMAGE, 915, 350, 640, 640*135/394)
    text(p, 100, 380, 700, 250, 'Vielen Dank für Ihre Aufmerksamkeit', 41, INK)
    text(p, 165, 710, 620, 110, 'Geodaten · Unit 11\nFachbereich 19 · Geographie', 18, INK)


def main():
    global DOC, MASTERS
    with tempfile.TemporaryDirectory(prefix='geomoer-unit11-') as profile:
        pipe = 'geomoer_unit11_' + uuid.uuid4().hex
        proc = subprocess.Popen(['libreoffice', '-env:UserInstallation='+Path(profile).as_uri(),
            '--headless', '--accept=pipe,name='+pipe+';urp;StarOffice.ComponentContext',
            '--norestore', '--nodefault', '--nofirststartwizard'], stdout=subprocess.DEVNULL)
        desktop = None
        try:
            local = uno.getComponentContext()
            resolver = local.ServiceManager.createInstanceWithContext('com.sun.star.bridge.UnoUrlResolver', local)
            for _ in range(100):
                try:
                    ctx = resolver.resolve('uno:pipe,name='+pipe+';urp;StarOffice.ComponentContext')
                    break
                except Exception:
                    if proc.poll() is not None:
                        raise RuntimeError('LibreOffice could not start')
                    time.sleep(.2)
            else:
                raise RuntimeError('LibreOffice connection timed out')
            desktop = ctx.ServiceManager.createInstanceWithContext('com.sun.star.frame.Desktop', ctx)
            legacy = desktop.loadComponentFromURL(FB19.as_uri(), '_blank', 0, (prop('Hidden', True),))
            legacy_export = Path(profile)/'fb19.pptx'
            legacy.storeToURL(legacy_export.as_uri(), (prop('FilterName', 'Impress MS PowerPoint 2007 XML'),))
            legacy.close(True)
            (OUT/'assets').mkdir(exist_ok=True)
            with ZipFile(legacy_export) as archive:
                FB19_IMAGE.write_bytes(archive.read('ppt/media/image2.png'))
            template = Path(profile)/TEMPLATE.name
            shutil.copyfile(TEMPLATE, template)
            DOC = desktop.loadComponentFromURL(template.as_uri(), '_blank', 0, (prop('Hidden', True),))
            base.DOC = DOC
            masters = DOC.getMasterPages()
            MASTERS = {masters.getByIndex(i).Name: masters.getByIndex(i) for i in range(masters.Count)}
            base.MASTERS = MASTERS
            pages = DOC.getDrawPages()
            for i in range(pages.Count - 1, -1, -1):
                if i != 2:
                    pages.remove(pages.getByIndex(i))
            DOC.DocumentProperties.Title = 'Unit 11 – Punktdaten, GBIF und Datenqualität'
            DOC.DocumentProperties.Subject = 'Geodaten · Unit 11 · Präsenzlehre'
            DOC.DocumentProperties.Author = 'GeoMOER'
            build()
            pptx = OUT/'unit11_praesenz.pptx'
            DOC.storeAsURL(pptx.as_uri(), (prop('FilterName', 'Impress MS PowerPoint 2007 XML'), prop('Overwrite', True)))
            DOC.close(True)
            DOC = desktop.loadComponentFromURL(pptx.as_uri(), '_blank', 0, (prop('Hidden', True),))
            base.DOC = DOC
            assert DOC.getDrawPages().Count == len(RECORDS)
            DOC.storeToURL((OUT/'unit11_praesenz.pdf').as_uri(), (prop('FilterName', 'impress_pdf_Export'), prop('Overwrite', True),
                prop('FilterData', (prop('ExportNotesPages', False), prop('ExportHiddenSlides', True), prop('UseTaggedPDF', True)))))
            DOC.close(True)
            shutil.copyfile(OUT/'unit11_praesenz.pdf', ROOT/'assets/pdfs/Geodaten_Slides_Unit11.pdf')
            with (OUT/'moderation.md').open('w') as fp:
                fp.write('# Unit 11 – Erläuterungen und Quellen zu den Folien\n\n')
                for record in RECORDS:
                    fp.write(f"## {record['number']:02d} · {record['title']}\n\n{record['notes']}\n\n")
            print(f'Created {len(RECORDS)} slides: {pptx} and matching PDF', flush=True)
        finally:
            if desktop:
                desktop.terminate()
            try:
                proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                proc.terminate()


if __name__ == '__main__':
    main()
