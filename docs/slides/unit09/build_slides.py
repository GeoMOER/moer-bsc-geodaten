#!/usr/bin/python3
"""Build the Unit 09 classroom deck with LibreOffice UNO (no downloads).

Run with /usr/bin/python3, which provides the distro's python3-uno package.
Text, tables and diagrams remain editable PowerPoint shapes.
"""
from pathlib import Path
from shutil import copyfile
import math
import subprocess
import tempfile
import time
import uuid
from xml.etree import ElementTree
from zipfile import ZipFile
import uno
from com.sun.star.awt import Point, Size
from com.sun.star.beans import PropertyValue

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[1]
W, H = 33867, 19050
SCALE = W / 1600
INK, TEAL, ORANGE = 0x000000, 0x004899, 0xA32123
BG, WHITE, PALE, GRID = 0xFFFFFF, 0xFFFFFF, 0xEAF5F7, 0xA6D9E2
MUTED = 0x414141
FONT = 'Noto Sans'
TEMPLATE = ROOT/'slides/Vorlagen/präs_ms02_powerpoint_de.pptx'
FB19 = ROOT/'slides/Vorlagen/fb19-praesentationsvorlage_16-9-format.pot'
FB19_IMAGE = OUT/'assets/fb19-marburg-europa.png'
COURSE = 'https://geomoer.github.io/moer-bsc-geodaten/unit09/'
RECORDS = []


def prop(name, value):
    return PropertyValue(Name=name, Value=value)


def enum(kind, value):
    return uno.Enum('com.sun.star.' + kind, value)


def box(page, x, y, w, h, fill=WHITE, stroke=None, ellipse=False):
    sh = DOC.createInstance('com.sun.star.drawing.' + ('EllipseShape' if ellipse else 'RectangleShape'))
    page.add(sh)
    sh.Position = Point(round(x * SCALE), round(y * SCALE))
    sh.Size = Size(round(w * SCALE), round(h * SCALE))
    sh.FillStyle = enum('drawing.FillStyle', 'NONE' if fill is None else 'SOLID')
    if fill is not None:
        sh.FillColor = fill
    sh.LineStyle = enum('drawing.LineStyle', 'NONE' if stroke is None else 'SOLID')
    if stroke is not None:
        sh.LineColor = stroke
        sh.LineWidth = 45
    return sh


def text(page, x, y, w, h, value, size=25, color=INK, bold=False, align='LEFT'):
    sh = DOC.createInstance('com.sun.star.drawing.TextShape')
    page.add(sh)
    sh.Position = Point(round(x * SCALE), round(y * SCALE))
    sh.Size = Size(round(w * SCALE), round(h * SCALE))
    sh.TextAutoGrowHeight = False
    sh.TextAutoGrowWidth = False
    sh.TextLeftDistance = sh.TextRightDistance = 0
    sh.TextUpperDistance = sh.TextLowerDistance = 0
    sh.TextVerticalAdjust = enum('drawing.TextVerticalAdjust', 'TOP')
    sh.String = value
    cur = sh.Text.createTextCursor()
    cur.gotoStart(False)
    cur.gotoEnd(True)
    cur.CharFontName = FONT
    cur.CharHeight = float(size) * 0.94
    cur.CharColor = color
    cur.CharWeight = 150.0 if bold else 100.0
    cur.ParaAdjust = enum('style.ParagraphAdjust', align)
    cur.ParaTopMargin = cur.ParaBottomMargin = 0
    return sh


def poly(page, points, color=TEAL, fill=None, width=45, closed=False):
    sh = DOC.createInstance('com.sun.star.drawing.' + ('PolyPolygonShape' if closed else 'PolyLineShape'))
    page.add(sh)
    sh.PolyPolygon = (tuple(Point(round(x * SCALE), round(y * SCALE)) for x, y in points),)
    sh.LineStyle = enum('drawing.LineStyle', 'SOLID')
    sh.LineColor = color
    sh.LineWidth = width
    sh.FillStyle = enum('drawing.FillStyle', 'NONE' if fill is None else 'SOLID')
    if fill is not None:
        sh.FillColor = fill
    return sh


def line(page, x1, y1, x2, y2, color=GRID, width=45):
    return poly(page, [(x1, y1), (x2, y2)], color, width=width)


def hyperlink(shape, url):
    field=DOC.createInstance('com.sun.star.text.TextField.URL')
    field.URL=url
    field.Representation=shape.String
    cur=shape.Text.createTextCursor()
    cur.gotoStart(False);cur.gotoEnd(True)
    shape.Text.insertTextContent(cur,field,True)


def picture(page, path, x, y, w, h):
    sh=DOC.createInstance('com.sun.star.drawing.GraphicObjectShape')
    page.add(sh)
    sh.Position=Point(round(x*SCALE),round(y*SCALE))
    sh.Size=Size(round(w*SCALE),round(h*SCALE))
    sh.GraphicURL=path.as_uri()
    return sh


def relabel_svg(path, workdir, labels):
    """Keep the HTML figure and give its slide copy the appropriate angle notation."""
    svg = path.read_text(encoding="utf-8")
    for original, replacement in labels.items():
        svg = svg.replace(original, replacement)
    target = workdir / path.name
    target.write_text(svg, encoding="utf-8")
    return target


def slide(title, section, notes, source='', kind='content'):
    n = len(RECORDS) + 1
    pages = DOC.getDrawPages()
    page = pages.getByIndex(0) if n == 1 else pages.insertNewByIndex(n - 1)
    for i in range(page.Count-1,-1,-1):
        sh=page.getByIndex(i)
        page.remove(sh)
    page.setMasterPage(MASTERS[{'title':'Titelfolie','closing':'Kontakt'}.get(kind,'Titel und Inhalt')])
    page.IsFooterVisible=False
    page.IsPageNumberVisible=False
    page.IsDateTimeVisible=False
    page.Width, page.Height = W, H
    page.Name = f'{n:02d} {title}'
    if kind == 'content':
        text(page, 100, 48, 1400, 114, title, 34, bold=True)
        text(page, 100, 173, 1400, 30, section.upper(), 12, TEAL, True)
        text(page, 100, 852, 1100, 30, 'Universität Marburg | Fachbereich 19 · Geographie | Geodaten · Unit 09', 10, MUTED)
        text(page,1512,850,42,25,str(n),10,INK,False,'CENTER')
    note_text = notes
    if source:
        note_text += '\n\nQuellen / Anschluss an die HTML-Lernumgebung:\n' + source
    np = page.getNotesPage()
    for i in range(np.Count):
        sh = np.getByIndex(i)
        if sh.ShapeType == 'com.sun.star.presentation.NotesShape':
            sh.String = note_text
    RECORDS.append(dict(number=n, title=title, notes=note_text))
    return page


def band(page, value, y=724, fill=PALE, size=25):
    box(page, 85, y, 1430, 78, fill)
    text(page, 110, y + 14, 1380, 58, value, size, TEAL, True)


def card(page, x, y, w, h, label, body, color=TEAL, size=25):
    box(page, x, y, w, h, WHITE)
    box(page, x, y, 7, h, color)
    text(page, x + 27, y + 24, w - 54, 85, label, 27, color, True)
    body_top = 100 if h <= 230 else 124
    text(page, x + 27, y + body_top, w - 54, h - body_top - 18, body, size)


def table(page, headers, rows, widths, y=235, row_h=86, size=24, colors=None):
    x0 = 85
    for r, values in enumerate([headers] + rows):
        x = x0
        for j, (value, width) in enumerate(zip(values, widths)):
            fill = TEAL if r == 0 else (WHITE if r % 2 else PALE)
            box(page, x, y + r * row_h, width - 3, row_h - 3, fill)
            color = WHITE if r == 0 else (colors.get(r - 1, INK) if colors else INK)
            text(page, x + 18, y + r * row_h + 12, width - 36, row_h - 13,
                 value, size, color, r == 0)
            x += width


def globe(page, cx, cy, radius):
    box(page, cx-radius, cy-radius, 2*radius, 2*radius, PALE, INK, ellipse=True)
    for lat in [-60, -30, 0, 30, 60]:
        phi = math.radians(lat)
        xx = radius * math.cos(phi)
        yy = cy - radius * math.sin(phi)
        line(page, cx-xx, yy, cx+xx, yy, TEAL if lat == 0 else GRID, 60 if lat == 0 else 25)
    for lon in [-60, -30, 0, 30, 60]:
        pts = [(cx + radius*math.cos(math.radians(a))*math.sin(math.radians(lon)),
                cy-radius*math.sin(math.radians(a))) for a in range(-90,91,3)]
        poly(page, pts, TEAL if lon == 0 else GRID, width=60 if lon == 0 else 25)


def comparison_maps(workdir):
    """Reuse the course's projected outlines without the explanatory captions."""
    src = ROOT / 'assets/images/unit09/projektionsvergleich.svg'
    svg = ElementTree.parse(src)
    root = svg.getroot()
    root.set('viewBox', '0 100 1000 255')
    root.set('width', '1000')
    root.set('height', '255')
    svg_ns = '{http://www.w3.org/2000/svg}'
    for group in root.iter():
        for label in group.findall(svg_ns + 'text'):
            group.remove(label)
    root.find(svg_ns + 'desc').text = 'Gleiche geodätische Referenzflächen bei 0° und 70° Nord in zwei Projektionen.'
    ElementTree.register_namespace('', 'http://www.w3.org/2000/svg')
    target = workdir / 'projektionsvergleich-aufgabe.svg'
    svg.write(target, encoding='utf-8', xml_declaration=True)
    return target


def show_comparison(page, maps):
    text(page, 105, 212, 680, 50, 'A · World Mercator', 25, TEAL, True, 'CENTER')
    text(page, 815, 212, 680, 50, 'B · Equal Earth', 25, TEAL, True, 'CENTER')
    picture(page, maps, 155, 267, 1290, 329)
    text(page, 100, 602, 1400, 44,
         'Rot bei 70° N, orange am Äquator. Beide Gebiete haben auf der Erde 1 000 km Radius.',
         20, MUTED, align='CENTER')


def build(workdir):
    overview = COURSE + 'unit09-00_overview.html'
    geodata = COURSE + 'unit09-01_geodaten.html'
    coords = COURSE + 'unit09-02_koordinaten.html'
    systems = COURSE + 'unit09-03_projektionen.html'
    assignment = COURSE + 'unit09-04_assignment.html'
    illustrations = ROOT / 'assets/images/unit09'
    map_files = ROOT / 'slides/unit09/assets'
    natural_earth = 'https://www.naturalearthdata.com/downloads/'
    osm_map = 'https://www.openstreetmap.org/?mlat=50.814287&mlon=8.772181#map=17/50.814287/8.772181'
    osm_license = 'https://www.openstreetmap.org/copyright'
    crs_search = 'https://epsg.io/'
    arcgis = 'https://doc.esri.com/de/arcgis-pro/latest/help/mapping/properties/'
    projections = arcgis + 'list-of-supported-map-projections.html'
    utm_source = 'https://epsg.io/25832'
    web_mercator_source = 'https://epsg.io/3857'
    utm_distortion = arcgis + 'transverse-mercator.html'
    mercator_distortion = arcgis + 'mercator.html#web-mercator-koordinatensystem'
    questions = (
        'Was sind Geodaten?',
        'Wie werden Orte durch Koordinaten beschrieben?',
        'Warum gibt es unterschiedliche Koordinatensysteme und Kartenprojektionen?',
    )

    p = slide('Arbeiten mit Geodaten – Koordinaten und Projektionen', 'Unit 09',
              'Von der Stationsangabe zur Karte. Grundlage sind die fünf Seiten der Unit 09.', overview, kind='title')
    picture(p, FB19_IMAGE, 44, 350, 539, 539*135/394)
    text(p, 625, 285, 850, 300, 'Arbeiten mit Geodaten\n- Koordinaten und Projektionen', 44, WHITE)
    text(p, 625, 614, 840, 70, 'Unit 09', 28, WHITE)
    text(p, 625, 744, 840, 100, 'Fachbereich 19 · Geographie\nPhilipps-Universität Marburg', 19, WHITE)

    test = 'https://ilias.uni-marburg.de/goto.php/tst/4905728'
    p = slide('JiTT zu Unit 08', 'Ergebnisse und Auswahl',
              'Die Statistik basiert auf 45 abgeschlossenen Einzelversuchen am 8. Dezember 2026. Jede Frage zählt maximal einen Punkt zur Testsumme von zehn Punkten. Die Tabelle skaliert den Mittelwert je Frage auf zehn mögliche Fragepunkte. Für den Rückblick gilt strikt weniger als 80 Prozent des erreichbaren Punktwerts.', test)
    for x, value, label in [(100, '45', 'Abgeschlossene Versuche'), (610, '9,37 von 10', 'Mittlere Punktzahl'), (1090, '8:01 min', 'Mittlere Bearbeitungsdauer')]:
        text(p, x, 207, 475, 46, value, 24, TEAL, True)
        text(p, x, 254, 475, 38, label, 15, MUTED)
    table(p, ['Frage', 'Ø von 10 Punkten (skaliert)'], [
        ['Q11 · Reihenfolge der Warnregeln', '6,67'],
        ['Q05 · Skript und seine Arbeitsschritte', '9,33'],
        ['Q09 · Fehlwert markieren und Position erhalten', '9,33'],
        ['Q16 · Git, GitHub und GitLab', '9,33'],
        ['Q08 · Kontrollen nach dem Bereinigen', '9,56'],
        ['Q02 · Wann lohnt sich Automatisierung?', '9,70'],
        ['Q01 · Aussagen zur Automatisierung', '9,78'],
        ['Q04 · Rohdaten unverändert lassen', '10,00'],
        ['Q07 · Wintertemperaturen plausibel prüfen', '10,00'],
        ['Q15 · Nutzen von Versionskontrolle', '10,00'],
    ], [950, 475], y=307, row_h=45, size=17, colors={0: ORANGE})

    q11 = (
        'Trifft nichts davon zu? → „keine Warnung“',
        'Waren gestern und heute Tropennächte? → „Warnstufe 1“',
        'Fehlt einer der letzten drei Werte? → „unbekannt“',
        'Waren alle drei letzten Nächte Tropennächte? → „Warnstufe 2“',
    )
    p = slide('U08-Q11', 'Anordnungsfrage · JiTT zu Unit 08',
              'Wortlaut und Ausgangsreihenfolge aus der ILIAS-Vorschau des Semesterkurstests. Die Reihenfolge entscheidet, welche Warnstufe bei mehreren gleichzeitig erfüllten Bedingungen gilt.', test)
    text(p, 100, 224, 1400, 190,
         'Eine Warnung wird in vier Prüfungen entschieden. Der Computer geht sie von oben nach unten durch und nimmt die erste, die zutrifft; danach prüft er nicht weiter. Bringen Sie die Prüfungen in die richtige Reihenfolge, damit jede Lage das passende Ergebnis bekommt.', 24)
    for index, option in enumerate(q11):
        y = 432 + index * 88
        box(p, 100, y, 1400, 75, PALE, GRID)
        text(p, 131, y + 15, 1340, 52, option, 25)

    p = slide('Musterlösung zu U08-Q11', 'JiTT zu Unit 08 · Reihenfolge der Warnregeln',
              'Im JiTT erhielten 30 der 45 Versuche für diese Reihenfolge den vollen Punkt. Bei drei Tropennächten sind beide Warnbedingungen erfüllt. Die strengere Bedingung muss deshalb zuerst geprüft werden.', test)
    for index, item in enumerate((q11[2], q11[3], q11[1], q11[0])):
        y = 215 + index * 95
        box(p, 100, y, 1400, 73, PALE)
        text(p, 125, y + 13, 61, 50, str(index + 1), 25, TEAL, True)
        text(p, 190, y + 13, 1270, 50, item, 25)
    text(p, 101, 613, 1385, 170,
         'Fehlt ein Wert, bleibt die Warnstufe unbekannt. Drei Tropennächte erfüllen auch die Bedingung für Stufe 1. Darum steht Stufe 2 vor Stufe 1. „Keine Warnung“ greift erst, wenn keine der vorherigen Regeln zutrifft.', 26)

    p = slide('Wo stehen wir heute im Kurs?', 'Kursfahrplan · Raumdaten',
              'Im farbig hervorgehobenen Kursblock liegt diese Sitzung vor der praktischen Arbeit mit QGIS.', overview)
    picture(p, illustrations/'Overview_Unit09.png', 85, 215, 1040, 1040*9/16)
    box(p, 1167, 265, 8, 213, ORANGE)
    text(p, 1195, 264, 325, 60, 'Heute · Unit 09', 24, ORANGE, True)
    text(p, 1195, 330, 325, 149, 'Eigenschaften von Raumdaten und Projektionen', 20, bold=True)
    text(p, 1195, 555, 325, 55, 'Danach · Unit 10', 19, MUTED, True)
    text(p, 1195, 616, 325, 109, 'Einstieg in QGIS', 20, MUTED)

    p = slide('Drei Leitfragen für Unit 09', 'Orientierung · Eigenschaften von Raumdaten und Projektionen',
              'Die drei Leitfragen stammen aus der HTML-Übersicht. Sie führen von der Temperaturmessung über die Stationskoordinaten zur Wahl einer Karte. Am Ende kommen alle drei Fragen am Beispiel Firmaneiplatz wieder zusammen.', overview + '#in-dieser-lerneinheit-')
    for i, (question, y) in enumerate(zip(questions, (240, 418, 596)), start=1):
        box(p, 85, y, 1430, 139, PALE)
        text(p, 119, y + 34, 69, 63, str(i), 30, TEAL, True)
        text(p, 225, y + 28, 1245, 103, question, 28, bold=True)

    p = slide('Was können Sie am Ende dieser Sitzung?', 'Lernziele und Ablauf · Unit 09',
              'Die fünf Lernziele stammen aus der HTML-Übersicht. Den Weg vom Stationsbeispiel über das Prüfprotokoll zur Wahl eines geeigneten Koordinatensystems für die Entfernungsmessung ankündigen.', overview + '#verbindliche-kernziele')
    goals = [
        'Sie erklären, wie eine Temperaturmessung ihren Raumbezug erhält.',
        'Sie prüfen Koordinaten auf Reihenfolge, Einheit, Wertebereich und Lage.',
        'Sie erklären den Zweck eines Koordinatenreferenzsystems (CRS).',
        'Sie unterscheiden Grad und Meter und erkennen Flächenverzerrungen.',
        'Sie entscheiden: CRS zuweisen oder Koordinaten umrechnen?',
    ]
    for i, goal in enumerate(goals):
        y = 221 + i*82
        text(p, 95, y, 80, 65, str(i+1), 25, TEAL, True)
        text(p, 170, y, 1340, 77, goal, 23)
    text(p, 95, 664, 275, 49, 'Unser Weg', 22, TEAL, True)
    text(p, 95, 731, 1410, 88, 'Firmaneiplatz → Ortsliste prüfen (12 Min.) → Zwei CRS beurteilen (10 Min.) → Firmaneiplatz', 21)

    station_lat, station_lon = '50° 48′ 51,43″', '8° 46′ 19,85″'
    station_lat_dd, station_lon_dd = 50.814287, 8.772181
    p = slide('Wo wurde die Temperatur gemessen?', 'Leitfrage 1 · ' + questions[0],
              'Breite und Länge aus Unit 03 gehören zum Firmaneiplatz. Das Stationsverzeichnis des Marburger Sensorprojekts belegt WGS 84 und die Stationshöhe. Die gezeigten Winkel sind auf Hundertstel-Bogensekunden angegeben.',
              COURSE + '../unit03/unit03-02_Textbearbeitung.html' + '\n' + overview)
    text(p, 95, 217, 1410, 78, 'Firmaneiplatz · Aus dem Marburger Sensorprojekt der Units 03–06', 22, TEAL, True)
    table(p, ['Station', 'Breite', 'Länge', 'Höhe'], [
        ['Firmaneiplatz', f'{station_lat} N', f'{station_lon} O', '187 m ü. NN']],
        [385, 365, 365, 315], y=312, row_h=77, size=23)
    text(p, 100, 510, 1400, 115, 'In Unit 03 haben Sie die Breitenangabe in ihre Teile zerlegt. ° steht für Grad, ′ für Bogenminuten und ″ für Bogensekunden.', 24)
    text(p, 100, 658, 1400, 145, 'Breite und Länge verorten die Station. Das Stationsverzeichnis nennt dafür WGS 84 als Bezugssystem. Welche Messwerte gehören zu diesem Ort?', 24, TEAL, True)

    p = slide('Temperaturdaten mit Koordinaten', 'Leitfrage 1 · Vom Messwert zum Messort',
              'Die vier Zeitstempel und Temperaturen stammen aus Firmaneiplatz_Temperatur_20260916_v1.csv. Die Koordinaten stammen aus dem Eintrag Nr. 24 in Stationen_Koordinaten_20261113_v1.csv. Die Uhrzeit ist wie in der Rohdatei angegeben.', overview)
    text(p, 100, 220, 1400, 60, 'Station Firmaneiplatz · Vier Zeilen aus der Temperaturreihe', 22, TEAL, True)
    station_coordinates = f'{station_lat} N · {station_lon} O'
    table(p, ['Zeitpunkt', 'Temperatur (°C)', 'Stationskoordinaten (WGS 84)'], [
        ['09.07.2026 · 02:00', '23,65', station_coordinates],
        ['10.07.2026 · 02:00', '22,98', station_coordinates],
        ['11.07.2026 · 02:00', '24,57', station_coordinates],
        ['12.07.2026 · 02:00', '25,43', station_coordinates]],
        [375, 365, 690], y=300, row_h=78, size=21)
    band(p, 'Der Stationsname verbindet jede Messung mit demselben Ort. So wird die Temperaturreihe zu Geodaten.', size=19)

    p = slide('Wo liegt die Station Firmaneiplatz?', 'Leitfrage 1 · Vom Messort zum Kartenpunkt',
              'Blau markiert den dokumentierten Standort. Für die angezeigten Winkel wird auf 0,01 Bogensekunden gerundet, also auf jeder Achse bis zu 0,005 Bogensekunden nach beiden Seiten. Auf dem WGS-84-Ellipsoid ist der resultierende Bereich bei Marburg rund 19,6 cm Ost–West und 30,9 cm Nord–Süd groß. Der blaue Punkt im Ausschnitt markiert den Wert aus dem Stationsverzeichnis. Dieser liegt rund 3,1 cm östlich und 9,9 cm nördlich der Mitte der gerundeten Angabe. Die Erfassungsgenauigkeit des dokumentierten Standorts ist offen.',
              overview + '\n' + osm_map + '\n' + osm_license)
    map_x, map_y, map_w = 85, 206, 1002
    map_h = map_w * 1013 / 1722
    picture(p, map_files/'firmaneiplatz-openstreetmap.png', map_x, map_y, map_w, map_h)

    def mercator_y(latitude):
        return math.asinh(math.tan(math.radians(latitude)))

    top, bottom = mercator_y(50.817), mercator_y(50.8025)

    def map_point(lon, lat):
        return (map_x + map_w*(lon - 8.751)/(8.790 - 8.751),
                map_y + map_h*(top - mercator_y(lat))/(top - bottom))

    x, y = map_point(station_lon_dd, station_lat_dd)
    box(p, x - 13, y - 13, 26, 26, TEAL, WHITE, ellipse=True)
    text(p, 1121, 216, 410, 49, '●  Firmaneiplatz', 22, TEAL, True)
    text(p, 1121, 266, 412, 50, 'Deutschhausstraße 10', 19)
    text(p, 1121, 327, 412, 92, f'{station_lat} N\n{station_lon} O', 20)
    box(p, 1112, 426, 409, 330, PALE)
    text(p, 1130, 438, 386, 43, 'Rundungsbereich', 17, TEAL, True)
    text(p, 1130, 480, 383, 46, 'Auf 0,01″ gerundet · vergrößert', 16)

    # The 0.01 arcsecond cell at Marburg is 19.6 by 30.9 cm in WGS 84.
    cell_x, cell_y, cell_w, cell_h = 1174, 540, 91, 143
    box(p, cell_x, cell_y, cell_w, cell_h, WHITE, TEAL)
    dot_x = cell_x + cell_w * (0.5 + 3.1 / 19.6)
    dot_y = cell_y + cell_h * (0.5 - 9.9 / 30.9)
    box(p, dot_x - 8, dot_y - 8, 16, 16, TEAL, ellipse=True)
    line(p, 1286, cell_y, 1286, cell_y + cell_h, MUTED)
    for tick in (cell_y, cell_y + cell_h):
        line(p, 1280, tick, 1292, tick, MUTED)
    text(p, 1301, 574, 207, 82, 'ca. 31 cm\nNord–Süd', 16)
    line(p, cell_x, 694, cell_x + cell_w, 694, MUTED)
    for tick in (cell_x, cell_x + cell_w):
        line(p, tick, 688, tick, 700, MUTED)
    text(p, 1128, 707, 248, 41, 'ca. 20 cm Ost–West', 15)
    text(p, 1121, 770, 402, 74, 'Wie genau die Station eingemessen wurde, ist offen.', 15, MUTED)
    credit = text(p, 86, 793, 965, 42, '© OpenStreetMap-Mitwirkende · Kartendaten unter ODbL', 15, MUTED)
    hyperlink(credit, osm_license)
    map_link = text(p, 871, 793, 216, 42, 'Onlinekarte', 15, TEAL, True, 'RIGHT')
    hyperlink(map_link, osm_map)

    p = slide('Was soll ein Punkt auf der Karte zeigen?', 'Raumbezug · Die Frage bestimmt die Darstellung',
              'Ein Punkt kann einen Messort markieren. An derselben fiktiven Stadt zeigt die Kursabbildung, wie der Raumbezug je nach Frage als Punkt, Fläche oder Rasterzellen dargestellt wird.',
              geodata + '#geodaten-beschreiben-nicht-die-realität-selbst')
    picture(p, illustrations/'stadt-punkt-flaeche-raster.svg', 85, 211, 738, 547)
    text(p, 867, 232, 635, 80, 'Wo liegt die Stadt?', 27, TEAL, True)
    text(p, 867, 320, 635, 155, 'Auf einer Deutschlandkarte genügt ein Punkt für Marburg. Er zeigt die Lage. Auch der Temperatursensor lässt sich so verorten.', 23)
    text(p, 867, 507, 635, 85, 'Wie weit reicht die Bebauung?', 24, TEAL, True)
    text(p, 867, 598, 635, 194, 'Für die Ausdehnung brauchen wir mehr Detail: den Umriss oder ein Raster. Am Stadtrand sieht man, wie die Zellen die Grenze vereinfachen.', 22)

    p = slide('Welchen Ort können wir tatsächlich zeigen?', 'Raumbezug · Vier Beispiele aus der Unit',
              'Der Aufnahmeort kann vom Ort des fotografierten Gegenstands abweichen. Eine ungefähre Fundortangabe erlaubt keinen exakten Fundpunkt.', geodata + '#kurze-übung')
    table(p, ['Fall', 'Raumbezug', 'Was lässt sich verorten?'], [
        ['Gemeinde und Einwohnerzahl', 'Ja, über den Gemeindenamen.', 'Mit dem zugehörigen Umriss die Gemeinde.'],
        ['Temperatur und Datum', 'Nein, der Ort fehlt.', 'Erst eine Stationsangabe verortet den Messwert.'],
        ['Foto mit GPS', 'Ja, über die GPS-Koordinaten.', 'Mit bekanntem CRS den Aufnahmeort.'],
        ['Pflanzenfund', 'Ja, „in der Nähe von Marburg“.', 'Die Gegend. Zum Wiederfinden fehlt die genaue Position.']],
        [352, 462, 616], y=212, row_h=93, size=20)
    text(p, 100, 699, 1400, 113, 'Für den Firmaneiplatz haben wir eine genauere Angabe. Wie liest man aus den beiden Gradwerten die Lage der Station ab?', 25, TEAL, True)

    p = slide('Wie liest man Breite und Länge?', 'Leitfrage 2 · ' + questions[1],
              'Die Breite zählt vom Äquator, die Länge vom Nullmeridian. Die schematische Skizze zeigt den Firmaneiplatz auf der Nordhalbkugel und östlich von Greenwich. Die Beschriftung übernimmt beide Winkel aus der Stationskarte.', coords + '#das-gradnetz-der-erde')
    gradnetz = relabel_svg(illustrations/'gradnetz.svg', workdir, {
        'Marburg (ungefähr)': 'Firmaneiplatz',
        'einen Punkt für Marburg': 'einen Punkt für den Firmaneiplatz',
        '50,81° N': f'{station_lat} N', '8,77° E': f'{station_lon} O',
    })
    picture(p, gradnetz, 85, 231, 795, 414)
    card(p, 912, 210, 603, 223, 'Breite · latitude', 'Vom Äquator nach Norden (N) oder Süden (S), bis 90°.', size=22)
    card(p, 912, 463, 603, 223, 'Länge · longitude', 'Vom Nullmeridian nach Osten (O) oder Westen (W), bis 180°.', ORANGE, size=22)
    band(p, 'Der Firmaneiplatz liegt nördlich des Äquators und östlich des Nullmeridians.', size=22)

    p = slide('Warum kann die Reihenfolge den Ort verändern?', 'Koordinaten · Vom Gradnetz zur Tabelle',
              'Punkt A zeigt den Firmaneiplatz. Punkt B entsteht, wenn die Breite in x und die Länge in y eingetragen wird. Beide Winkel liegen weiterhin im zulässigen Bereich.', coords + '#welche-koordinate-steht-zuerst')
    axes = relabel_svg(illustrations/'achsenreihenfolge.svg', workdir, {
        '8,77 Grad Ost': f'{station_lon} Ost', '8,77 Grad Nord': f'{station_lon} Nord',
        '50,81 Grad Ost': f'{station_lat} Ost', '50,81 Grad Nord': f'{station_lat} Nord',
        '8,77': station_lon, '50,81': station_lat, 'bei Marburg': 'Firmaneiplatz',
    })
    picture(p, axes, 85, 209, 565, 574)
    text(p, 697, 220, 800, 81, 'Die Stationsangabe für den Firmaneiplatz', 24, TEAL, True)
    text(p, 697, 302, 800, 125, f'Bei {station_lat} N und {station_lon} O steht die Breite zuerst. N und O kennzeichnen die Achsen.', 23)
    text(p, 697, 450, 800, 80, 'Die Reihenfolge in unserer Tabelle', 26, TEAL, True)
    text(p, 697, 536, 800, 152, f'Die Spalten heißen Länge (x) und Breite (y). Bei A ist x = {station_lon} und y = {station_lat}. Vertauschen wir beides, landen wir bei B.', 22)
    text(p, 697, 711, 800, 100, 'Beide Winkelpaare sind gültig und führen zu verschiedenen Orten.', 21, TEAL, True)

    p = slide('Wo liegen A und B auf einer Karte?', 'Zwei Karten · dieselben Zahlen in anderer Reihenfolge',
              'Die roten Punkte zeigen beide Paare als Länge und Breite in WGS 84. A liegt am Firmaneiplatz in Marburg, B vor der Küste Somalias. Beide Ausschnitte haben dieselbe Breite und einen Maßstabsbalken.', coords + '#welche-koordinate-steht-zuerst' + '\n' + natural_earth)
    text(p, 85, 220, 695, 65, f'A   {station_lon} O · {station_lat} N', 21, TEAL, True)
    text(p, 820, 220, 695, 65, f'B   {station_lat} O · {station_lon} N', 21, TEAL, True)
    picture(p, map_files/'koordinaten-a.png', 85, 277, 694, 694*4.65/7.1)
    picture(p, map_files/'koordinaten-b.png', 820, 277, 694, 694*4.65/7.1)
    text(p, 85, 752, 695, 48, 'Firmaneiplatz in Marburg', 21, TEAL, True)
    text(p, 820, 752, 695, 48, 'Im Indischen Ozean vor Somalia', 21, TEAL, True)
    text(p, 85, 806, 1430, 32, 'Beispielpunkte in WGS 84  ·  Kartendaten: Natural Earth', 13, MUTED)

    p = slide('Wie wird aus Grad, Minuten und Sekunden Dezimalgrad?', 'Koordinaten · Vom Messort zur Datentabelle',
              'Die Winkel aus Unit 03 sind auf Hundertstel-Bogensekunden gerundet. In Dezimalgrad stimmen beide auf fünf Dezimalstellen mit den dokumentierten WGS-84-Werten überein. Der Wechsel der Schreibweise erhält den Winkel. Wie sich eine gröbere Rundung auswirkt, zeigt die nächste Folie.',
              COURSE + '../unit03/unit03-02_Textbearbeitung.html#textfunktionen-anwenden--schritt-für-schritt' + '\n' + coords + '#dezimalgrad-und-grad-minuten-sekunden')
    text(p, 100, 221, 1400, 75, 'Firmaneiplatz · Breite aus Unit 03', 22, TEAL, True)
    table(p, ['Grad', 'Bogenminuten', 'Bogensekunden'], [
        ['50°', '48′', '51,43″'],
        ['50 ganze Grad', '48 von 60 pro Grad', '51,43 von 3 600 pro Grad']],
        [385, 495, 550], y=298, row_h=64, size=22)
    text(p, 100, 505, 1400, 60, 'Breite    50 + 48/60 + 51,43/3 600 ≈ 50,81429° N', 25, TEAL, True)
    text(p, 100, 563, 1400, 60, 'Länge      8 + 46/60 + 19,85/3 600 ≈ 8,77218° O', 25, TEAL, True)
    text(p, 100, 650, 1410, 61, 'In einer Zahlenspalte sind Werte für N und O positiv und für S und W negativ.', 21)
    band(p, 'Dezimalgrad ist eine andere Schreibweise für denselben Winkel.', size=21)

    p = slide('Wie groß ist der Rundungsbereich?', 'Dezimalgrad · Rundung auf zwei Nachkommastellen',
              'Blau markiert den dokumentierten Stationspunkt A. Rot markiert den aus gerundeten Koordinaten kartierten Punkt. Je Achse kann der Ausgangswert um bis zu 0,005 Grad vom gerundeten Wert abweichen. Die Grenzen liegen bei 50,805° bis 50,815° N und 8,765° bis 8,775° O. Der Abstand der beiden Punkte beträgt nach der WGS-84-Geodäte 501 m. Das Rechteck beschreibt die Rundung der Zahlenangabe. Die Erfassungsgenauigkeit der Station ist offen.',
              overview + '\n' + osm_map + '\n' + osm_license)
    picture(p, map_files/'firmaneiplatz-openstreetmap.png', map_x, map_y, map_w, map_h)
    rounded_lon, rounded_lat = round(station_lon_dd, 2), round(station_lat_dd, 2)
    half_step = 0.005
    boundary = [map_point(rounded_lon + dx, rounded_lat + dy) for dx, dy in (
        (-half_step, -half_step), (half_step, -half_step), (half_step, half_step),
        (-half_step, half_step), (-half_step, -half_step))]
    poly(p, boundary, WHITE, width=190)
    poly(p, boundary, ORANGE, width=100)
    for lon, lat, tint in [(station_lon_dd, station_lat_dd, TEAL), (rounded_lon, rounded_lat, ORANGE)]:
        x, y = map_point(lon, lat)
        box(p, x - 13, y - 13, 26, 26, tint, WHITE, ellipse=True)
    text(p, 1121, 216, 410, 59, '●  Firmaneiplatz (A)', 22, TEAL, True)
    text(p, 1121, 277, 413, 97, '50,814287° N\n8,772181° O', 21)
    text(p, 1121, 385, 409, 52, '●  Gerundeter Punkt', 21, ORANGE, True)
    text(p, 1121, 437, 411, 58, '50,81° N · 8,77° O', 21)
    text(p, 1121, 505, 408, 120, 'Alle Wertepaare im roten Rechteck ergeben gerundet dieses Zahlenpaar.', 17)
    text(p, 1121, 636, 405, 96, 'Ca. 1,11 km Nord–Süd\nCa. 0,70 km Ost–West', 19)
    text(p, 1121, 755, 408, 67, 'Abstand der Punkte rund 500 m', 18, TEAL, True)
    credit = text(p, 86, 793, 965, 42, '© OpenStreetMap-Mitwirkende · Kartendaten unter ODbL', 15, MUTED)
    hyperlink(credit, osm_license)

    p = slide('Welche Einträge liegen in Deutschland?', 'Aufgabe 1 · Zu zweit · 12 Minuten · Papier und Stift',
              'Zeigen Sie kurz die leere Zieltabelle auf der Folgefolie und kehren Sie für die Bearbeitung zu den Ausgangsdaten und Prüfkriterien zurück. Deutschland wird hier zur Plausibilitätsprüfung als grober Koordinatenrahmen behandelt. Im Plenum die Befunde zu Zeile 2 und 3 gegenüberstellen und anschließend alle fünf Entscheidungen mit der Auflösung abgleichen.', coords + '#2-daten-prüfen')
    table(p, ['Nr.', 'Länge x', 'Breite y'], [
        ['1', '8,77°', '50,81°'], ['2', '50,81°', '8,77°'], ['3', '188,40°', '50,81°'],
        ['4', '8,77°', '−50,81°'], ['5', '0°', '0°']], [101, 193, 205], y=226, row_h=64, size=20)
    text(p, 85, 628, 510, 49, 'Das brauchen Sie', 20, TEAL, True)
    text(p, 85, 682, 520, 149, 'Die Werte stehen in Dezimalgrad.\nx (Länge): −180° bis +180°\ny (Breite): −90° bis +90°\nDeutschland grob: 5–16° O, 47–55° N', 16)
    text(p, 630, 220, 890, 60, 'Erstellen Sie ein Protokoll mit fünf Zeilen.', 22, TEAL, True)
    text(p, 630, 306, 890, 140, 'Prüfen Sie zuerst beide Winkel. Vergleichen Sie gültige Paare mit dem Rahmen für Deutschland. Bei einem ungültigen Winkel bleibt die Lage unbestimmbar.', 20)
    text(p, 630, 456, 890, 155, 'Merken Sie plausible Einträge vor. Stellen Sie die übrigen zurück und notieren Sie je eine Angabe, die Sie in der Quelle prüfen würden.', 21)
    text(p, 630, 650, 890, 160, 'Im Plenum erklärt ein Paar Zeile 2, ein zweites Zeile 3. Danach gleichen alle ihr Protokoll mit der Lösung ab.', 21, TEAL, True)

    protocol_columns = ['Nr.', 'Winkel gültig?', 'In Deutschland?', 'Entscheidung', 'In der Quelle prüfen']
    protocol_widths = [90, 285, 320, 278, 457]
    p = slide('Vorlage für Ihr Prüfprotokoll', 'Aufgabe 1 · Zieltabelle',
              'Die Tabelle zeigt das erwartete Format. Zeigen Sie die Vorlage vor der Arbeitszeit und gehen Sie für die Bearbeitung zur Folie mit den Daten und Kriterien zurück.',
              coords + '#2-daten-prüfen')
    table(p, protocol_columns, [], protocol_widths, y=225, row_h=80, size=19)
    for row in range(5):
        x = 85
        for width in protocol_widths:
            box(p, x, 305 + row*80, width - 3, 80, WHITE, GRID)
            x += width

    p = slide('Warum stellen wir vier Zeilen zurück?', 'Auflösung zu Aufgabe 1 · Vergleichen Sie Ihr Prüfprotokoll',
              'In Zeile 3 überschreitet die Länge von 188,40° die Grenze von 180°. Erst der Vergleich mit der erwarteten Lage macht die Zeilen 2, 4 und 5 auffällig. Mögliche Ursachen sind vertauschte Spalten, ein falsches Vorzeichen oder ein Platzhalter. 0°/0° bezeichnet einen realen Ort im Golf von Guinea. Ob dieses Paar hier einen fehlenden Wert kennzeichnet, klärt die Dokumentation der Quelle.', coords + '#2-daten-prüfen')
    table(p, protocol_columns, [
        ['1', 'Ja', 'Plausibel', 'Vormerken', '—'],
        ['2', 'Ja', 'Nein', 'Zurückstellen', 'Spalten vertauscht?'],
        ['3', 'Nein', 'Unbestimmbar', 'Zurückstellen', 'Länge falsch übertragen?'],
        ['4', 'Ja', 'Nein', 'Zurückstellen', 'Vorzeichen falsch?'],
        ['5', 'Ja', 'Nein', 'Zurückstellen', 'Steht 0/0 für einen Fehlwert?']],
        protocol_widths, y=212, row_h=78, size=19)
    box(p, 85, 698, 1430, 127, PALE)
    text(p, 110, 708, 1380, 51, 'Erst die Winkelgrenzen prüfen, dann die Lage im erwarteten Gebiet.', 22, TEAL, True)
    text(p, 110, 766, 1380, 47, 'Klären Sie Spaltenfolge, Vorzeichen und mögliche Fehlwertcodes vor jeder Korrektur an der Quelle.', 18)

    p = slide('Ein Ort kann zwei verschiedene Zahlenpaare haben', 'Leitfrage 3 · ' + questions[2],
              'Der Marburger Referenzpunkt ist ein eigenständiges, auf der Fachseite dokumentiertes Beispiel. Seine Meterkoordinaten sind auf ganze Meter gerundet. Der Referenzpunkt entspricht dem auf zwei Nachkommastellen gerundeten Paar. Der dokumentierte Stationspunkt liegt rund 500 m entfernt.', systems + '#dieselbe-position-andere-zahlen')
    text(p, 100, 220, 1400, 137, 'Ein Koordinatenreferenzsystem (CRS) legt fest, wo Zahlen auf der Erde liegen. Hier betrachten wir den gerundeten Kartenpunkt bei Marburg in zwei Bezugssystemen.', 25)
    table(p, ['Bezugssystem', 'Koordinaten desselben Punkts'], [
        ['WGS 84 · geographisch', '8,77° östliche Länge und 50,81° nördliche Breite'],
        ['ETRS89 / UTM 32N · projiziert', '483 795 m Ost und 5 628 722 m Nord (gerundet)']],
        [570, 860], y=372, row_h=95, size=22)
    text(p, 100, 690, 1390, 120, 'Oben beschreiben Winkel die Lage auf der Erde. Unten lesen wir dieselbe Lage in einem ebenen Gitter in Metern ab. Wie entsteht dieses Gitter?', 23, TEAL, True)

    p = slide('Wie wird aus der Erdoberfläche ein ebenes Gitter?', 'Kartenprojektionen',
              'Eine Projektion bildet das gekrümmte Erdmodell auf eine Ebene ab. Beim Stauchen oder Dehnen einer Orangenschale wird anschaulich, warum nicht alle geometrischen Eigenschaften überall zugleich erhalten bleiben.', systems + '#die-erde-ist-nicht-flach')
    globe(p, 294, 390, 142)
    text(p, 85, 562, 430, 66, 'Erdmodell', 24, TEAL, True, 'CENTER')
    text(p, 488, 300, 555, 77, 'Kartenprojektion', 29, bold=True, align='CENTER')
    line(p, 590, 434, 962, 434, TEAL, 95)
    poly(p, [(937, 412), (968, 434), (937, 456)], TEAL, width=95)
    box(p, 1095, 283, 335, 220, PALE, TEAL)
    for i in range(1, 4):
        line(p, 1095+i*335/4, 283, 1095+i*335/4, 503, GRID)
        line(p, 1095, 283+i*220/4, 1430, 283+i*220/4, GRID)
    text(p, 1045, 562, 440, 66, 'Ebene Karte', 24, TEAL, True, 'CENTER')
    text(p, 100, 663, 1400, 140, 'Eine Kartenprojektion überträgt Orte vom Erdmodell in die Ebene. Wie bei einer flach ausgebreiteten Orangenschale entstehen dabei Verzerrungen. Was geschieht mit der Größe von Flächen?', 24)

    maps = comparison_maps(workdir)
    p = slide('Welche Weltkarte bewahrt die Größenverhältnisse?', 'Kartenprojektionen · Dieselben Gebiete auf zwei Weltkarten',
              'World Mercator vergrößert hohe Breiten stärker. Equal Earth erhält Flächenverhältnisse und verändert die Form. Der Vergleich der Referenzflächen ist innerhalb derselben Karte zu lesen.',
              systems + '#3-projektionen-vergleichen')
    show_comparison(p, maps)
    text(p, 105, 656, 674, 170, 'A · Die nördliche Fläche erscheint viel größer als die am Äquator. Wer so Länder vergleicht, überschätzt ihre Größe in hohen Breiten.', 21)
    text(p, 822, 656, 678, 170, 'B · Beide Flächen behalten ihr Größenverhältnis. Ihre Umrisse verändern sich. Die Projektion heißt deshalb flächentreu.', 21, TEAL, True)

    p = slide('Wie Projektionen den Flächeneindruck verändern', 'Kartenbeispiel · Afrika und Grönland',
              'Vergleichen Sie innerhalb jeder Karte die blaue und die ockerfarbene Fläche. In World Mercator nehmen Grönland und Afrika ähnlich viel Kartenfläche ein. In den Natural-Earth-Daten umfasst Afrika tatsächlich rund 14-mal so viel Fläche. Equal Earth erhält dieses Verhältnis. Leiten Sie zu einer Fragestellung über, für die Entfernungen zählen.', systems + '#3-projektionen-vergleichen' + '\n' + natural_earth)
    picture(p, map_files/'afrika-groenland-projektionen.png', 85, 235, 810, 810*5.25/8)
    text(p, 90, 778, 810, 53, 'Ocker · Afrika   /   Blau · Grönland   /   Natural Earth', 16, MUTED)
    text(p, 931, 237, 578, 66, 'A · World Mercator', 23, TEAL, True)
    text(p, 931, 312, 578, 133, 'Grönland und Afrika erscheinen ähnlich groß. Die Projektion vergrößert Flächen in hohen Breiten stark.', 21)
    text(p, 931, 492, 578, 66, 'B · Equal Earth', 23, TEAL, True)
    text(p, 931, 568, 578, 174, 'Afrika hat rund 14-mal so viel Fläche wie Grönland. Auf der flächentreuen Karte bleibt dieses Verhältnis erhalten.', 21)

    p = slide('Wie messen wir Entfernungen um Marburg?', 'Von der Weltkarte zur regionalen Karte',
              'Die Frage wechselt vom weltweiten Größenvergleich zur regionalen Strecke. Ein Grad Länge umfasst je nach Breite eine andere Strecke. Eine regional geeignete Projektion erlaubt eine ebene Messung in Metern bei kleiner lokaler Verzerrung.',
              systems + '#welches-crs-ist-geeignet')
    globe(p, 320, 427, 179)
    # Highlight the same interval of longitude along two parallels in the sketch.
    for latitude in (0, 60):
        yy = 427 - 179*math.sin(math.radians(latitude))
        dx = 179*math.cos(math.radians(latitude))*math.sin(math.radians(30))
        line(p, 320-dx, yy, 320+dx, yy, ORANGE, 135)
    text(p, 100, 655, 470, 110, 'Rot ist derselbe Längenunterschied am Äquator und bei 60° N.', 20, MUTED, align='CENTER')
    text(p, 642, 241, 837, 82, 'Ein Grad Länge ist keine feste Strecke.', 27, TEAL, True)
    text(p, 642, 340, 837, 137, 'Die Meridiane laufen zu den Polen hin zusammen. Ein Grad Länge ist bei Marburg kürzer als am Äquator.', 25)
    text(p, 642, 511, 837, 242, 'Für eine Strecke zwischen zwei Messorten suchen wir deshalb ein Gitter in Metern, das Entfernungen rund um Marburg nur wenig verzerrt. Woran erkennen wir das passende CRS?', 25)

    p = slide('Ein EPSG-Code benennt das Bezugssystem eindeutig', 'CRS auswählen · Drei Beispiele aus dem Kurs',
              'Der Code identifiziert die Definition des CRS. Der Zweck entscheidet über die Eignung. Eine Karte kann Daten für die Anzeige in ein anderes CRS umrechnen. Die gespeicherten Werte und das CRS der Quelldatei bleiben dabei erhalten.',
              systems + '#epsg-codes')
    table(p, ['Kennung', 'Name und Einheit', 'Wofür im Kurs?'], [
        ['EPSG:4326', 'WGS 84\nGrad', 'GPS-Positionen weltweit als Länge und Breite austauschen.'],
        ['EPSG:25832', 'ETRS89 / UTM Zone 32N\nMeter', 'Strecken im Raum Marburg mit geringer Verzerrung messen.'],
        ['EPSG:3857', 'WGS 84 / Pseudo-Mercator\nMeter', 'Webkarten aus Kartenkacheln anzeigen.']],
        [277, 546, 607], y=217, row_h=112, size=22)
    text(p, 99, 688, 1400, 144, 'Beispiel: Eine Stationsdatei speichert Koordinaten in WGS 84 (Grad). Eine Webkarte kann dieselben Punkte in Web Mercator (Meter) anzeigen.', 22, TEAL, True)

    p = slide('Weshalb liegt Marburg in UTM-Zone 32N?', 'CRS auswählen · Ein regionales Metergitter',
              'UTM steht für Universal Transverse Mercator. Für Marburg gelten die regulären Längengradgrenzen dieser Zone. Das N steht hier für die Nordhalbkugel. ETRS89 benennt den geodätischen Bezug. Bei gleichem Nordwert sind zwei Punkte mit den Ostwerten 483 795 und 483 895 genau 100 m im Gitter voneinander entfernt. Die Strecke auf der Erdoberfläche kann aufgrund der Projektionsverzerrung geringfügig abweichen.',
              systems + '#utm')
    text(p, 100, 210, 1400, 93, 'UTM teilt die Erde in Zonen. Jede Zone hat ein eigenes Gitter, damit die Verzerrung in ihrem Gebiet klein bleibt.', 24)
    for x, label, tint in [(160, 'Zone 31', WHITE), (590, 'Zone 32', PALE), (1020, 'Zone 33', WHITE)]:
        box(p, x, 342, 430, 208, tint, GRID)
        text(p, x+20, 360, 390, 65, label, 28, TEAL, True, 'CENTER')
    for x, label in [(160, '0°'), (590, '6° O'), (1020, '12° O'), (1450, '18° O')]:
        text(p, x-70, 574, 140, 55, label, 23, MUTED, align='CENTER')
    mx = 590 + (8.77-6)/6*430
    box(p, mx-10, 438, 20, 20, ORANGE, ellipse=True)
    text(p, 608, 475, 390, 52, 'Marburg · 8,77° O', 22, ORANGE, True, 'CENTER')
    text(p, 110, 632, 1380, 86, 'Marburg liegt mit 8,77° O in Zone 32 und auf der Nordhalbkugel (N).\nDas regionale Kursgitter heißt ETRS89 / UTM Zone 32N (EPSG:25832).', 21)
    box(p, 85, 727, 1430, 97, PALE)
    text(p, 110, 735, 1380, 43, 'Eine Koordinateneinheit im UTM-Gitter entspricht einem Meter.', 21, TEAL, True)
    text(p, 110, 778, 1380, 42, 'Bei gleichem Nordwert liegen die Ostwerte 483 795 und 483 895 im Gitter 100 m auseinander.', 18)

    p = slide('Entfernungen messen – welches System passt?', 'Aufgabe 2 · Einzelarbeit · 10 Minuten',
              'Die Stationen Firmaneiplatz und Neuhöfe stammen aus dem Marburger Sensorprojekt (Nr. 24 und 41). Verglichen wird die gerade Strecke in der Kartenebene. Jede Person wählt selbst zwei Koordinatensysteme und prüft anhand der ArcGIS-Übersicht, wie die jeweilige Projektion Strecken bei Marburg verzerrt. UTM verwendet die transversale Mercator-Projektion. EPSG.io bietet bei Bedarf weitere Angaben zu Einsatzgebiet und Einheit. Fehlen Angaben zur Verzerrung am Messort, ist ein begründetes offenes Urteil möglich. Vor dem Beispiel auf Folie 29 sammelt die Lehrperson im Plenum die gewählten Systeme, Urteile und Begründungen.',
              projections + '\n' + crs_search + '\n' + osm_license)
    text(p, 95, 213, 1410, 98, 'Wählen Sie selbst zwei Koordinatensysteme. Wie gut eignet sich jedes, um auf der Karte die Luftlinie zwischen den beiden Stationen bei Marburg (50,81° N, 8,77° O) zu messen?', 21)
    overview_x, overview_y, overview_w = 85, 319, 660
    overview_h = overview_w * 936 / 1608
    picture(p, map_files/'marburg-neuhoefe-openstreetmap.png', overview_x, overview_y, overview_w, overview_h)
    overview_top, overview_bottom = mercator_y(50.820), mercator_y(50.788)
    for lon, lat, name, offset in [
        (8.723906, 50.800068, 'Neuhöfe', 6),
        (station_lon_dd, station_lat_dd, 'Firmaneiplatz', -37),
    ]:
        x = overview_x + overview_w * (lon - 8.719) / (8.806 - 8.719)
        y = overview_y + overview_h * (overview_top - mercator_y(lat)) / (overview_top - overview_bottom)
        box(p, x - 11, y - 11, 22, 22, TEAL, WHITE, ellipse=True)
        box(p, x + 17, y + offset, 194, 44, WHITE, GRID)
        text(p, x + 24, y + offset + 5, 180, 39, name, 16, TEAL, True)
    credit = text(p, 85, 709, 665, 41, '© OpenStreetMap-Mitwirkende · Kartendaten unter ODbL', 12, MUTED)
    hyperlink(credit, osm_license)

    hyperlink(text(p, 785, 315, 735, 52, 'ArcGIS · Unterstützte Kartenprojektionen', 20, TEAL, True), projections)
    text(p, 785, 367, 735, 138, 'Prüfen Sie unter „Verzerrung“, wo die Projektion Strecken dehnt oder staucht. Für UTM öffnen Sie „Transversale Mercator-Projektion“.', 18)
    text(p, 785, 508, 735, 98, 'Notieren Sie für jedes System den Namen, Ihr Urteil und eine kurze Begründung.', 19, TEAL, True)
    hyperlink(text(p, 785, 612, 735, 48, 'EPSG.io · Freiwillige Vertiefung', 18, MUTED, True), crs_search)
    text(p, 785, 660, 735, 84, 'Bei Bedarf finden Sie dort Einsatzgebiet („Area of use“) und Einheit („Unit“) des Systems.', 17, MUTED)
    band(p, 'Anschließend diskutieren wir Ihre Ergebnisse im Plenum.', y=754, size=18)

    p = slide('Wie stark weichen die Kartenabstände ab?', 'Beispiel zu Aufgabe 2 · Zwei mögliche Koordinatensysteme',
              'Beide Systeme verwenden Meter und decken Marburg ab. Die transversale Mercator-Projektion der UTM-Zone 32N verzerrt nahe ihrem Mittelmeridian bei 9° O nur wenig. In Web Mercator nimmt die Streckendehnung mit der Entfernung vom Äquator zu. Für den Vergleich wurden beide Stationspositionen aus WGS 84 ins jeweilige CRS transformiert und dort die ebenen Abstände berechnet. Für EPSG:25832 ergeben sich 3 751,01 m, für EPSG:3857 rund 5 929,02 m. Die unabhängige geodätische Berechnung auf dem WGS-84-Ellipsoid ergibt 3 752,50 m. Die Abweichungen betragen rund −0,04 % und +58 %. Bei anderen Systemen dieselben Kriterien auf die gewählte Strecke anwenden.',
              utm_source + '\n' + utm_distortion + '\n' + web_mercator_source + '\n' + mercator_distortion)
    text(p, 95, 217, 1410, 74, 'Firmaneiplatz–Neuhöfe · Luftlinie auf dem Erdellipsoid 3 752,5 m', 23, bold=True)
    bar_x, metre_scale = 545, 0.155
    for y, label, code, url, value, value_label, tint, reason in [
        (315, 'ETRS89 / UTM 32N', 'EPSG:25832', utm_source, 3751.0, '3 751,0 m', TEAL,
         'Geeignet. Marburg liegt nahe der Zonenmitte bei 9° O. Die Strecke ist nur etwa 1,5 m kürzer.'),
        (523, 'Web Mercator', 'EPSG:3857', web_mercator_source, 5929.0, '5 929,0 m', ORANGE,
         'Ungeeignet. Web Mercator dehnt Strecken fern vom Äquator. Hier sind es rund 58 % mehr.'),
    ]:
        text(p, 95, y - 5, 445, 56, label, 22, tint, True)
        hyperlink(text(p, 95, y + 45, 445, 43, code, 16, tint), url)
        box(p, bar_x, y, metre_scale * value, 80, tint)
        text(p, bar_x + metre_scale * value - 240, y + 14, 215, 58, value_label, 22, WHITE, True, 'RIGHT')
        text(p, 95, y + 97, 1415, 94, reason, 20)
    band(p, 'Beide Systeme verwenden Meter. Entscheidend ist die Längenverzerrung am Messort.', y=747, size=18)

    p = slide('Zuweisen und Transformieren am selben Punkt', 'Mit einem bekannten Quell-CRS arbeiten',
              'Das Datenblatt belegt WGS 84 und die Reihenfolge Länge, Breite. Das Zuweisen ergänzt diese CRS-Kennung in der Datei und lässt beide Koordinaten gleich. Die anschließende Transformation nach EPSG:25832 berechnet die UTM-Meterwerte. Rote Punkte markieren in beiden schematischen Gittern dieselbe Lage. Meterwerte sind auf ganze Meter gerundet.',
              systems + '#crs-zuweisen-oder-daten-transformieren')
    text(p, 100, 224, 1395, 91, 'Das Datenblatt belegt WGS 84. Die Beispieldatei enthält das Zahlenpaar, doch die CRS-Angabe fehlt.', 23)
    for x, label in [(85, 'Datei ohne CRS'), (600, 'WGS 84 · EPSG:4326'), (1115, 'UTM 32N · EPSG:25832')]:
        box(p, x, 342, 400, 331, PALE)
        text(p, x + 12, 354, 376, 52, label, 21, TEAL, True, 'CENTER')
    for x, label in [(486, 'Zuweisen'), (1001, 'Transformieren')]:
        text(p, x - 20, 438, 155, 43, label, 12, TEAL, True, 'CENTER')
        line(p, x + 10, 493, x + 102, 493, TEAL, 75)
        poly(p, [(x + 89, 482), (x + 103, 493), (x + 89, 504)], TEAL, width=75)

    box(p, 189, 427, 191, 131, WHITE, GRID)
    text(p, 200, 465, 167, 66, 'x       y', 20, MUTED, True, 'CENTER')
    globe(p, 800, 493, 74)
    lat, lon = math.radians(50.81), math.radians(8.77)
    marker_x = 800 + 74 * math.cos(lat) * math.sin(lon)
    marker_y = 493 - 74 * math.sin(lat)
    box(p, marker_x - 8, marker_y - 8, 16, 16, ORANGE, WHITE, ellipse=True)
    box(p, 1237, 419, 156, 148, WHITE, GRID)
    for i in range(1, 5):
        x = 1237 + i * 156 / 5
        y = 419 + i * 148 / 5
        line(p, x, 419, x, 567, GRID)
        line(p, 1237, y, 1393, y, GRID)
    box(p, 1330, 456, 20, 20, ORANGE, WHITE, ellipse=True)

    for x, value, label in [
        (85, '8,77 / 50,81', 'Zahlen in der Datei'),
        (600, '8,77° O / 50,81° N', 'Dieselben Winkelwerte'),
        (1115, '483 795 / 5 628 722', 'Meter Ost / Nord, gerundet'),
    ]:
        text(p, x + 12, 580, 376, 47, value, 23, bold=True, align='CENTER')
        text(p, x + 12, 628, 376, 43, label, 15, MUTED, align='CENTER')
    band(p, 'Zuweisen ergänzt das belegte CRS. Transformieren ändert die Zahlen für denselben Ort.', size=20)

    p = slide('Was nehmen Sie aus Unit 09 mit?', 'Take-home-Message',
              'Am Firmaneiplatz auf die drei Leitfragen zurückkommen. Der Stationsbezug macht aus der Temperatur eine räumliche Information. Koordinaten sind nutzbar, wenn Reihenfolge, Einheit, Genauigkeit und Quell-CRS geklärt sind. Für weltweite Flächenvergleiche wählen wir eine flächentreue Projektion, für kurze Entfernungen um Marburg ein geeignetes regionales Metergitter.',
              overview + '#in-dieser-lerneinheit-')
    text(p, 105, 235, 1370, 142, 'Verlässliche Karten beginnen mit einer überprüfbaren Ortsangabe.', 35, TEAL, True)
    for y, label, explanation in [
        (407, 'Messwert verorten', 'Ordnen Sie der Messung den richtigen Ort zu.'),
        (522, 'Koordinaten prüfen', 'Klären Sie Reihenfolge, Einheit, Genauigkeit und Quell-CRS.'),
        (637, 'Projektion wählen', 'Wählen Sie je nach Frage eine flächentreue Weltkarte oder ein regionales Metergitter.'),
    ]:
        box(p, 85, y, 1430, 99, PALE)
        text(p, 112, y + 23, 370, 66, label, 23, TEAL, True)
        text(p, 495, y + 23, 995, 69, explanation, 21)

    p = slide('Nachbereitung und Ausblick auf QGIS', 'Abschluss',
              'Die einzige Übungsaufgabe sind die JiTT-Fragen zu Unit 09. In Unit 10 beginnt die praktische Arbeit mit einem QGIS-Projekt für Marburg. Der Anhang dient zum Nachschlagen.',
              assignment + '\n' + COURSE + '../unit10/unit10-00_overview.html', kind='closing')
    box(p, 44, 44, 809, 807, 0xF7DEED)
    text(p, 99, 125, 700, 100, 'Nach der Sitzung', 35, bold=True)
    text(p, 99, 275, 700, 61, 'JiTT zu Unit 09', 25, TEAL, True)
    text(p, 99, 352, 690, 157, 'Beantworten Sie die Fragen im ILIAS-Kurs. Die Frist steht dort. Das ist Ihre einzige Übungsaufgabe.', 23)
    text(p, 99, 536, 700, 61, 'Nächste Sitzung', 25, TEAL, True)
    text(p, 99, 612, 690, 151, 'Im Kartenprogramm QGIS legen wir Gewässer und Geländehöhen für Marburg übereinander.', 23)
    picture(p, FB19_IMAGE, 915, 316, 640, 640*135/394)

    p = slide('Wo finde ich die Beispiele wieder?', 'Anhang · Material zur Sitzung',
              'Die fünf HTML-Seiten enthalten den vollständigen Lernweg, die Abbildungen und den Hinweis zur Nachbereitung. Die fachlichen Grafiken stammen aus dem Kursmaterial. Gestaltung und Bild auf Titel und Abschluss stammen aus den Marburger Vorlagen.',
              overview + '\n' + geodata + '\n' + coords + '\n' + systems + '\n' + assignment)
    links = [('Station Firmaneiplatz und Lernziele', overview),
             ('Raumbezug der vier Beispieldatensätze', geodata + '#kurze-übung'),
             ('Fünf Zahlenpaare prüfen', coords + '#2-daten-prüfen'),
             ('Kartenprojektionen im Bild vergleichen', systems + '#jede-kartenprojektion-verzerrt'),
             ('Ein CRS zuweisen und Koordinaten transformieren', systems + '#crs-zuweisen-oder-daten-transformieren'),
             ('JiTT zu Unit 09', assignment)]
    for i, (label, url) in enumerate(links):
        sh = text(p, 110, 225+i*90, 1380, 70, label, 25, TEAL, True)
        hyperlink(sh, url)

def main():
    global DOC, MASTERS
    with tempfile.TemporaryDirectory(prefix='geomoer-unit09-') as profile:
        pipe='geomoer_unit09_' + uuid.uuid4().hex
        proc=subprocess.Popen(['libreoffice', '-env:UserInstallation='+Path(profile).as_uri(),
            '--headless', '--accept=pipe,name='+pipe+';urp;StarOffice.ComponentContext',
            '--norestore', '--nodefault', '--nofirststartwizard'], stdout=subprocess.DEVNULL)
        desktop = None
        try:
            local=uno.getComponentContext()
            resolver=local.ServiceManager.createInstanceWithContext('com.sun.star.bridge.UnoUrlResolver',local)
            for _ in range(100):
                try:
                    ctx=resolver.resolve('uno:pipe,name='+pipe+';urp;StarOffice.ComponentContext')
                    break
                except Exception:
                    if proc.poll() is not None:
                        raise RuntimeError('LibreOffice could not start')
                    time.sleep(.2)
            else:
                raise RuntimeError('LibreOffice connection timed out')
            desktop=ctx.ServiceManager.createInstanceWithContext('com.sun.star.frame.Desktop',ctx)
            # Start from the supplied template and retain its native slide masters.
            legacy=desktop.loadComponentFromURL(FB19.as_uri(),'_blank',0,(prop('Hidden',True),))
            legacy_export=Path(profile)/'fb19.pptx'
            legacy.storeToURL(legacy_export.as_uri(),(prop('FilterName','Impress MS PowerPoint 2007 XML'),))
            legacy.close(True)
            FB19_IMAGE.parent.mkdir(exist_ok=True)
            with ZipFile(legacy_export) as archive:
                FB19_IMAGE.write_bytes(archive.read('ppt/media/image2.png'))
            DOC=desktop.loadComponentFromURL(TEMPLATE.as_uri(),'_blank',0,(prop('Hidden',True),))
            masters=DOC.getMasterPages()
            MASTERS={masters.getByIndex(i).Name:masters.getByIndex(i) for i in range(masters.Count)}
            pages=DOC.getDrawPages()
            for i in range(pages.Count-1,-1,-1):
                if i != 2:pages.remove(pages.getByIndex(i))
            DOC.DocumentProperties.Title='Unit 09 – Geodaten, Koordinaten und Projektionen'
            DOC.DocumentProperties.Subject='Geodaten · Unit 09 · Präsenzlehre'
            DOC.DocumentProperties.Author='GeoMOER'
            build(Path(profile))
            pptx=OUT / 'unit09_praesenz.pptx'
            DOC.storeAsURL(pptx.as_uri(),(prop('FilterName','Impress MS PowerPoint 2007 XML'),prop('Overwrite',True)))
            DOC.close(True)
            # Render the actual delivered PPTX, not a separate approximation.
            DOC=desktop.loadComponentFromURL(pptx.as_uri(),'_blank',0,(prop('Hidden',True),))
            assert DOC.getDrawPages().Count == len(RECORDS)
            DOC.storeToURL((OUT/'unit09_praesenz.pdf').as_uri(),(prop('FilterName','impress_pdf_Export'),prop('Overwrite',True),
                prop('FilterData',(prop('ExportNotesPages',False),prop('ExportHiddenSlides',True),prop('UseTaggedPDF',True)))))
            DOC.close(True)
            copyfile(OUT/'unit09_praesenz.pdf', ROOT/'assets/pdfs/Geodaten_Slides_Unit09.pdf')
            with (OUT/'moderation.md').open('w') as fp:
                fp.write('# Unit 09 – Erläuterungen und Quellen zu den Folien\n\n')
                for r in RECORDS:
                    fp.write(f"## {r['number']:02d} · {r['title']}\n\n{r['notes']}\n\n")
            print(f'Created {len(RECORDS)} slides: {pptx} and matching PDF',flush=True)
        finally:
            if desktop:
                desktop.terminate()
            try:
                proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                proc.terminate()


if __name__ == '__main__':
    main()
