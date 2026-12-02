#!/usr/bin/python3
"""Build the Unit 09 classroom deck with LibreOffice UNO (no downloads).

Run with /usr/bin/python3, which provides the distro's python3-uno package.
Text, tables and diagrams remain editable PowerPoint shapes.
"""
from pathlib import Path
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
PROJ = 'https://proj.org/en/stable/'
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
            fill = INK if r == 0 else (WHITE if r % 2 else PALE)
            box(page, x, y + r * row_h, width - 3, row_h - 3, fill)
            color = WHITE if r == 0 else (colors.get(r - 1, INK) if colors else INK)
            text(page, x + 18, y + r * row_h + 17, width - 36, row_h - 20,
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
        poly(page, pts, ORANGE if lon == 0 else GRID, width=60 if lon == 0 else 25)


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
         'Oben: 70° N   ·   Unten: Äquator   ·   Beide Referenzflächen: Radius 1 000 km auf der Erde',
         20, MUTED, align='CENTER')


def build(workdir):
    p=slide('Geodaten, Koordinaten und Projektionen', 'Unit 09',
        'Koordinaten erhalten ihre Bedeutung durch dokumentierte Achsen, Einheiten und ein Bezugssystem.',
        'GeoMOER · Universität Marburg, FB19 · Präsentationsvorlagen.', kind='title')
    picture(p,FB19_IMAGE,44,350,539,539*135/394)
    text(p,625,285,850,300,'Geodaten,\nKoordinaten und\nProjektionen',44,WHITE)
    text(p,625,614,840,70,'Unit 09',28,WHITE)
    text(p,625,744,840,100,'Fachbereich 19 · Geographie\nPhilipps-Universität Marburg',19,WHITE)

    p=slide('JiTT · Rückblick auf Unit 08', 'Rückblick',
        'Die Besprechung knüpft an die tatsächlichen Rückmeldungen zu Unit 08 an.')
    placeholder=box(p,100,237,1400,545,PALE,GRID)
    placeholder.Name='JiTT – vollständigen Block ersetzen'
    text(p,180,430,1240,130,'[Hier den vollständigen\nJiTT-Block einfügen]',38,TEAL,False,'CENTER')

    p=slide('Geodaten, Koordinaten und Projektionen', 'Unit 09 · Orientierung',
        'Unit 07 dokumentiert Daten und kennzeichnet Lücken. Unit 08 unterscheidet Eingabe, Verarbeitungsschritte und Ausgabe. Hier wenden wir denselben prüfenden Blick auf Ortsangaben an.',
        COURSE+'unit09-00_overview.html\nBild: assets/images/unit09/hero-unit09.jpg, KI-generierte Kursillustration.')
    graphic=DOC.createInstance('com.sun.star.drawing.GraphicObjectShape')
    p.add(graphic)
    graphic.Position=Point(round(85*SCALE),round(215*SCALE))
    graphic.Size=Size(round(1430*SCALE),round(238.333*SCALE))
    graphic.GraphicURL=(ROOT/'assets/images/unit09/hero-unit09.jpg').as_uri()
    text(p,85,466,1430,25,'Vorhandene KI-generierte Kursillustration',10,MUTED)
    for x,num,title in [(85,'01','Raumbezug erkennen'),(575,'02','Koordinaten prüfen'),(1065,'03','Bezugssystem auswählen')]:
        text(p,x,530,430,65,num,33,TEAL,True)
        text(p,x,607,435,95,title,26,bold=True)
    band(p,'Unit 08: −999 stand für einen Fehlwert. Was bedeuten die Zahlen bei Ortsangaben?',size=21)

    p=slide('Was verrät ein Zahlenpaar?', 'Einstieg · Ohne Beschriftung',
        'Dieselben Zahlen können je nach Reihenfolge, Einheit und Bezugssystem unterschiedliche Positionen beschreiben.',
        COURSE+'unit09-02_koordinaten.html')
    text(p,140,290,1320,170,'50,81 / 8,77',78,TEAL,True,'CENTER')
    text(p,160,509,1280,98,'Könnten Sie damit einen Punkt in eine Karte eintragen?',31,bold=True,align='CENTER')
    band(p,'30 Sekunden allein: Nennen Sie eine Angabe, die Ihnen dafür fehlt.',size=23)

    p=slide('Was wissen wir über die Station Wiesenweg?', 'Auflösung · Dokumentation aus Unit 07',
        'Die Station ist fiktiv. Die Methodenbeschreibung in Unit 07 belegt die Achsen, Winkel und Richtungen. Zur Verwendung in Software fehlt das Quell-CRS. Ein Vorschlag der Software wäre kein Beleg.',
        COURSE+'../unit07/unit07-02_Metadaten.html\n'+COURSE+'unit09-01_geodaten.html')
    text(p,100,217,1400,65,'Fiktives Beispiel aus Unit 07 · Methodenbeschreibung',24,TEAL,True)
    text(p,100,288,1400,90,'Station „Wiesenweg“ · 50,81° N, 8,77° O',37,bold=True)
    text(p,103,389,1395,89,'Die Ortsangabe verbindet die Niederschlagsmessung mit dem Messort. Das ist ihr Raumbezug.',24)
    text(p,103,497,1395,81,'Bekannt sind 50,81° nördliche Breite und 8,77° östliche Länge.',24)
    text(p,103,586,1395,112,'Offen bleibt das Koordinatenreferenzsystem (CRS). Es legt fest, wie die Zahlen auf die Erde bezogen sind.',24)
    band(p,'Wie in der README aus Unit 07: Lücke festhalten und die Quelle prüfen.',size=22)

    p=slide('Wie bilden wir die Wirklichkeit ab?', '01 · Raumbezug',
        'Eine Messstation kann ein Punkt sein, ein Straßenverlauf eine Linie und ein Stadtgebiet eine Fläche. Maßstab und Fragestellung bestimmen, welches Modell geeignet ist.',
        COURSE+'unit09-01_geodaten.html')
    for x,label,caption in [(85,'Punkt','Messstation'),(575,'Linie','Straßenverlauf'),(1065,'Fläche','Stadtgebiet')]:
        box(p,x,235,450,395,WHITE)
        text(p,x+25,260,400,55,label,28,TEAL,True)
        text(p,x+25,545,400,70,caption,25)
    box(p,280,395,48,48,ORANGE,ellipse=True)
    poly(p,[(625,467),(693,390),(775,432),(850,356),(970,400)],TEAL,width=150)
    poly(p,[(1140,373),(1300,338),(1430,433),(1330,500),(1154,478)],TEAL,PALE,60,True)
    band(p,'Die Fragestellung und der Maßstab bestimmen das Modell.')

    p=slide('Welche Angaben verorten die Daten?', 'Partnerarbeit · Raumbezug',
        'Ein Ort kann durch Koordinaten, einen Gebietsnamen oder eine Beschreibung angegeben sein. Wie genau er bekannt sein muss, hängt von der Frage ab.',
        COURSE+'unit09-01_geodaten.html')
    cases = [
        ('A', 'Eine Tabelle enthält Namen und Einwohnerzahlen aller hessischen Gemeinden.'),
        ('B', 'Eine Temperaturmessung enthält Messwert und Datum, aber keinen Messort.'),
        ('C', 'Ein Smartphone-Foto enthält GPS-Koordinaten des Aufnahmeorts.'),
        ('D', 'Ein Bericht nennt als Fundort einer Pflanze nur „in der Nähe von Marburg“.'),
    ]
    for i, (letter, case) in enumerate(cases):
        x, y = 85 + (i % 2) * 725, 214 + (i // 2) * 156
        box(p,x,y,702,145,PALE)
        text(p,x+20,y+18,51,65,letter,27,TEAL,True)
        text(p,x+77,y+19,605,122,case,22)
    text(p,90,550,1420,64,'Zu zweit · 3 Minuten',24,TEAL,True)
    text(p,90,617,1420,168,'Notieren Sie für A–D jeweils Ja oder Nein: Gibt es einen Raumbezug? Nennen Sie die Ortsangabe oder was fehlt. Wählen Sie einen Ja-Fall: Was brauchen Sie für eine Karte? Schreiben Sie dazu einen Satz.',23)

    p=slide('Was lässt sich auf einer Karte zeigen?', 'Auflösung · Raumbezug',
        'Gemeindenamen erfordern passende Gebietsgeometrien. Ein Fotostandort bezeichnet den Aufnahmeort. „In der Nähe von Marburg“ rechtfertigt weder einen exakten Punkt noch einen bestimmten Radius.',
        COURSE+'unit09-01_geodaten.html')
    table(p,['Fall','Raumbezug','Was braucht es für eine Karte?'],[
        ['A · Gemeinde','Ja, über den Gemeindenamen.','Eindeutige Zuordnung zur Gemeindefläche.'],
        ['B · Messung','Nein. Datum und Wert nennen keinen Ort.','Messort ergänzen.'],
        ['C · Foto','Ja. GPS verortet den Aufnahmeort.','Koordinaten mit bekanntem CRS auslesen.'],
        ['D · Fundort','Ja. Die Ortsangabe ist ungenau.','Für den Fundpunkt fehlt eine genauere Angabe.']],
        [270,550,610],y=214,row_h=88,size=20)
    text(p,98,660,1400,99,'Auch Daten ohne Koordinaten können Geodaten sein.\nOb der Raumbezug ausreicht, hängt von der Frage ab.',21,TEAL,True)
    band(p,'Genügt D, um die einzelne Pflanze wiederzufinden? Begründen Sie.',y=761,size=22)

    p=slide('Breite und Länge beschreiben Winkel', '02 · Koordinaten',
        'Breitenkreise verlaufen parallel zum Äquator. Meridiane verbinden die Pole. Nord und Ost sind bei der üblichen Vorzeichenkonvention positiv, Süd und West negativ.',
        COURSE+'unit09-02_koordinaten.html')
    picture(p,ROOT/'assets/images/unit09/gradnetz.svg',85,225,930,484)
    card(p,1055,235,460,205,'Breite · latitude','−90° bis +90°\nSüd bis Nord',size=23)
    card(p,1055,475,460,205,'Länge · longitude','−180° bis +180°\nWest bis Ost',ORANGE,size=23)
    band(p,'Nord und Ost: positiv   /   Süd und West: negativ')

    p=slide('Welche Zahl steht für die Breite?', 'Übung · Beschriftungen lesen',
        'Eine Beschriftung oder dokumentierte Konvention klärt die Reihenfolge. Die Position eines Werts in einem Zahlenpaar allein genügt dafür nicht.',
        COURSE+'unit09-02_koordinaten.html\n'+PROJ+'faq.html')
    table(p,['Fall','Eintrag in den Daten'],[
        ['1','50.81, 8.77'],['2','8.77, 50.81'],
        ['3','latitude = 50.81, longitude = 8.77'],['4','x = 8.77, y = 50.81']],
        [195,1235],y=212,row_h=77,size=24)
    text(p,97,617,1400,64,'Für Fall 4 gilt die Kurskonvention für geographische Tabellen: x = Länge, y = Breite.',21,MUTED)
    text(p,97,698,1400,105,'Zu zweit · 1 Minute: Nennen Sie für 1–4 die Breite und Länge oder erklären Sie, welche Angabe fehlt.',25,TEAL,True)

    p=slide('Welche Beschriftung löst die Frage?', 'Auflösung · Achsenreihenfolge',
        'Die Kurskonvention für geographische Tabellen lautet x = Länge und y = Breite. Andere Schnittstellen können eine andere Reihenfolge verlangen. Punkte mit vertauschten Achsen können beide in den globalen Wertebereichen liegen.',
        COURSE+'unit09-02_koordinaten.html\nBild: assets/images/unit09/achsenreihenfolge.svg')
    text(p,85,215,558,92,'Kartenbeispiel: Beide Paare als (Länge, Breite) eingetragen',20,TEAL,True)
    picture(p,ROOT/'assets/images/unit09/achsenreihenfolge.svg',100,305,480,488)
    text(p,690,223,820,70,'1 und 2 · unbeschriftet',27,TEAL,True)
    text(p,690,299,820,116,'Die Zahlen allein legen die Reihenfolge nicht fest. Spaltennamen oder Metadaten fehlen.',23)
    text(p,690,450,820,69,'3 und 4 · eindeutig',27,TEAL,True)
    text(p,690,524,820,122,'Fall 3 nennt latitude und longitude. Für Fall 4 ist x = Länge und y = Breite vereinbart.',23)
    text(p,690,675,820,107,'In beiden Fällen: 50,81° Breite und 8,77° Länge.',24,TEAL,True)

    p=slide('Welche Koordinatenpaare müssen wir prüfen?', 'Übung · Koordinatendaten',
        'Die fünf Beispielpaare verwenden Dezimalgrad und die Reihenfolge Länge, Breite. Die erwartete Region ist Deutschland.',
        COURSE+'unit09-02_koordinaten.html')
    table(p,['Nr.','longitude · x','latitude · y'],[
        ['1','8.77','50.81'],['2','50.81','8.77'],['3','188.40','50.81'],
        ['4','8.77','−50.81'],['5','0','0']],
        [180,625,625],y=210,row_h=74,size=25)
    text(p,100,660,1400,62,'Dezimalgrad · Erwartet: Deutschland (grob 5–16° O, 47–55° N).',22,MUTED)
    text(p,100,724,1400,95,'1 Minute allein, 2 Minuten zu zweit: Markieren Sie auffällige Paare und notieren Sie zu jeder Markierung den Grund.',22,TEAL,True)

    p=slide('Plausibel ist noch nicht geprüft', 'Auflösung · Koordinatendaten',
        'Paar 2 könnte vertauscht sein. Paar 5 ist weltweit möglich, liegt aber außerhalb Deutschlands. Erst ein Abgleich mit der Quelle rechtfertigt eine Korrektur oder den Ausschluss eines Datensatzes.',
        COURSE+'unit09-02_koordinaten.html')
    table(p,['Nr.','Befund'],[
        ['1','Für Deutschland plausibel'],['2','Nicht in Deutschland; möglicherweise vertauscht'],
        ['3','Länge über 180°: ungültig'],['4','Breite negativ: Südhalbkugel'],
        ['5','Formal gültig, aber nicht in Deutschland']],
        [180,1250],y=210,row_h=74,size=23)
    band(p,'Auffälligkeit dokumentieren → Quelle prüfen → begründet korrigieren',size=23)

    p=slide('Grad oder Meter?', 'Übung · Einheiten und Bezugssystem',
        'Die zwei Datensätze enthalten je einen Punkt nahe Marburg. Ein Zahlenbereich liefert eine Vermutung über die Einheit. Das genaue Bezugssystem ist aus den Zahlen allein nicht abzulesen.',
        COURSE+'unit09-03_projektionen.html')
    text(p,100,217,1400,82,'Zwei Datensätze nennen je einen Punkt bei Marburg.',28,bold=True)
    card(p,85,327,695,232,'A · Zahlenpaar','(8.77, 50.81)',size=34)
    card(p,820,327,695,232,'B · Zahlenpaar','(483000, 5629000)',size=34)
    text(p,100,598,1400,180,'Zu zweit · 1 Minute: Vermuten Sie für A und B die Einheit und die Art des Bezugssystems. Welche Angabe aus der Quelle würde Ihre Vermutung absichern?',26,TEAL,True)

    p=slide('Wie lässt sich die Vermutung prüfen?', 'Auflösung · Einheiten und Bezugssystem',
        'A könnte in Grad, B in Metern vorliegen. Für beide Datensätze müssen Quelle, Einheit, Achsen und Bezugssystem belegt sein. Beim dokumentierten Vergleichspunkt ergibt die Transformation von 8,77° E, 50,81° N nach EPSG:25832 rund 483 795 m E, 5 628 722 m N (auf ganze Meter gerundet).',
        COURSE+'unit09-03_projektionen.html\n'+PROJ+'usage/quickstart.html')
    text(p,90,215,775,68,'A · vermutlich Grad',27,TEAL,True)
    text(p,90,286,755,114,'Länge und Breite sind Winkel in einem geographischen CRS.',24)
    text(p,90,434,770,68,'B · vermutlich Meter',27,TEAL,True)
    text(p,90,503,750,128,'Große Werte passen zu einem projizierten CRS. Die Zahlen verraten keine bestimmte UTM-Zone.',24)
    box(p,867,214,648,473,PALE)
    text(p,889,235,600,82,'Ein dokumentiertes Beispiel',23,TEAL,True)
    text(p,889,329,600,60,'WGS 84',24,bold=True)
    text(p,889,393,600,69,'8,77° O · 50,81° N',26)
    text(p,889,482,600,70,'ETRS89 / UTM 32N',24,bold=True)
    text(p,889,556,600,108,'483 795 m E\n5 628 722 m N',26)
    band(p,'Für A und B in der Quelle prüfen: Quell-CRS, Einheit und Achsenreihenfolge.',size=22)

    p=slide('Von der gekrümmten Erde auf die Ebene', '03 · Kartenprojektionen',
        'Eine Kartenprojektion bildet die gekrümmte Oberfläche mathematisch auf eine Ebene ab. Fläche, Winkel, Richtung und Entfernung können auf einer Weltkarte nicht zugleich überall unverzerrt bleiben.',
        COURSE+'unit09-03_projektionen.html')
    globe(p,325,423,145)
    text(p,180,610,290,65,'gekrümmt',28,TEAL,True,'CENTER')
    text(p,570,370,470,80,'Kartenprojektion',29,bold=True,align='CENTER')
    line(p,630,480,940,480,TEAL,100)
    poly(p,[(917,459),(943,480),(917,501)],TEAL,width=100)
    box(p,1110,305,335,235,PALE,TEAL)
    for i in range(1,4):
        line(p,1110+i*335/4,305,1110+i*335/4,540,GRID)
        line(p,1110,305+i*235/4,1445,305+i*235/4,GRID)
    text(p,1110,610,335,65,'eben',28,TEAL,True,'CENTER')
    band(p,'Jede ebene Weltkarte verzerrt bestimmte Eigenschaften.')

    p=slide('Was verändert sich auf der Karte?', 'Partnerarbeit · Projektionen vergleichen',
        'Die Konstruktion verwendet geodätische Referenzflächen mit gleichem Radius auf WGS 84. Ihre Umrisse sind in World Mercator und Equal Earth dargestellt.',
        COURSE+'unit09-03_projektionen.html\nBildgrundlage: assets/images/unit09/projektionsvergleich.svg')
    maps = comparison_maps(workdir)
    show_comparison(p, maps)
    text(p,95,662,1410,154,'Zu zweit · 2 Minuten: Vergleichen Sie Größe und Form der Referenzflächen. Warum bleibt die Fläche auf der Erde gleich? Schreiben Sie einen Satz, der beim Vergleich von Länderflächen eine Fehlinterpretation verhindert.',21,TEAL,True)

    p=slide('Welche Karte wählen Sie für Länderflächen?', 'Plenum · Ergebnisse vergleichen',
        'Die dargestellten Regionen sind geodätische Referenzflächen. Der Vergleich ihrer relativen Größen hilft bei der Wahl einer Karte für Länderflächen.',
        COURSE+'unit09-03_projektionen.html')
    show_comparison(p, maps)
    text(p,95,662,1410,154,'Zeigen Sie per Handzeichen A oder B. Begründen Sie Ihre Wahl an den beiden Referenzflächen und lesen Sie Ihren Satz zum Vergleich von Länderflächen vor.',23,TEAL,True)

    p=slide('Equal Earth erhält Flächenverhältnisse', 'Auflösung · Projektionen vergleichen',
        'World Mercator ist winkeltreu und vergrößert polnahe Gebiete stärker als äquatornahe. Equal Earth erhält Flächenverhältnisse und verändert die Formen. Die Projektion verändert die Darstellung, nicht die Fläche auf der Erde.',
        COURSE+'unit09-03_projektionen.html\n'+PROJ+'operations/projections/merc.html')
    text(p,100,217,1400,65,'A · World Mercator',26,TEAL,True)
    text(p,100,291,1400,112,'Die Fläche bei 70° N erscheint gegenüber der am Äquator stark vergrößert. Die Verzerrung wächst in Richtung der Pole.',25)
    text(p,100,440,1400,65,'B · Equal Earth',26,TEAL,True)
    text(p,100,511,1400,134,'Gleiche Flächen bleiben auf der Karte gleich groß, ihre Formen verändern sich. Beide Karten zeigen dieselben Gebiete auf der Erde.',25)
    band(p,'Für Länderflächen zählt das Größenverhältnis. Equal Earth erhält es.',size=23)

    p=slide('Drei CRS, die uns im Kurs begegnen', '03 · EPSG-Codes',
        'EPSG-Codes identifizieren Bezugssysteme. 4326 ist geographisch, 25832 und 3857 sind projiziert. Bei 3857 ist die Einheit Meter, die Verzerrung bleibt für die Messung relevant.',
        COURSE+'unit09-03_projektionen.html\n'+PROJ+'usage/quickstart.html\n'+PROJ+'operations/projections/webmerc.html')
    card(p,85,235,450,470,'EPSG:4326','WGS 84\n\nGrad\n\nWeltweite Positionen',size=26)
    card(p,575,235,450,470,'EPSG:25832','ETRS89 /\nUTM Zone 32N\n\nMeter\nRegional um Marburg',size=26)
    card(p,1065,235,450,470,'EPSG:3857','WGS 84 /\nPseudo-Mercator\n\nMeter\nViele Webkarten',size=26)
    band(p,'Ein EPSG-Code identifiziert ein CRS. Er bewertet nicht seine Eignung.',size=23)

    p=slide('UTM: Die Zone muss zum Gebiet passen', '03 · Regionale Koordinaten',
        'Bei Marburg reicht Zone 32 von 6° bis 12° Ost. 32N bezeichnet hier die Zone auf der Nordhalbkugel. UTM benötigt zusätzlich ein Referenzsystem; im Kurs verwenden wir ETRS89 / UTM 32N.',
        COURSE+'unit09-03_projektionen.html')
    for x,label,tint in [(160,'Zone 31',WHITE),(590,'Zone 32',PALE),(1020,'Zone 33',WHITE)]:
        box(p,x,295,430,270,tint,GRID)
        text(p,x+20,320,390,65,label,31,TEAL,True,'CENTER')
    for x,label in [(160,'0° E'),(590,'6° E'),(1020,'12° E'),(1450,'18° E')]:
        text(p,x-70,585,140,55,label,24,MUTED,align='CENTER')
    mx=590+(8.77-6)/6*430
    box(p,mx-13,450,26,26,ORANGE,ellipse=True)
    text(p,610,488,390,50,'Marburg · 8,77° E',23,ORANGE,True)
    text(p,110,670,1380,40,'Längengradintervalle · schematisch · Nordhalbkugel',20,MUTED)
    band(p,'Vollständig: ETRS89 / UTM Zone 32N · EPSG:25832')

    p=slide('Welches CRS passt zum Zweck?', 'Partnerarbeit · CRS auswählen',
        'Einheit, Gebiet und Verwendungszweck helfen bei der Auswahl eines Ziel-CRS. Das ursprüngliche Bezugssystem eines Datensatzes muss aus seiner Quelle bekannt sein.',
        COURSE+'unit09-03_projektionen.html')
    text(p,95,212,1410,95,'Zur Wahl: EPSG:4326 (WGS 84) · EPSG:25832 (ETRS89 / UTM 32N) · EPSG:3857 (Pseudo-Mercator)',22,TEAL,True)
    steps(p,[('A · Artenbeobachtungen weltweit speichern','Positionen liegen als Länge und Breite vor.'),
             ('B · Entfernungen rund um Marburg berechnen','Regionale Untersuchungsflächen sollen verglichen werden.'),
             ('C · Daten mit üblichen Webkartenkacheln anzeigen','Ziel ist die gemeinsame Darstellung im Browser.')],y=316,gap=123)
    text(p,96,709,1410,100,'45 Sekunden allein, 90 Sekunden zu zweit: Wählen Sie für jeden Fall ein CRS. Begründen Sie Ihre Wahl mit Einheit, Gebiet oder Zweck.',22,TEAL,True)

    p=slide('Gebiet, Einheit und Zweck zusammen prüfen', 'Auflösung · CRS auswählen',
        'WGS 84 eignet sich im Beispiel für weltweite Winkelkoordinaten. ETRS89 / UTM 32N passt für die regionale Analyse um Marburg. EPSG:3857 passt zu den hier gemeinten Webkartenkacheln.',
        COURSE+'unit09-03_projektionen.html')
    table(p,['Zweck','CRS','Begründung'],[
        ['A · Speichern','EPSG:4326','Weltweite Winkelkoordinaten'],
        ['B · Messen','EPSG:25832','Passende Zone, Meter'],
        ['C · Webkarte','EPSG:3857','Passend zu den Kartenkacheln']],
        [360,390,680],row_h=108,size=24)
    text(p,110,690,1390,95,'Webkarte und ausgegebene Positionskoordinaten\nkönnen unterschiedliche CRS verwenden.',25,TEAL,True)

    p=slide('Zuweisen und Transformieren unterscheiden', '03 · Typische Fehler vermeiden',
        'Zuweisen kennzeichnet vorhandene Zahlen mit ihrem bekannten Bezugssystem. Eine Transformation rechnet die Werte zwischen zwei bekannten Systemen um und beschreibt weiterhin denselben Ort.',
        COURSE+'unit09-03_projektionen.html\nBild: assets/images/unit09/zuweisen-transformieren.svg')
    card(p,85,235,830,205,'CRS zuweisen','Koordinaten bleiben gleich.\nDie bekannte Interpretation wird ergänzt.',size=25)
    card(p,85,475,830,205,'Daten transformieren','Koordinaten werden umgerechnet.\nDer reale Ort bleibt derselbe.',size=25)
    picture(p,ROOT/'assets/images/unit09/zuweisen-transformieren.svg',1040,210,450,591)

    p=slide('Was wäre hier der richtige nächste Schritt?', 'Abstimmung · CRS-Fehler',
        'Die Datenquelle belegt in diesem Fall das Quell-CRS und die Achsenreihenfolge. Für regionale Entfernungsmessungen ist ein dafür geeignetes Ziel-CRS nötig.',
        COURSE+'unit09-03_projektionen.html')
    text(p,100,220,1400,172,'Die Quelle nennt WGS 84 und die Reihenfolge (Länge, Breite). Die Datei enthält (8.77, 50.81) ohne CRS-Angabe. Sie möchten Entfernungen rund um Marburg berechnen.',25,bold=True)
    steps(p,[('A · Sofort EPSG:25832 zuweisen',''),
             ('B · WGS 84 zuweisen, dann nach EPSG:25832 transformieren',''),
             ('C · Verschiedene CRS nach Augenmaß ausprobieren','')],y=412,gap=104)
    band(p,'30 Sekunden allein: Stimmen Sie für A, B oder C und begründen Sie.',size=23)

    p=slide('Erst richtig zuweisen, dann umrechnen', 'Auflösung · CRS-Fehler',
        'Ein bekanntes Quell-CRS zuweisen verändert keine Koordinaten. Direkt UTM zuzuweisen würde Gradwerte fälschlich als Meter interpretieren. Die eigentliche Umrechnung erfolgt bei der Transformation.',
        COURSE+'unit09-03_projektionen.html')
    steps(p,[('Quelle prüfen','WGS 84 und Reihenfolge sind dokumentiert.'),
             ('EPSG:4326 zuweisen','Die vorhandenen Gradwerte bleiben unverändert.'),
             ('Nach EPSG:25832 transformieren','Neue Meterwerte, derselbe Ort bei Marburg.')],gap=150)
    band(p,'B ist richtig: Zuweisen ersetzt keine Transformation.')

    p=slide('Exit-Ticket: Was ändert sich beim Transformieren?', 'Abschluss · Ohne Nachschlagen',
        'Eine Transformation rechnet Koordinaten aus einem bekannten Bezugssystem in ein anderes um.',
        COURSE+'unit09-00_overview.html')
    text(p,100,244,1400,90,'Ein Punkt bei Marburg ist in WGS 84 dokumentiert.',29,bold=True)
    text(p,100,354,1400,132,'Sie transformieren ihn für eine Entfernungsmessung in ETRS89 / UTM 32N.',29)
    text(p,100,530,1400,140,'Was ändert sich beim Transformieren des Punktes, und was bleibt gleich?',33,TEAL,True)
    band(p,'1 Minute zu zweit: Formulieren Sie ohne Nachschlagen einen Antwortsatz.',size=22)

    p=slide('Was bleibt am selben Ort?', 'Auflösung · Nachbereitung',
        'Beim Transformieren ändern sich die Koordinatenwerte und in diesem Beispiel die Einheit. Der Punkt bezeichnet weiterhin denselben Ort. Die JiTT-Fragen zu Unit 09 und die Bearbeitungsfrist stehen in ILIAS.',
        COURSE+'unit09-04_assignment.html')
    text(p,100,223,1400,67,'Eine mögliche Antwort',26,TEAL,True)
    text(p,100,300,1400,144,'Die Software rechnet die Gradwerte in Meterkoordinaten um. Der Punkt beschreibt weiterhin denselben Ort bei Marburg.',29,bold=True)
    card(p,85,490,695,225,'Nachbereitung · JiTT','Beantworten Sie die JiTT-Fragen zu Unit 09. Die Frist steht in ILIAS.',size=23)
    card(p,820,490,695,225,'Ausblick · Unit 10','Wir öffnen räumliche Daten in QGIS. Das Onlinematerial steht zur freiwilligen Vorbereitung bereit.',size=22)
    link=text(p,110,753,1380,50,'Zur Übungsaufgabe auf der Kursseite',23,TEAL,True)
    hyperlink(link,COURSE+'unit09-04_assignment.html')

    p=slide('Dezimalgrad selbst berechnen', 'Freiwillige Vertiefung · Koordinatenformate',
        'Bogenminuten werden durch 60 geteilt, Bogensekunden durch 3 600. Für Süd und West erhält der gesamte Betrag ein negatives Vorzeichen.',
        COURSE+'unit09-02_koordinaten.html')
    text(p,100,224,1400,88,'Dezimalgrad = Grad + Bogenminuten / 60 + Bogensekunden / 3 600',25,TEAL,True)
    card(p,85,346,695,320,'Breitengrad','50° 48′ 36″ N\n50 + 48/60 + 36/3600\n= 50,81° N',size=26)
    card(p,820,346,695,320,'Längengrad','8° 46′ 12″ O\n8 + 46/60 + 12/3600\n= 8,77° O',size=26)
    band(p,'Beide Schreibweisen beschreiben dieselbe Winkelangabe.',size=24)

    p=slide('Materialien und fachliche Quellen', 'Zum Nachschlagen',
        'Die Kursabbildungen zeigen berechnete Referenzflächen. Layout und Master stammen aus der universitären Präsentationsvorlage. Externe PROJ-Dokumentation wurde am 07.09.2026 geprüft.',
        COURSE+'unit09-00_overview.html\n'+PROJ+'faq.html')
    links=[('GeoMOER · Kursmaterial und JiTT-Hinweis',COURSE+'unit09-00_overview.html'),
           ('PROJ · Achsenreihenfolge / FAQ',PROJ+'faq.html'),
           ('PROJ · WGS 84 und UTM / Quick start',PROJ+'usage/quickstart.html'),
           ('PROJ · Mercator',PROJ+'operations/projections/merc.html'),
           ('PROJ · Flächentreue Zylinderprojektion',PROJ+'operations/projections/cea.html'),
           ('PROJ · Web Mercator',PROJ+'operations/projections/webmerc.html')]
    for i,(label,url) in enumerate(links):
        sh=text(p,110,222+i*71,1380,60,label,25,TEAL,True)
        hyperlink(sh,url)
    text(p,110,676,1390,124,'Layout: Uni-Marburg-Vorlage · Titel-/Abschlussbild: FB19-Vorlage\nDiagramme: eigene Vektordarstellungen · Kursillustration: KI-generiert\nFachliche Prüfung: 07.09.2026',17,MUTED)

    p=slide('Vielen Dank für Ihre Aufmerksamkeit', 'Abschluss',
        'Geodaten · Unit 09 · Fachbereich 19, Philipps-Universität Marburg.',
        'GeoMOER · Universität Marburg, FB19 · Präsentationsvorlagen.', kind='closing')
    box(p,44,44,809,807,0xF7DEED)
    picture(p,FB19_IMAGE,915,350,640,640*135/394)
    text(p,100,380,700,250,'Vielen Dank für Ihre Aufmerksamkeit',41,INK)
    text(p,165,710,620,110,'Geodaten · Unit 09\nFachbereich 19 · Geographie',18,INK)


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
