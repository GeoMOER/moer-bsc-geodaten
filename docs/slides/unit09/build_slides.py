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


def steps(page, items, y=230, gap=150):
    for i, (label, body) in enumerate(items):
        yy = y + i * gap
        badge = str(i + 1)
        if label[:4] in ('A · ', 'B · ', 'C · '):
            badge, label = label[0], label[4:]
        box(page, 85, yy, 62, 62, TEAL, ellipse=True)
        text(page, 85, yy + 8, 62, 48, badge, 26, WHITE, True, 'CENTER')
        text(page, 180, yy, 1290, 55, label, 29, bold=True)
        if body:
            text(page, 180, yy + 62, 1280, 80, body, 24, MUTED)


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

    p = slide('Arbeiten mit Geodaten – Koordinaten und Projektionen', 'Unit 09',
              'Von der Stationsangabe zur Karte. Grundlage sind die fünf Seiten der Unit 09.', overview, kind='title')
    picture(p, FB19_IMAGE, 44, 350, 539, 539*135/394)
    text(p, 625, 285, 850, 300, 'Arbeiten mit Geodaten\n- Koordinaten und Projektionen', 44, WHITE)
    text(p, 625, 614, 840, 70, 'Unit 09', 28, WHITE)
    text(p, 625, 744, 840, 100, 'Fachbereich 19 · Geographie\nPhilipps-Universität Marburg', 19, WHITE)

    p = slide('JiTT zu Unit 08', 'Rückblick und offene Fragen',
              'Die Tabelle greift die drei Nachteinträge des zweiten Temperaturpakets aus der Vorwoche auf. Der Zahlenvergleich liefert −999, das Minimum der gültigen Messungen 22 °C. Die Folie kann durch die tatsächlichen Rückmeldungen zum JiTT ersetzt werden.',
              COURSE + '../unit08/unit08-03_AutomatischeZaehlung.html')
    text(p, 100, 220, 1390, 100, 'Beim Zählen der Tropennächte kam es darauf an, wie der Sensor einen Ausfall meldet. Das waren die drei Einträge für eine Nacht:', 24)
    table(p, ['Nachtwert 1', 'Nachtwert 2', 'Nachtwert 3'], [['22 °C', '−999', '24 °C']],
          [475, 475, 480], y=357, row_h=80, size=26)
    text(p, 100, 560, 1390, 120, '−999 steht für einen Ausfall. Der niedrigste gemessene Wert war deshalb 22 °C. Die Temperatur während des Ausfalls bleibt unbekannt.', 24)
    band(p, 'Welche Fragen aus dem JiTT zu Unit 08 sind noch offen?', size=23)

    p = slide('Was können Sie am Ende dieser Sitzung?', 'Lernziele · Unit 09',
              'Die fünf Aussagen entsprechen den verbindlichen Kernzielen der HTML-Übersicht. Die beiden Arbeitsphasen verbinden sie zu einer Prüfung von Ortsdaten und einer begründeten Entscheidung für die Karte.', overview + '#verbindliche-kernziele')
    goals = [
        'Sie erkennen, wie ein Messwert seinen Raumbezug erhält.',
        'Sie prüfen Koordinaten anhand von Reihenfolge, Einheit, Wertebereich und erwarteter Lage.',
        'Sie erklären, warum eine Karte das Koordinatenreferenzsystem (CRS) der Daten braucht.',
        'Sie unterscheiden Grad- und Meterkoordinaten und erkennen Verzerrungen auf Karten.',
        'Sie entscheiden, wann man ein CRS zuweist und wann man Koordinaten umrechnet.',
    ]
    for i, goal in enumerate(goals):
        y = 221 + i*119
        text(p, 95, y, 85, 68, str(i+1), 27, TEAL, True)
        text(p, 184, y, 1315, 107, goal, 25)

    p = slide('So kommen wir von der Station zur Karte', 'Ablauf · Unit 09',
              'Wiesenweg eröffnet die Sitzung und kehrt in der zweiten Arbeitsphase wieder. Die Klasse prüft zuerst Ortsdaten und erstellt anschließend eine Anleitung für einen konkreten Kartenauftrag.', overview)
    steps(p, [('Am Beispiel Wiesenweg den Raumbezug klären',
               'Wir lesen die Stationsangaben aus Unit 07 und übertragen Breite und Länge ins Gradnetz.'),
              ('Gemeinsam die Datenqualität einer Ortsliste prüfen',
               'Sie erstellen zu zweit ein Prüfprotokoll für fünf Einträge (12 Minuten). Danach vergleichen wir die Befunde.'),
              ('Eine Entfernungsmessung bei Marburg vorbereiten',
               'Nach dem Kartenvergleich schreiben Sie zu zweit eine Anleitung für drei Stationen (15 Minuten). Wir prüfen sie am Ergebnis.')], y=224, gap=193)

    p = slide('Wo wurde der Niederschlag gemessen?', 'Einstieg · Station Wiesenweg aus Unit 07',
              'Die Stellen aus der Methodenbeschreibung sind als Metadaten-Tabelle neu gesetzt. Die Quelle nennt die Koordinaten, die Höhe, 2 952 Stundenwerte für Mai bis August 2026 und den Logger-Ausfallcode. Einzelne Niederschlagshöhen sind dort nicht angegeben.',
              COURSE + '../unit07/unit07-02_Metadaten.html#die-methodenbeschreibung' + '\n' + overview)
    text(p, 95, 217, 1410, 78, 'Aus der Methodenbeschreibung zum fiktiven Niederschlagsprojekt in Unit 07', 22, TEAL, True)
    table(p, ['Station', 'Breite', 'Länge', 'Höhe'], [
        ['Wiesenweg', '50,81° N', '8,77° O', '215 m ü. NN']],
        [385, 335, 330, 380], y=312, row_h=77, size=25)
    text(p, 100, 508, 1400, 112, 'Die Messreihe umfasst 2 952 Stundenwerte vom 1. Mai bis 31. August 2026. Zu jedem dieser Werte gehört derselbe Messort.', 24)
    text(p, 100, 654, 1400, 145, 'Damit sind die Niederschlagsdaten Geodaten. Die Ortsangabe nennt zwei Winkel. Ob sie für einen verlässlichen Punkt auf der Karte reicht, klären wir an diesem Beispiel.', 25, TEAL, True)

    p = slide('Was soll ein Punkt auf der Karte zeigen?', 'Raumbezug · Die Frage bestimmt die Darstellung',
              'Ein Punkt kann einen Messort markieren. An derselben fiktiven Stadt zeigt die Kursabbildung, wie der Raumbezug je nach Frage als Punkt, Fläche oder Rasterzellen dargestellt wird.',
              geodata + '#geodaten-beschreiben-nicht-die-realität-selbst')
    picture(p, illustrations/'stadt-punkt-flaeche-raster.svg', 85, 211, 738, 547)
    text(p, 867, 240, 635, 83, 'Wo steht der Regenmesser?', 27, TEAL, True)
    text(p, 867, 330, 635, 144, 'Ein Punkt markiert den Messort. Eine Niederschlagsmenge an dieser Station gilt zunächst für diesen Ort.', 24)
    text(p, 867, 510, 635, 85, 'Wie weit reicht die Stadt?', 27, TEAL, True)
    text(p, 867, 603, 635, 170, 'Dafür brauchen wir ihren Umriss oder ein Raster, das die Bebauung Zelle für Zelle abbildet.', 24)

    p = slide('Welchen Ort können wir tatsächlich zeigen?', 'Raumbezug · Vier Beispiele aus der Unit',
              'Der Aufnahmeort kann vom Ort des fotografierten Gegenstands abweichen. Eine ungefähre Fundortangabe erlaubt keinen exakten Fundpunkt.', geodata + '#kurze-übung')
    table(p, ['Fall', 'Raumbezug', 'Was lässt sich verorten?'], [
        ['Gemeinde und Einwohnerzahl', 'Ja, über den Gemeindenamen.', 'Mit dem zugehörigen Umriss die Gemeinde.'],
        ['Temperatur und Datum', 'Nein, der Ort fehlt.', 'Erst eine Stationsangabe verortet den Messwert.'],
        ['Foto mit GPS', 'Ja, über die GPS-Koordinaten.', 'Mit bekanntem CRS den Aufnahmeort.'],
        ['Pflanzenfund', 'Ja, „in der Nähe von Marburg“.', 'Die Gegend. Zum Wiederfinden fehlt die genaue Position.']],
        [352, 462, 616], y=212, row_h=93, size=20)
    text(p, 100, 699, 1400, 113, 'Bei Wiesenweg haben wir eine genauere Angabe. Wie liest man aus den beiden Gradwerten die Lage der Station ab?', 25, TEAL, True)

    p = slide('Wie liest man 50,81° N und 8,77° O?', 'Koordinaten · Vom Ort zum Zahlenpaar',
              'Die Breite zählt vom Äquator, die Länge vom Nullmeridian. Der Marburger Beispielpunkt liegt auf der Nordhalbkugel und östlich von Greenwich.', coords + '#das-gradnetz-der-erde')
    picture(p, illustrations/'gradnetz.svg', 85, 231, 795, 414)
    card(p, 912, 210, 603, 223, 'Breite · latitude', 'Vom Äquator nach Norden (+) oder Süden (−), bis 90°.', size=22)
    card(p, 912, 463, 603, 223, 'Länge · longitude', 'Vom Nullmeridian nach Osten (+) oder Westen (−), bis 180°.', ORANGE, size=22)
    band(p, 'Wiesenweg liegt nördlich des Äquators und östlich des Nullmeridians.', size=22)

    p = slide('Warum kann die Reihenfolge den Ort verändern?', 'Koordinaten · Vom Gradnetz zur Tabelle',
              'Auf der Abbildung sind Länge und Breite ausdrücklich als x und y festgelegt. Beide vertauschten Zahlen bleiben gültige Winkel, bezeichnen aber verschiedene Punkte.', coords + '#welche-koordinate-steht-zuerst')
    picture(p, illustrations/'achsenreihenfolge.svg', 85, 209, 565, 574)
    text(p, 697, 220, 800, 81, 'Die Station im Text', 26, TEAL, True)
    text(p, 697, 302, 800, 125, 'Bei 50,81° N und 8,77° O steht die Breite zuerst. N und O kennzeichnen die Achsen.', 24)
    text(p, 697, 450, 800, 80, 'Die Reihenfolge in unserer Tabelle', 26, TEAL, True)
    text(p, 697, 536, 800, 152, 'Die Spalten heißen Länge (x) und Breite (y). Punkt A hat x = 8,77 und y = 50,81. Vertauschen wir beides, landen wir bei B.', 23)
    text(p, 697, 701, 800, 110, 'Beide Paare sind gültig. Nur A liegt bei Marburg.', 23, TEAL, True)

    p = slide('Welche Ortsangaben können wir übernehmen?', 'Aufgabe 1 · Partnerarbeit',
              'Der Arbeitsauftrag verbindet die fünf Fälle der HTML-Fachseite zu einem gemeinsamen Prüfprotokoll. Ein zweistufiges Urteil über Wertebereich und erwartetes Gebiet verhindert, dass formal mögliche Zahlen automatisch akzeptiert werden.', coords + '#2-daten-prüfen')
    text(p, 1100, 151, 406, 55, '12 Minuten', 24, TEAL, True, 'RIGHT')
    text(p, 95, 218, 1410, 93, 'Prüfen Sie zu zweit diese fünf Ortsangaben für eine Deutschlandkarte. Ihr Prüfprotokoll soll beim Import helfen.', 24)
    table(p, ['Nr.', 'Länge (x)', 'Breite (y)'], [
        ['1', '8.77', '50.81'], ['2', '50.81', '8.77'], ['3', '188.40', '50.81'],
        ['4', '8.77', '−50.81'], ['5', '0', '0']], [108, 210, 218], y=350, row_h=64, size=20)
    text(p, 680, 350, 815, 103, 'Notieren Sie pro Zeile Ihr Urteil und den Grund.', 25, TEAL, True)
    text(p, 680, 464, 815, 180, 'Prüfen Sie den gültigen Wertebereich und die erwartete Lage. Vermerken Sie, welche Einträge plausibel sind und was Sie bei auffälligen Zeilen in der Quelle nachsehen würden.', 23)
    text(p, 680, 652, 815, 145, 'Schließen Sie mit einer Prüfregel, die auch einen Achsentausch entdeckt.', 23, bold=True)
    text(p, 90, 749, 557, 91, 'Grenzen: −180° bis +180° (x), −90° bis +90° (y).\nDeutschland: etwa 5–16° O und 47–55° N.', 17)

    p = slide('Welcher Wert passt nicht zur erwarteten Lage?', 'Auflösung zu Aufgabe 1 · Prüfprotokoll',
              '0/0 ist ein echter Ort. Ob ein Platzhalter oder ein Erfassungsfehler vorliegt, folgt nicht aus dem Zahlenpaar. Analog zu Unit 05 sollen Verdachtsfälle zuerst dokumentiert werden.', coords + '#2-daten-prüfen')
    table(p, ['Zeile', 'Länge / Breite', 'Befund für die Deutschlandliste'], [
        ['1', '8.77 / 50.81', 'Für Deutschland plausibel. Für den Import vormerken.'],
        ['2', '50.81 / 8.77', 'Außerhalb Deutschlands. Spaltenfolge in der Quelle prüfen.'],
        ['3', '188.40 / 50.81', 'Länge über 180°. Den Originalwert nachsehen.'],
        ['4', '8.77 / −50.81', 'Südhalbkugel. Das Vorzeichen mit der Quelle abgleichen.'],
        ['5', '0 / 0', 'Golf von Guinea. Dokumentation auf Fehlwertcode prüfen.']],
        [135, 320, 975], y=209, row_h=79, size=21)
    band(p, 'Erst die Wertebereiche prüfen, dann die Lage mit dem Zielgebiet vergleichen.', size=21)

    p = slide('Ein Ort kann zwei verschiedene Zahlenpaare haben', 'Bezugssysteme · Grad und Meter',
              'Der Marburger Referenzpunkt ist ein eigenständiges, auf der Fachseite dokumentiertes Beispiel. Seine Meterkoordinaten sind auf ganze Meter gerundet. Das Quell-CRS der Station Wiesenweg lässt sich daraus nicht ableiten.', systems + '#dieselbe-position-andere-zahlen')
    text(p, 100, 220, 1400, 137, 'Ein Koordinatenreferenzsystem (CRS) legt fest, wo Zahlen auf der Erde liegen. Für diesen Marburger Referenzpunkt ist das Ausgangssystem dokumentiert.', 25)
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
              'Der Code identifiziert die Definition des CRS. Der Zweck entscheidet über die Eignung. Web Mercator verwendet ebenfalls Meter, verzerrt für regionale Messaufgaben aber stärker als das hier geeignete UTM-System.',
              systems + '#epsg-codes')
    table(p, ['Kennung', 'Name und Einheit', 'Wofür im Kurs?'], [
        ['EPSG:4326', 'WGS 84\nGrad', 'GPS-Positionen weltweit als Länge und Breite austauschen.'],
        ['EPSG:25832', 'ETRS89 / UTM Zone 32N\nMeter', 'Strecken im Raum Marburg mit geringer Verzerrung messen.'],
        ['EPSG:3857', 'WGS 84 / Pseudo-Mercator\nMeter', 'Webkarten aus Kartenkacheln anzeigen.']],
        [277, 546, 607], y=217, row_h=112, size=22)
    band(p, 'Zwei Systeme haben Meter als Einheit. Weshalb passt Zone 32N zu Marburg?', size=21)

    p = slide('Weshalb liegt Marburg in UTM-Zone 32N?', 'CRS auswählen · Ein regionales Metergitter',
              'UTM steht für Universal Transverse Mercator. Für Marburg gelten die regulären Längengradgrenzen dieser Zone. Das N steht hier für die Nordhalbkugel. ETRS89 benennt den geodätischen Bezug.',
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
    text(p, 110, 648, 1380, 142, '8,77° O liegt zwischen 6° und 12° O, also in Zone 32. Marburg liegt auf der Nordhalbkugel (N). Das regionale Kursgitter heißt ETRS89 / UTM Zone 32N (EPSG:25832).', 24)

    p = slide('Zuweisen und Transformieren am selben Punkt', 'Mit einem bekannten Quell-CRS arbeiten',
              'Für diesen Vergleichspunkt belegt die Datenquelle WGS 84 und die Reihenfolge Länge, Breite. Die Datei enthält anfangs nur die Zahlen. Meterwerte sind auf ganze Meter gerundet.',
              systems + '#crs-zuweisen-oder-daten-transformieren')
    text(p, 100, 215, 1400, 100, 'In der Datei des Referenzpunkts fehlt das CRS. Das Datenblatt nennt WGS 84 in Grad und die Reihenfolge Länge, Breite.', 24)
    table(p, ['Vorgang', 'Koordinaten', 'Was passiert?'], [
        ['WGS 84 zuweisen', '8.77 / 50.81\n(Grad)', 'Die Zahlen bleiben. WGS 84 gibt ihnen den Raumbezug.'],
        ['Nach EPSG:25832 transformieren', '483 795 / 5 628 722\n(Meter, gerundet)', 'Die Software berechnet neue Werte für denselben Ort.']],
        [390, 422, 618], y=354, row_h=122, size=22)
    band(p, 'Quell-CRS erkennen, Ziel-CRS für die Aufgabe wählen.', size=20)

    p = slide('Welche Stationsabstände lassen sich bestimmen?', 'Aufgabe 2 · Partnerarbeit',
              'Cappel und Marbach mit WGS 84 stammen aus der Stationstabelle und der Abbildung zur relativen Lage in Unit 09. Wiesenwegs Lage stammt aus Unit 07. Die falsche Kennung beim Testexport überträgt den Fehlerfall der CRS-Seite auf Cappel.',
              geodata + '#absolute-und-relative-lage' + '\n' + overview + '\n' + systems + '#crs-zuweisen-oder-daten-transformieren')
    text(p, 1100, 151, 406, 55, '15 Minuten', 24, TEAL, True, 'RIGHT')
    text(p, 95, 215, 1410, 80, 'Ein Kartenteam möchte die Luftlinien zwischen diesen drei Stationen bei Marburg messen.', 23)
    table(p, ['Station', 'Länge (O)', 'Breite (N)', 'CRS laut Quelle'], [
        ['Cappel', '8,77°', '50,78°', 'WGS 84 (EPSG:4326)'],
        ['Marbach', '8,73°', '50,82°', 'WGS 84 (EPSG:4326)'],
        ['Wiesenweg', '8,77°', '50,81°', 'keine Angabe']],
        [325, 280, 280, 545], y=312, row_h=62, size=21)
    text(p, 95, 582, 1410, 100, 'Ein erster Export für Cappel zeigt 8,77 m Ost und 50,78 m Nord in UTM 32N (EPSG:25832). Das Team bittet um eine Arbeitsanweisung.', 23)
    text(p, 95, 673, 1410, 158, 'Schreiben Sie zu zweit eine begründete Anleitung: Welche Strecke kann das Team messen, wie korrigiert es den Export, und was muss es für die übrigen Strecken erfragen? Sie brauchen keine Entfernungen auszurechnen.', 21, TEAL, True)

    p = slide('Von Cappel nach Marbach sind es rund 5 km', 'Auflösung zu Aufgabe 2 · Die belegte Strecke',
              'Kontrollrechnung aus den gerundeten Gradangaben der HTML-Tabelle, mit PROJ von EPSG:4326 nach EPSG:25832 in der Eingabereihenfolge Länge, Breite. Cappel (483 784,8 / 5 625 385,7 m), Marbach (480 981,0 / 5 629 843,3 m). Die ebene Strecke beträgt rund 5,27 km. Die Anzeige bleibt der groben Eingabegenauigkeit angemessen.',
              geodata + '#absolute-und-relative-lage' + '\n' + systems + '#crs-zuweisen-oder-daten-transformieren')
    picture(p, illustrations/'wetterstationen-lage.svg', 85, 231, 617, 617*378/640)
    text(p, 90, 617, 605, 174, 'Aus den gerundeten Kurskoordinaten ergibt sich eine Luftlinie von rund 5 km nach Nordwesten.', 24, TEAL, True)
    text(p, 752, 231, 747, 92, 'Was ist beim Export passiert?', 26, TEAL, True)
    text(p, 752, 329, 747, 144, '8,77 und 50,78 wurden als Meter beschriftet. Beim Umrechnen hätten sich die Zahlen geändert.', 24)
    text(p, 752, 486, 747, 280, 'Von den Originalwerten ausgehen. Für beide Stationen ist WGS 84 belegt. Fehlt die Kennung in der Datei, EPSG:4326 zuweisen. Dann nach EPSG:25832 transformieren und im regionalen Metergitter messen.', 23)

    p = slide('Was antworten wir zu Wiesenweg?', 'Auflösung zu Aufgabe 2 · Die beiden offenen Strecken',
              'Die zwei möglichen Strecken von Wiesenweg nach Cappel oder Marbach bleiben ohne dokumentiertes Quell-CRS offen. Die fehlende Information kann der Stationsbetreiber liefern.', overview)
    text(p, 100, 228, 1400, 140, '„Wir kennen die Breite und die Länge von Wiesenweg in Grad. In welchem Koordinatenreferenzsystem haben Sie die Station erfasst?“', 29, TEAL, True)
    text(p, 100, 427, 1400, 144, 'Diese Rückfrage geht an den Stationsbetreiber. Bis zur Antwort bleiben die Strecken Wiesenweg–Cappel und Wiesenweg–Marbach offen.', 25)
    text(p, 100, 617, 1400, 159, 'Sobald das Quell-CRS belegt ist, lässt sich auch Wiesenweg ins regionale Metergitter umrechnen. Alle drei Punkte können dann gemeinsam auf die Karte.', 25)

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
    link = text(p, 99, 759, 690, 61, 'Zur Übungsaufgabe auf der Kursseite', 19, TEAL, True)
    hyperlink(link, assignment)

    p = slide('Wie schreibt man 50° 48′ 36″ N in Dezimalgrad?', 'Anhang · Freiwillige Vertiefung',
              'In Unit 03 wurden Koordinaten als Text zerlegt. Hier geht es um die Bedeutung der Teile. Für Süd und West erhält der gesamte Betrag ein negatives Vorzeichen.', coords + '#dezimalgrad-und-grad-minuten-sekunden')
    picture(p, illustrations/'grad-minuten-sekunden.svg', 85, 235, 695, 695*431/640)
    text(p, 825, 229, 680, 125, 'Ein Grad hat 60 Bogenminuten, eine Bogenminute 60 Bogensekunden.', 24)
    text(p, 825, 384, 680, 81, '50° 48′ 36″ N', 30, TEAL, True)
    text(p, 825, 473, 680, 131, '50 + 48/60 + 36/3600\n= 50 + 0,8 + 0,01 = 50,81° N', 25)
    text(p, 825, 625, 680, 161, 'Die Schreibweise ändert sich. Der Winkel bleibt gleich. Für West oder Süd bekommt der Betrag in einer Zahlenspalte ein Minuszeichen.', 22)

    p = slide('Wo finde ich die Beispiele wieder?', 'Anhang · Material zur Sitzung',
              'Die fünf HTML-Seiten enthalten den vollständigen Lernweg, die Abbildungen und den Hinweis zur Nachbereitung. Die fachlichen Grafiken stammen aus dem Kursmaterial. Gestaltung und Bild auf Titel und Abschluss stammen aus den Marburger Vorlagen.',
              overview + '\n' + geodata + '\n' + coords + '\n' + systems + '\n' + assignment)
    links = [('Station Wiesenweg und Lernziele', overview),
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
