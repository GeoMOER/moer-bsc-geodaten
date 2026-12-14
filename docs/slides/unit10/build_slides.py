#!/usr/bin/python3
"""Build the Unit 10 classroom deck with LibreOffice UNO (no downloads).

Run with /usr/bin/python3, which provides the distro's python3-uno package.
Text, tables and diagrams remain editable PowerPoint shapes.
"""
from pathlib import Path
from shutil import copyfile
import subprocess
import tempfile
import time
import uuid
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
PACKAGE = ROOT/'assets/data/marburg/marburg_geodaten.zip'
WMS_IMAGE = OUT/'assets/wms_schutzgebiete.png'
COURSE = 'https://geomoer.github.io/moer-bsc-geodaten/unit10/'
QDOC = 'https://docs.qgis.org/3.44/de/docs/user_manual/'
HLNUG = 'https://www.hlnug.de/themen/geografische-informationssysteme/geodienste/naturschutz'
WMS_URL = 'https://geodienste-umwelt.hessen.de/arcgis/services/inspire/schutzgebiete/MapServer/WmsServer'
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
        text(page, 100, 852, 1100, 30, 'Universität Marburg | Fachbereich 19 · Geographie | Geodaten · Unit 10', 10, MUTED)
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


def table(page, headers, rows, widths, y=235, row_h=86, size=24, colors=None, x0=85, pad=13):
    for r, values in enumerate([headers] + rows):
        x = x0
        for j, (value, width) in enumerate(zip(values, widths)):
            fill = TEAL if r == 0 else (WHITE if r % 2 else PALE)
            box(page, x, y + r * row_h, width - 3, row_h - 3, fill)
            color = WHITE if r == 0 else (colors.get(r - 1, INK) if colors else INK)
            text(page, x + 18, y + r * row_h + pad, width - 36, row_h - pad,
                 value, size, color, r == 0)
            x += width


def raster(page,x,y,cell=64,classes=False,color_by_value=False):
    heights=[[210,214,219,224],[205,211,217,221],[201,207,213,218],[198,203,209,215]]
    landcover=['WWAS','WWAA','WAAS','WASS'] if color_by_value else ['WWAS']*4
    height_colors=[0xEAF5F7,0xC8E8E3,0xA0D1C0,0x70B29C]
    # Unit 10 follows the two HTML examples. Keep the unmarked grid for Unit 13.
    if color_by_value:
        height_colors=[0xEFF8FB,0xCCEAE9,0x8CD2CE,0x47B0B2,0x187380,0x0B4B68]
        class_colors={'W':0x9ED0AF,'A':0xF4D184,'S':0xD4C4E7}
    for r,row in enumerate(heights):
        for c,height in enumerate(row):
            label=landcover[r][c] if classes else str(height)
            if color_by_value:
                # Same 198–224 m scale as scripts/figures/unit10_marburg.py.
                idx=round((height-198)/26*5)
                color=class_colors[label] if classes else height_colors[idx]
                fg=WHITE if not classes and idx>=4 else 0x123557
                box(page,x+c*cell,y+r*cell,cell-2,cell-2,color)
                text(page,x+c*cell,y+r*cell+cell*.20,cell-2,cell*.70,label,20,fg,True,'CENTER')
            else:
                box(page,x+c*cell,y+r*cell,cell-2,cell-2,height_colors[c],GRID)
                text(page,x+c*cell,y+r*cell+cell*.25,cell-2,cell*.65,label,17,INK,False,'CENTER')
    if color_by_value:
        for stroke, width in [(WHITE,155),(0xB43E1D,95)]:
            outline=box(page,x+2*cell+3,y+cell+3,cell-8,cell-8,None,stroke)
            outline.LineWidth=width


def build():
    model=COURSE+'unit10-01_datenmodelle.html'
    qgis=COURSE+'unit10-02_qgigs.html'
    sources=COURSE+'unit10-03_datenquellen.html'
    assignment=COURSE+'unit10-04_assignment.html'
    overview=COURSE+'unit10-00_overview.html'
    core='https://geomoer.github.io/moer-bsc-geodaten/material/qgis-kernpfade.html#unit10'

    media=ROOT/'assets/images/unit10'
    package='https://geomoer.github.io/moer-bsc-geodaten/assets/data/marburg/marburg_geodaten.zip'
    materials='https://geomoer.github.io/moer-bsc-geodaten/material/marburg.html'
    credits=('Darstellung auf der Grundlage von Daten des Hessischen Landesamtes für Naturschutz, Umwelt und Geologie (HLNUG). Gewässernetz 1:25.000, CC BY 4.0, Kursausschnitt. Gelände aus ATKIS DGM1, Hessen Geodatenmanagement, dl-de/zero-2-0.\n'+materials)
    def link(p, x, y, w, label, url, size=19):
        hyperlink(text(p,x,y,w,54,label,size,TEAL,True),url)

    p=slide('Arbeiten mit Geodaten – Geodatenmodelle und QGIS', 'Unit 10',
        'Die Sitzung führt vom Stationspunkt über Gewässer und Gelände zum ersten eigenen QGIS-Projekt. Die Klasse vergleicht lokale Daten mit einem Kartenbild aus einem Webdienst.',overview,kind='title')
    picture(p,FB19_IMAGE,44,350,539,539*135/394)
    text(p,625,285,850,300,'Arbeiten mit Geodaten\n– Geodatenmodelle und QGIS',36,WHITE)
    text(p,625,614,840,70,'Unit 10',28,WHITE)
    text(p,625,744,840,100,'Fachbereich 19 · Geographie\nPhilipps-Universität Marburg',19,WHITE)

    p=slide('JiTT zu Unit 09','Ergebnisse · Geodaten, Koordinaten und Projektionen',
        '47 abgeschlossene Versuche vom 9. bis 13. Dezember 2026. Insgesamt wurden 449,5 von 470 Punkten erreicht. Für jede Frage wurde der Mittelwert einschließlich Teilpunkten auf zehn Punkte umgerechnet. Das niedrigste Ergebnis beträgt 42 von 47 Punkten. Alle Werte liegen über 80 Prozent.', 'https://ilias.uni-marburg.de/goto.php/tst/4908151')
    for x,value,label in [(100,'47','Abgeschlossene Versuche'),(610,'9,56 von 10','Mittlere Punktzahl'),(1090,'8:45 min','Mittlere Bearbeitungsdauer')]:
        text(p,x,207,475,46,value,24,TEAL,True)
        text(p,x,254,475,38,label,15,MUTED)
    table(p,['Frage','Ø von 10 Punkten (skaliert)'],[
        ['Q08 · Luftlinie zwischen zwei Stationen messen','8,94'],
        ['Q05 · Quell-CRS am Firmaneiplatz belegen','9,15'],
        ['Q09 · Falsche CRS-Kennung in Cappel korrigieren','9,36'],
        ['Q07 · Gleich große Flächen auf der Weltkarte','9,57'],
        ['Q11 · Einwohnerzahlen als Flächenkarte','9,57'],
        ['Q01 · Raumbezug von Messreihen erkennen','9,68'],
        ['Q10 · Zuweisen und Transformieren unterscheiden','9,79'],
        ['Q12 · Vertauschte Koordinaten in Marburg erkennen','9,79'],
        ['Q13 · CRS der Stationsdatei in den Metadaten','9,79'],
        ['Q04 · Zwei Auffälligkeiten in der Ortsliste prüfen','10,00']],
        [950,475],y=307,row_h=46,size=17,pad=5)

    p=slide('Wo stehen wir heute im Kurs?', 'Kursfahrplan · Geodatenmodelle und QGIS',
        'Die Koordinaten und Bezugssysteme aus Unit 09 werden im ersten Projekt wieder aufgegriffen. Nach der Winterpause arbeiten wir im selben Ordner weiter.', overview)
    picture(p,media/'Overview_Unit10.png',85,215,1040,585)
    box(p,1167,265,8,213,ORANGE)
    text(p,1195,264,325,60,'Heute · Unit 10',24,ORANGE,True)
    text(p,1195,330,325,149,'Geodatenmodelle und Einstieg in QGIS',20,bold=True)
    text(p,1195,555,325,55,'Danach · Unit 11',19,MUTED,True)
    text(p,1195,616,325,142,'Beobachtungen als Punkte laden',20,MUTED)

    p=slide('Drei Leitfragen für Unit 10','Orientierung · Vom Messort zur eigenen Karte',
        'Die Fragen verbinden die Wahl des Datenmodells mit der Arbeit in QGIS und der Herkunft der Daten.',overview+'#in-dieser-lerneinheit-')
    for i,question in enumerate([
        'Wie wird die räumliche Wirklichkeit zu einem Datenmodell?',
        'Wie lassen sich Geodaten in einem GIS untersuchen?',
        'Woher kommen Geodaten und wie können sie eingebunden werden?']):
        y=234+183*i
        box(p,85,y,1430,151,PALE)
        text(p,119,y+38,69,63,str(i+1),30,TEAL,True)
        text(p,225,y+29,1245,116,question,26,bold=True)

    p=slide('Was können Sie am Ende dieser Sitzung?', 'Lernziele und Ablauf · Unit 10',
        'Die fünf Kernziele entsprechen der Kursübersicht. Die beiden Arbeitsphasen bauen aufeinander auf. Der WMS ist eine gemeinsame Vorführung.',overview+'#verbindliche-kernziele')
    for i,goal in enumerate([
            'Sie wählen je nach Frage Punkt, Linie, Polygon oder Raster.',
            'Sie unterscheiden Projekt, Kartenebene (Layer) und Datenquelle.',
            'Sie laden zwei Layer und prüfen Attribute und Koordinatensysteme.',
            'Sie speichern die Karte und prüfen sie nach dem Neustart von QGIS.',
            'Sie erklären, wie ein Kartenbild aus einem Webdienst ins Projekt kommt.']):
        y=215+i*82
        text(p,95,y,65,56,str(i+1),24,TEAL,True)
        text(p,168,y,1340,79,goal,22)
    text(p,95,651,1380,54,'Unser Weg',22,TEAL,True)
    text(p,95,715,1420,110,'Modell wählen → Karte aufbauen (15 Min.) → Projekt prüfen und sichern (15 Min.) → Schutzgebiete aus einem Webdienst anzeigen',21)

    p=slide('Vier Messungen – wie viele Orte?', 'Leitfrage 1 · Vom Messwert zum Punkt',
        'Die vier Werte vom Firmaneiplatz stammen aus der Messreihe des Marburger Sensorprojekts. Das Stationsverzeichnis ordnet allen vier Zeilen denselben Standort zu.',model+'\n'+COURSE+'../unit09/unit09-00_overview.html')
    text(p,95,221,1410,66,'Temperaturmessungen am Firmaneiplatz aus Unit 09',25,TEAL,True)
    table(p,['Zeitpunkt','Temperatur','Station'],[
        [f'{day:02d}.07.2026 · 02:00 Uhr',t+' °C','Firmaneiplatz']
        for day,t in enumerate(['23,65','22,98','24,57','25,43'],9)],
        [580,370,480],y=312,row_h=72,size=21)
    text(p,95,704,1400,112,'Ein Punkt genügt für den Messort. Wie zeigen wir den Verlauf der Lahn und die Höhe des Geländes in der Umgebung?',22,TEAL,True)

    p=slide('Wie verläuft die Lahn im Marburger Gelände?', 'Leitfrage 1 · Punkt, Linie und Höhenraster',
        'Der Punkt markiert die Station aus Unit 09. Die kräftige blaue Linie zeigt den Fluss. In der Übersicht wurden je 4 × 4 Rasterzellen für die Darstellung gemittelt. Rechts misst der ganze Ausschnitt 50 × 50 m. Jede der 25 Zellen misst 10 × 10 m. Die markierte Zelle enthält die Geländehöhe von 183,1 m. Die vier Temperaturen gehören zur Station. Vor dem Wechsel eine begründete Modellwahl im Plenum einholen.', model+'\n'+credits)
    picture(p,media/'marburg-modelle.svg',322,195,956,956*720/1330)
    text(p,95,721,1410,64,'Welche Geometrie brauchen wir für die Wasserfläche der Lahn? Warum?',21,TEAL,True,'CENTER')
    text(p,95,797,1410,40,'Station 24 · Marburger Sensorprojekt      Gewässer · HLNUG      Geländehöhen · Hessen Geodatenmanagement',13,MUTED,False,'CENTER')

    p=slide('Welche Information brauchen wir vom Fluss?', 'Leitfrage 1 · Vektorgeometrien · Punkt, Linie und Polygon',
        'Punkt, Linie und Polygon beschreiben den Ort der Station, den Verlauf des Flusses und die Wasserfläche. Links ist nur die dunkelblaue Linie gespeichert. Die Strichstärke sagt nichts über die Flussbreite aus. Rechts führt die Grenze zum Ausgangspunkt zurück und umschließt die Wasserfläche.',model+'#beispiel-fluss')
    picture(p,media/'flussmodelle.svg',145,213,1310,1310*435/1180)
    text(p,145,708,646,125,'Das helle Band dient zur Orientierung. Die Strichstärke der dunkelblauen Linie sagt nichts über die Flussbreite aus.',18,TEAL,True)
    text(p,835,708,633,125,'Das Polygon umfasst die Fläche zwischen den Ufern. So lässt sich ihre Größe bestimmen.',19,TEAL,True)

    p=slide('Was steht in einer Rasterzelle?', 'Leitfrage 1 · Rasterdaten · schematisches Beispiel',
        'Die Rahmen zeigen dieselbe Zelle in Zeile 2, Spalte 3. Im digitalen Geländemodell (DGM) stehen dort 217 m. Der Höhenunterschied zur Zelle links beträgt 6 m. Bei der Landbedeckung wechseln wir von Wald zu Acker. Die Buchstaben bezeichnen Klassen. Auch bei Zahlencodes für Klassen wäre eine Differenz hier nicht sinnvoll.',
        model+'#kontinuierliche-und-kategoriale-raster')
    text(p,95,206,1410,62,'Beide Rahmen markieren denselben Ort. Was erfahren wir über ihn?',23,TEAL,True,'CENTER')
    for x,classes,title,legend,result in [
            (437,False,'Digitales Geländemodell (DGM)','Höhe in Metern · je dunkler, desto höher',
             'Die markierte Zelle liegt 6 m höher als die Zelle links (217 m − 211 m).'),
            (1163,True,'Landbedeckung','W = Wald · A = Acker · S = Siedlung',
             'Links steht W für Wald. Die markierte Zelle gehört zur Klasse Acker.')]:
        text(p,x-350,278,700,60,title,23,INK,True,'CENTER')
        raster(p,x-154,349,77,classes=classes,color_by_value=True)
        text(p,x-350,665,700,52,legend,17,MUTED,False,'CENTER')
        text(p,x-350,723,700,108,result,20,TEAL,True,'CENTER')

    p=slide('Projekt, Layer und Datenquelle','Leitfrage 2 · QGIS als Geoinformationssystem',
        'QGIS ist ein freies Geoinformationssystem. Ein Layer ist die Kartenebene im Projekt. Die Gewässertabelle liegt in einer GeoPackage-Datei. Ein GeoPackage kann mehrere Tabellen enthalten.',qgis+'#projekt-layer-und-datendatei')
    steps(p,[('Projekt · unit10_einstieg.qgz','Speichert die Ansicht, die Reihenfolge der Layer und die Verweise auf die Daten.'),
             ('Layer · gewaesser','Diese Kartenebene zeigt die Gewässerlinien. Wir können sie ein- und ausblenden.'),
             ('Quelle · marburg_basis.gpkg','Dieses GeoPackage enthält mehrere Tabellen. Die Linien stehen in der Tabelle gewaesser.')],y=218,gap=173)
    band(p,'Auch das Höhenraster hat eine eigene Datei im Ordner data_raw.',y=749,size=21)

    p=slide('So sieht unser Ziel in QGIS aus','Leitfrage 2 · Orientierung in QGIS 3.44.15',
        'Die Aufnahme aus dem Kursprojekt zeigt die deutsche Oberfläche unter Linux nach dem Neustart. Farben, Symbole und Positionen können sich je nach Rechner unterscheiden. Die weißen Bereiche können außerhalb der verfügbaren Höhenwerte liegen.', qgis+'#die-qgis-oberfläche\n'+credits)
    picture(p,media/'qgis-marburg.png',85,215,837,837*959/1335)
    for i,(label,body) in enumerate([
            ('Browser · links oben','Hier finden Sie die Dateien.'),
            ('Layer · links unten','Die Gewässer liegen über dem DGM.'),
            ('Karte · rechts','Linien und Gelände sind sichtbar.'),
            ('Statusleiste · unten rechts','Das Projekt verwendet EPSG:25832.')]):
        y=225+i*144
        text(p,970,y,548,53,label,20,TEAL,True)
        text(p,970,y+52,548,85,body,19)
    link(p,970,790,540,'Originalaufnahme vergrößern',qgis+'#die-qgis-oberfläche',16)

    p=slide('Unser Arbeitsordner für Marburg','Vorbereitung · QGIS und Übungspaket',
        'Die Sitzung setzt keine Vorbereitung voraus. Das ZIP enthält auch Dateien für die kommenden Units. Für heute genügt ein neues, leeres Projekt mit zwei lokalen Quellen.',materials+'\n'+core)
    link(p,100,218,715,'Marburger Übungspaket herunterladen',package,21)
    link(p,850,218,660,'Kurzcheckliste für beide Aufgaben',core,21)
    steps(p,[('Entpacken Sie das gesamte ZIP.','Öffnen Sie marburg_geodaten. Neben der README.md speichern Sie gleich das Projekt.'),
             ('Suchen Sie die beiden Ordner.','data_raw enthält die Daten. Ihre Notizen gehören in documentation/processing_notes.md.'),
             ('Starten Sie QGIS.','Wählen Sie Projekt → Neu. Unten rechts stellen Sie das Projekt-CRS auf EPSG:25832.')],y=307,gap=169)

    p=slide('Die Karte aufbauen', 'Aufgabe 1 · Einzelarbeit · 15 Minuten',
        'Die Kurzcheckliste enthält die Schritte in derselben Reihenfolge. Die folgenden Folien zeigen die Lösung und die Kontrollen. Die Detailanleitung ist über die Links zugänglich.',core+'\n'+qgis+'#1-die-karte-aufbauen')
    link(p,95,213,550,'Übungspaket (.zip)',package)
    link(p,620,213,400,'Kurzcheckliste',core)
    link(p,1035,213,500,'Schritt für Schritt',qgis+'#1-die-karte-aufbauen')
    for i,(label,body) in enumerate([
        ('Projekt speichern','Speichern Sie das neue Projekt mit EPSG:25832 als unit10_einstieg.qgz im entpackten Ordner marburg_geodaten.'),
        ('Zwei Layer laden','Öffnen Sie im QGIS-Browser data_raw. Laden Sie gewaesser aus marburg_basis.gpkg und dann dgm_marburg_10m.tif per Doppelklick.'),
        ('Ansicht prüfen','Ziehen Sie gewaesser über das Raster. Setzen Sie beide Häkchen. Rechtsklick auf das Raster → Auf Layer zoomen. Blenden Sie die Linien aus und wieder ein.')]):
        y=295+i*148
        text(p,95,y,404,103,label,21,TEAL,True)
        text(p,504,y,1015,138,body,19)
    band(p,'Zeigen Sie im Plenum, wie nur die Linien verschwinden und das Gelände sichtbar bleibt.',y=750,size=18)

    p=slide('Warum sind die Linien verschwunden?', 'Auflösung zu Aufgabe 1 · Beide Layer sind eingeschaltet',
        'Der deckende Rasterausschnitt überdeckt die Linien, wenn er oben liegt. Im Paket können Flächen ohne Höhenwerte durchsichtig sein. Bei ausgeschaltetem Gewässerlayer verschwinden alle Linien.', qgis+'#layer-organisieren\n'+credits)
    picture(p,media/'marburg-stapel.svg',175,215,1250,1250*772/1670)
    text(p,90,795,1420,44,'Gleicher Ausschnitt · HLNUG und Hessen Geodatenmanagement · Die Reihenfolge verändert nur die Darstellung.',14,MUTED,False,'CENTER')

    p=slide('Welche Zeile gehört zu dieser Linie?', 'Demonstration · Eine Gewässerlinie auswählen',
        'Ein Feature verbindet eine Geometrie mit ihren Attributen. Der südliche Abschnitt 27251 ist in Karte und Tabelle hervorgehoben. Im HTML-Beispiel wechselt die Markierung bei Wahl von 28315 zum nordwestlichen Abschnitt. In QGIS die Gegenrichtung von der Karte zur Zeile zeigen. Die Auswahlfarbe kann abweichen. 272 der 412 Abschnitte haben keinen Namen. Jeder hat eine eigene quell_id.',
        qgis+'#attributtabelle-öffnen\n'+model+'#features-und-attribute\n'+credits)
    picture(p,media/'lahn-27251.svg',96,211,470,564).Description=(
        'Die rotbraune Linie im Süden trägt die Kennung 27251. Die blaue Linie im Nordwesten trägt die Kennung 28315.')
    text(p,95,785,476,44,'HLNUG · Gewässernetz 1:25.000 · CC BY 4.0',12,MUTED,False,'CENTER')
    text(p,620,212,897,65,'Eine Linie und ihre Attribute bilden ein Feature.',21,TEAL,True)
    table(p,['quell_id','Name','Auswahl in der Karte'],
          [['27251','Lahn','Süden · ausgewählt'],['28315','Lahn','Nordwesten']],
          [205,180,505],x0=620,y=295,row_h=67,size=19,colors={0:0xA33114,1:TEAL},pad=10)
    box(p,620,362,9,64,0xB43E1D)
    text(p,620,521,907,120,'Aktivieren Sie gewaesser. Klicken Sie mit dem Auswahlwerkzeug auf eine Linie. Rechtsklick auf den Layer → Attributtabelle öffnen.',18)
    text(p,620,652,907,114,'Zeigen Sie nur ausgewählte Objekte an. Die quell_id kennzeichnet Ihren Abschnitt auch bei leerem Namen.',19)
    link(p,620,779,895,'Auf der Karte zwischen den Abschnitten wechseln',model+'#features-und-attribute',17)

    p=slide('Was steht in den Layereigenschaften?', 'Praxis · Eigenschaften vergleichen',
        'Zuerst die beiden Layer prüfen. Fragen Sie dann, welches CRS für die Kartenanzeige in Grad zu ändern ist. Stellen Sie in der Demo das Projekt kurz auf EPSG:4326. Vergleichen Sie die Statusleiste mit den Eigenschaften von gewaesser: Layer-CRS EPSG:25832 und Ausdehnung in Metern bleiben erhalten. Die Gewässer bleiben über dem Gelände ausgerichtet. Für die Zuweisung eines Layer-CRS wäre eine gesicherte Angabe zur Quelldatei nötig. Stellen Sie vor dem Speichern wieder EPSG:25832 als Projekt-CRS ein.',
        qgis+'\n'+core)
    text(p,95,217,1410,83,'Rechtsklick auf den Layer → Eigenschaften → Information',24,TEAL,True)
    table(p,['Für jeden Layer','Woran erkennen Sie das Ergebnis?'],[
        ['Datenquelle','Dateipfad und bei Gewässern die Tabelle im GeoPackage.'],
        ['Datenmodell','Vektorgeometrie oder Raster mit Zellgröße.'],
        ['Layer-CRS','Name des Bezugssystems und EPSG-Code.'],
        ['Ausdehnung','Kleinste und größte x- und y-Koordinate.']],
        [460,970],y=300,row_h=70,size=20)
    text(p,95,678,1405,59,'Vergleichen Sie beide Ausdehnungen. Die Gewässer reichen über das Raster hinaus.',18)
    text(p,95,748,1405,83,'Die Karte soll in Grad angezeigt werden. Ändern Sie das CRS des Gewässerlayers oder das des Projekts?',19,TEAL,True)

    p=slide('Was ändert sich bei der Anzeige in Grad?', 'Auflösung · Vom Kartenbild zur unveränderten Datenquelle',
        'Der Wechsel betrifft das Projekt. Die Quelle ist bereits korrekt gekennzeichnet. Die Anzeige lässt sich zurückstellen, ohne die Gewässerdaten umzuschreiben.',qgis+'#eigenschaften-und-crs-eines-layers-prüfen')
    text(p,95,224,1420,101,'Wir wechseln unten rechts das Projekt-CRS. Beim Gewässerlayer prüfen wir erneut Eigenschaften → Information.',23)
    table(p,['Wir vergleichen','Vorher','Anzeige in Grad'],[
        ['Projekt-CRS','EPSG:25832','EPSG:4326'],
        ['Layer-CRS · gewaesser','EPSG:25832','EPSG:25832'],
        ['Ostwerte im Layer','461 784–498 204 m','461 784–498 204 m']],
        [514,458,458],y=358,row_h=83,size=21,colors={0:TEAL})
    text(p,95,726,1410,106,'Die Datenquelle behält ihre Meterwerte. Stellen Sie das Projekt vor dem Speichern wieder auf EPSG:25832.',22,TEAL,True)

    p=slide('Die Karte prüfen und sichern','Aufgabe 2 · Einzelarbeit · 15 Minuten',
        'Im Abschnitt Unit 10 des Paketprotokolls stehen die beiden Dateipfade bereits. Die Kennung darf je nach Auswahl abweichen. Nach dem Neustart muss das Projekt die zwei Dateien ohne Hilfe finden.',core+'\n'+qgis+'#2-die-karte-prüfen-und-sichern')
    link(p,95,216,535,'Kurzcheckliste',core)
    link(p,625,216,780,'Schritt für Schritt mit Musterprotokoll',qgis+'#2-die-karte-prüfen-und-sichern')
    text(p,95,282,1420,78,'Öffnen Sie documentation/processing_notes.md im Texteditor bei „Unit 10“.',20,TEAL,True)
    for i,(label,body) in enumerate([
        ('Linie auswählen','Klicken Sie in gewaesser mit dem Auswahlwerkzeug auf eine Linie. Tragen Sie die quell_id der markierten Tabellenzeile bei „Vektor“ ein.'),
        ('Layer prüfen','Prüfen Sie beide Quellen unter Eigenschaften → Information. Tragen Sie bei „Datenmodelle und Layer-CRS geprüft“ je Layer Modell, EPSG-Code und Ausdehnung ein.'),
        ('Neu öffnen','Speichern Sie unit10_einstieg.qgz mit EPSG:25832. Beenden Sie QGIS und öffnen Sie das Projekt erneut. Blenden Sie die Linien aus und wieder ein. Notieren Sie das Ergebnis.')]):
        y=365+i*128
        text(p,95,y,350,74,label,20,TEAL,True)
        text(p,456,y,1060,125,body,18)
    band(p,'Im Plenum zeigen Sie Ihre Kennung und prüfen, ob das Gelände beim Umschalten sichtbar bleibt.',y=751,size=17)

    p=slide('So kann Ihr Protokoll aussehen','Auflösung zu Aufgabe 2 · Beispiel mit einem Lahnabschnitt',
        'Die quell_id gehört zur selbst gewählten Linie. Die Ausdehnung gilt jeweils für den ganzen Layer. Beide Wertebereiche sind auf volle Meter gerundet. Die Gewässer reichen über den 20 × 20 km großen Rasterausschnitt hinaus. Auch innerhalb des Rasterrahmens gibt es Zellen ohne gültigen Höhenwert. Sie können in QGIS weiß erscheinen. NoData ist keine Höhe von null Metern.',
        qgis+'#das-protokoll-vergleichen\n'+credits)
    picture(p,media/'marburg-ausdehnung.svg',88,222,482,482*816/800).Description=(
        'Das Gewässernetz reicht über den Rasterrahmen hinaus. Grün zeigt Höhenwerte. Schraffierte Bereiche enthalten keine Höhenwerte.')
    text(p,84,730,490,90,'Blau gestrichelt · Gewässernetz\nRotbraun · Raster (20 × 20 km)',16,INK,False,'CENTER')
    text(p,600,219,924,93,'Beispiel für „Vektor“ · gewaesser · quell_id 27251',20,TEAL,True)
    table(p,['Angabe','Gewässer','Geländemodell'],[
        ['Modell','Linien','Raster · 10 × 10 m'],
        ['Layer-CRS','EPSG:25832','EPSG:25832'],
        ['Ost (m)','461 784–498 204','474 000–494 000'],
        ['Nord (m)','5 608 586–5 647 018','5 619 000–5 639 000']],
        [204,355,356],x0=600,y=301,row_h=62,size=17,pad=11)
    text(p,600,628,920,95,'Die Kennung gilt für Ihre Linie. Die Ausdehnung gilt für den ganzen Layer.',19,TEAL,True)
    text(p,600,726,920,106,'Grün zeigt Zellen mit Höhenwert. Schraffierte Zellen haben keinen Wert (NoData) und erscheinen hier in QGIS weiß.',18)

    p=slide('Findet das Projekt beide Quellen wieder?', 'Auflösung zu Aufgabe 2 · Nach dem Neustart',
        'Die Karte erscheint mit beiden lokalen Layern. Ein rotes Ausrufezeichen verweist auf eine nicht erreichbare Quelle. Bei einer verdeckten Ebene müssen Häkchen und Reihenfolge geprüft werden.',qgis+'#typische-probleme\n'+credits)
    picture(p,media/'qgis-marburg.png',85,218,780,780*959/1335)
    for i,(label,body) in enumerate([
        ('Nur die Linien verschwinden','Notieren Sie das Ergebnis unter „Projekt nach erneutem Öffnen vollständig“.'),
        ('Die Linien sind verdeckt','Prüfen Sie Häkchen, Reihenfolge und Kartenausschnitt.'),
        ('Rotes Ausrufezeichen','Prüfen Sie Pfad und Dateinamen in data_raw. Verknüpfen Sie die vorhandene Quelle erneut.')]):
        y=228+i*188
        text(p,898,y,622,63,label,21,TEAL if i<2 else ORANGE,True)
        text(p,898,y+55,620,127,body,18)

    p=slide('Welche Quelle liegt auf Ihrem Rechner?', 'Datenquellen · Übergang',
        'Die Gewässerlinien und das DGM liegen im Paketordner. Der Webdienst liefert auf Anfrage ein Kartenbild. Das Zugriffsdatum hält fest, wann wir das Bild abgerufen haben. Der Datenstand kann älter sein. Quelle, Datenstand und Nutzungsbedingungen stehen in den Metadaten.',
        sources+'\nBild: assets/images/unit10/download-webdienst.svg')
    picture(p,ROOT/'assets/images/unit10/download-webdienst.svg',230,207,1140,513)
    band(p,'Gewässer und Gelände liegen im Ordner. Wie kommt die Schutzgebietskarte dazu?',y=742,size=19)

    p=slide('Was liefert ein Web Map Service?', 'Datenquellen · Gemeinsame Beobachtung',
        'Ein Web Map Service (WMS) liefert ein gerendertes Bild für den angeforderten Ausschnitt. Ein solcher Kartendienst kann zusätzlich Objektinformationen anbieten.',
        sources)
    text(p,95,237,1410,125,'Ein Web Map Service (WMS) liefert auf Anfrage ein Kartenbild für den gewählten Ausschnitt.',29,bold=True)
    card(p,85,402,695,245,'Lokale Quelle','Die Gewässer liegen als Linien im GeoPackage vor.',size=23)
    card(p,820,402,695,245,'Webdienst','Das HLNUG liefert ein Bild der Schutzgebiete.',size=23)
    text(p,95,695,1410,115,'Was erkennen Sie im Kartenbild? Welche Daten brauchen Sie, um zu prüfen, ob eine Beobachtung in einem Schutzgebiet liegt?',22,TEAL,True)

    p=slide('Schutzgebiete aus dem WMS anzeigen', 'Gemeinsame Demonstration',
        'Der HLNUG-Dienst bietet unter anderem den Layer Naturschutzgebiete an. Die Verbindungsadresse sowie die Herkunfts- und Nutzungsangaben sind im Paket dokumentiert.',
        sources)
    steps(p,[('Datenquellenverwaltung → WMS/WMTS','Nennen Sie die neue Verbindung „HLNUG Schutzgebiete Hessen“.'),
             ('Dienstadresse einfügen und verbinden','Verbinden Sie sich und laden Sie „Naturschutzgebiete“.'),
             ('Gemeinsamen Ausschnitt betrachten','Blenden Sie das DGM aus. Legen Sie die Gewässer über das Kartenbild.')],y=221,gap=145)
    address=text(p,102,679,1390,62,'Dienstadresse des HLNUG (auch in documentation/quellen.md)',22,TEAL,True)
    hyperlink(address,WMS_URL)
    text(p,102,752,1390,80,'Die Einrichtung am eigenen Gerät ist freiwillig. Im Paket finden Sie das Kartenbild unter ersatz/wms_schutzgebiete.png.',18,MUTED)

    p=slide('Was zeigt das Lahnknie bei Michelbach?', 'Auflösung · Ein Schutzgebiet im selben Kartenausschnitt',
        'Links zeigt die Schraffur im WMS-Bild die Lage des Gebiets. Rechts gehört zum Polygon die Tabellenzeile mit der Kennung NSG:358 im Layer schutzgebiete. Das Polygon ermöglicht die räumliche Auswahl von Fundorten. Diese Auswahl ist heute noch keine Aufgabe. Für neue WMS-Abfragen zählt das eigene Zugriffsdatum. Der Abruf am 14.12.2026 belegt den Zeitpunkt der Bildanforderung. Der Datenstand kann abweichen. Beide Ausschnitte reichen in EPSG:25832 von 476800 bis 479600 m Ost und von 5632000 bis 5634400 m Nord. Darstellung auf der Grundlage von Daten des Hessischen Ministeriums für Landwirtschaft und Umwelt, Weinbau, Forsten, Jagd und Heimat (HMLU). Keine rechtsverbindliche Auskunft.',
        sources+'#kurze-übung\n'+materials+'\n'+HLNUG+'\n'+WMS_URL)
    for x,label,asset,description in [
            (85,'WMS · Kartenbild','wms-lahnknie.png','Die violette Schraffur zeigt die Lage des Naturschutzgebiets.'),
            (554,'GeoPackage · Polygon','lahnknie-polygon.svg','Das grüne Polygon bildet die Grenze und die Fläche des Naturschutzgebiets im selben Ausschnitt ab.')]:
        text(p,x,215,448,60,label,20,TEAL,True,'CENTER')
        box(p,x,288,448,384,0xF2F7FA)
        picture(p,media/asset,x,288,448,384).Description=description
    text(p,85,683,917,48,'HMLU / HLNUG · WMS-Abruf 14.12.2026 · Kurspaket Marburg · EPSG:25832',13,MUTED,False,'CENTER')
    text(p,1041,215,480,100,'Wie prüfen wir, ob ein Fundort im Gebiet liegt?',21,TEAL,True)
    text(p,1041,337,480,223,'Das Bild zeigt die Lage. Für die räumliche Auswahl vergleichen wir den Fundpunkt mit dem Polygon im Layer schutzgebiete.',18)
    table(p,['quell_id','kategorie'],[['NSG:358','NSG']],[234,240],x0=1041,y=557,row_h=62,size=18,pad=11)
    text(p,92,740,1420,94,'Notieren Sie das Abrufdatum oder die Nutzung des Ersatzbilds. Falls Sie den WMS-Layer geladen haben, entfernen Sie ihn und blenden Sie das DGM wieder ein.',18,TEAL,True)

    p=slide('Was geben Sie nach der Sitzung weiter?', 'Abschluss · Vom Modell zur nutzbaren Karte',
        'Die relativen Verweise beginnen im Ordner der Projektdatei und führen in data_raw zu den beiden Quellen. Ein Öffnungstest im kopierten Ordner zeigt, ob die Verweise am neuen Ort funktionieren. Eine gespeicherte WMS-Verbindung benötigt für neue Kartenbilder zusätzlich einen erreichbaren Server.',overview+'#exit-ticket')
    text(p,95,215,1400,115,'Welche Dateien braucht jemand, um Ihre Karte zu öffnen?',27,TEAL,True)
    table(p,['Datei im Arbeitsordner','Wofür wird sie gebraucht?'],[
        ['unit10_einstieg.qgz','Ansicht, Reihenfolge und Datenpfade'],
        ['data_raw/marburg_basis.gpkg','Gewässerlinien und ihre Attribute'],
        ['data_raw/dgm_marburg_10m.tif','Höhenwerte der Rasterzellen']],
        [692,738],y=359,row_h=83,size=19)
    text(p,95,729,1415,102,'Geben Sie den ganzen Ordner marburg_geodaten weiter. Bei relativen Pfaden findet QGIS die Daten vom Projektordner aus auch am neuen Ort.',19,TEAL,True)

    p=slide('Was nehmen Sie aus Unit 10 mit?', 'Abschluss · Die drei Leitfragen',
        'Die Darstellung richtet sich nach der Frage. In QGIS werden Datenquellen als Layer kombiniert. Ein Projekt bewahrt den Arbeitsstand und die Verweise auf diese Quellen.',overview+'\n'+assignment)
    for i,(title,body) in enumerate([
        ('Modell wählen','Ein Punkt verortet die Station, eine Linie den Fluss. Ein Raster zeigt die Höhe, ein Polygon die Wasserfläche.'),
        ('Projekt prüfen','Nach dem Neustart lässt sich die Linie ein- und ausblenden. Die Zeile in der Tabelle gehört zu genau einem Abschnitt.'),
        ('Quellen kennen','Dateien liegen im Ordner. Der Schutzgebiets-WMS liefert ein Kartenbild für den gewählten Ausschnitt.')]):
        y=223+i*155
        box(p,85,y,1430,141,PALE)
        text(p,110,y+20,362,105,title,21,TEAL,True)
        text(p,493,y+15,990,120,body,19)
    link(p,92,717,530,'Zum JiTT-Auftrag für Unit 10',assignment,20)
    text(p,590,716,905,102,'Nach der Winterpause arbeiten Sie im selben Ordner mit Beobachtungspunkten weiter.',20)

    p=slide('Welche Information liefert das Modell?', 'Zum Nachlesen · Datenmodelle',
        'Einzelbeobachtungen haben Positionen, Radwege einen Verlauf, Schutzgebiete eine Fläche und Grenze. Die Skizzen im HTML zeigen die drei Geometrien im selben Koordinatengitter. Beim Waldpolygon verdeutlicht der Vergleich von 6 × 4 und 24 × 16 Zellen, wie die Zellgröße die Darstellung des Randes beeinflusst.',
        model+'#kurze-übung\n'+model+'#das-vektormodell\n'+model+'#vektor-und-raster-im-vergleich')
    table(p,['Fall','Modell','Was bleibt erhalten?'],[
        ['A · Fundort','Punkt','Fundort eines Feuersalamanders'],
        ['B · Radweg','Linie','Verlauf des Wegs'],
        ['C · Schutzgebiet','Polygon','Die Grenze umschließt die geschützte Fläche.'],
        ['D · Höhe','Raster','Jede belegte Zelle trägt einen Höhenwert.'],
        ['E · Landbedeckung','Raster','Jede Zelle trägt eine Klasse, etwa Wald.']],
        [330,265,835],y=212,row_h=78,size=20)
    text(p,93,695,1420,59,'Eine Linie zeigt den Grenzverlauf. Das Polygon erfasst auch die geschützte Fläche.',20,TEAL,True)
    link(p,93,773,668,'Punkt, Linie und Polygon im Gitter',model+'#das-vektormodell',17)
    link(p,805,773,723,'Waldgrenze im groben und feinen Raster',model+'#vektor-und-raster-im-vergleich',17)

    p=slide('Arbeitsordner und Projekt vorbereiten', 'Zum Nachlesen · Schritt 1',
        'Wie in Unit 07 erschließt die README den Aufbau. documentation/quellen.md beschreibt die Herkunft der Daten. Eigene Arbeitsschritte gehören in documentation/processing_notes.md.',
        qgis+'\n'+core)
    text(p,100,222,1400,65,'Öffnen Sie den entpackten Ordner marburg_geodaten.',27,bold=True)
    text(p,105,322,695,340,'README.md\ndata_raw/\ndocumentation/quellen.md\ndocumentation/processing_notes.md',23,TEAL,True)
    text(p,825,315,670,315,'Projekt → Neu. Klicken Sie unten rechts auf die CRS-Angabe und wählen Sie EPSG:25832. Speichern Sie als unit10_einstieg.qgz direkt im Hauptordner.',24)
    text(p,100,689,1410,118,'Wie in Unit 07 erschließt die README die Ablage. quellen.md nennt die Herkunft, processing_notes.md hält Ihre Arbeitsschritte fest.',22,TEAL,True)

    p=slide('Gewässerlayer laden', 'Zum Nachlesen · Schritt 2',
        'Das Gewässernetz stammt aus der Tabelle gewaesser des GeoPackages. Die 412 Linienfeatures sind Datensätze im Ausschnitt, keine Zählung eigenständiger Flüsse.',
        qgis+'\n'+core)
    steps(p,[('Öffnen Sie data_raw im QGIS-Browser.','Verwenden Sie den entpackten Paketordner.'),
             ('Klappen Sie marburg_basis.gpkg auf.','Doppelklicken Sie auf die Tabelle gewaesser.'),
             ('Zoomen Sie auf den Gewässerlayer.','Rechtsklick auf gewaesser → Auf Layer zoomen.')])
    band(p,'gewaesser · 412 Gewässerabschnitte · EPSG:25832',size=22)

    p=slide('Höhenraster laden', 'Zum Nachlesen · Schritt 3',
        'Das digitale Geländemodell hat 2000 × 2000 Zellen mit 10 m Kantenlänge. Die Zahlen im Raster sind Höhen in Metern. Flächen ohne Höhenwert können durchsichtig erscheinen.',
        qgis+'\n'+core)
    steps(p,[('Öffnen Sie data_raw im QGIS-Browser.','Doppelklicken Sie auf dgm_marburg_10m.tif.'),
             ('Zoomen Sie auf den Rasterlayer.','Rechtsklick auf den Rasterlayer → Auf Layer zoomen.'),
             ('Eigenschaften kurz prüfen','Raster · 2000 × 2000 · 10 m · EPSG:25832')])
    band(p,'Jetzt sind genau ein Vektorlayer und ein Rasterlayer geladen.',size=23)

    p=slide('QGIS beenden und das Projekt erneut öffnen', 'Zum Nachlesen · Funktionstest',
        'Nach dem vollständigen Beenden von QGIS liest eine neue Sitzung den gespeicherten Projektstand und die gespeicherten Datenpfade.',
        qgis+'\n'+core)
    steps(p,[('Speichern Sie unit10_einstieg.qgz.','Beide Layer sind eingeschaltet. Die Gewässerlinien liegen über dem DGM.'),
             ('Beenden Sie QGIS vollständig.','Öffnen Sie die gespeicherte Projektdatei im Hauptordner mit QGIS.'),
             ('Kontrollieren Sie den Wiederstart.','Sind die Linien über dem Höhenbild sichtbar? Blenden Sie die Gewässer aus und wieder ein.')],gap=156)
    band(p,'Beide Layer sind sichtbar und ihre Datenpfade gültig.',size=22)

    p=slide('WMS oder WFS?', 'Reserve · Datenquellen unterscheiden',
        'Ein WMS liefert Kartenbilder, ein WFS Vektorfeatures einschließlich Geometrie und Attributen.',
        sources+'\nBild: assets/images/unit10/wms-wfs.svg')
    picture(p,ROOT/'assets/images/unit10/wms-wfs.svg',120,210,380,501)
    card(p,550,245,965,200,'WMS','Kartenbild für Orientierung und Hintergrund',size=27)
    card(p,550,485,965,200,'WFS','Vektorfeatures mit Geometrien und Attributen',ORANGE,size=27)
    band(p,'Ähnlicher sichtbarer Inhalt – technisch unterschiedliche Lieferung.',size=21)

    p=slide('Materialien und Quellen', 'Reserve · zum Nachschlagen',
        'Originaldaten, Auszüge, Bildschirmaufnahme, schematischer Fluss und Kartenbild sind im HTML-Kurs beschrieben. Quellen und Lizenzen finden Sie auf der Materialseite und in documentation/quellen.md.',
        '\n'.join([overview,model,qgis,sources,assignment,core,QDOC,HLNUG,WMS_URL]))
    links=[('GeoMOER · Marburger Übungspaket und Quellen',materials),
           ('GeoMOER · QGIS-Kernpfad Unit 10',core),
           ('GeoMOER · Einführung in QGIS',qgis),
           ('GeoMOER · Datenquellen und WMS',sources),
           ('QGIS 3.44 · Benutzerhandbuch',QDOC),
           ('HLNUG · Geodienste Naturschutz',HLNUG)]
    for i,(label,url) in enumerate(links):
        sh=text(p,110,222+i*71,1380,60,label,25,TEAL,True)
        hyperlink(sh,url)
    text(p,110,676,1390,124,'QGIS 3.44.15 „Solothurn“ · GeoMOER · Universität Marburg und FB19\nGewässer · HLNUG (CC BY 4.0) · Höhen · Hessen Geodatenmanagement (dl-de/zero-2-0)\nNaturschutzgebiete · HMLU, bereitgestellt vom HLNUG · Marburger Sensorprojekt, Station 24',17,MUTED)

    p=slide('Vielen Dank für Ihre Aufmerksamkeit', 'Abschluss',
        'Geodaten · Unit 10 · Fachbereich 19, Philipps-Universität Marburg.',
        'GeoMOER · Universität Marburg, FB19 · Präsentationsvorlagen.',
        kind='closing')
    box(p,44,44,809,807,0xF7DEED)
    picture(p,FB19_IMAGE,915,350,640,640*135/394)
    text(p,100,380,700,250,'Vielen Dank für Ihre Aufmerksamkeit',41,INK)
    text(p,165,710,620,110,'Geodaten · Unit 10\nFachbereich 19 · Geographie',18,INK)


def main():
    global DOC, MASTERS
    with tempfile.TemporaryDirectory(prefix='geomoer-unit10-') as profile:
        pipe='geomoer_unit10_' + uuid.uuid4().hex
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
            legacy=desktop.loadComponentFromURL(FB19.as_uri(),'_blank',0,(prop('Hidden',True),))
            legacy_export=Path(profile)/'fb19.pptx'
            legacy.storeToURL(legacy_export.as_uri(),(prop('FilterName','Impress MS PowerPoint 2007 XML'),))
            legacy.close(True)
            (OUT/'assets').mkdir(exist_ok=True)
            with ZipFile(legacy_export) as archive:
                FB19_IMAGE.write_bytes(archive.read('ppt/media/image2.png'))
            with ZipFile(PACKAGE) as archive:
                WMS_IMAGE.write_bytes(archive.read('marburg_geodaten/ersatz/wms_schutzgebiete.png'))
            template=Path(profile)/TEMPLATE.name
            copyfile(TEMPLATE, template)
            DOC=desktop.loadComponentFromURL(template.as_uri(),'_blank',0,(prop('Hidden',True),))
            masters=DOC.getMasterPages()
            MASTERS={masters.getByIndex(i).Name:masters.getByIndex(i) for i in range(masters.Count)}
            pages=DOC.getDrawPages()
            for i in range(pages.Count-1,-1,-1):
                if i != 2:pages.remove(pages.getByIndex(i))
            DOC.DocumentProperties.Title='Unit 10 – Geodatenmodelle, QGIS und Datenquellen'
            DOC.DocumentProperties.Subject='Geodaten · Unit 10 · Präsenzlehre'
            DOC.DocumentProperties.Author='GeoMOER'
            build()
            pptx=OUT/'unit10_praesenz.pptx'
            DOC.storeAsURL(pptx.as_uri(),(prop('FilterName','Impress MS PowerPoint 2007 XML'),prop('Overwrite',True)))
            DOC.close(True)
            DOC=desktop.loadComponentFromURL(pptx.as_uri(),'_blank',0,(prop('Hidden',True),))
            assert DOC.getDrawPages().Count == len(RECORDS)
            DOC.storeToURL((OUT/'unit10_praesenz.pdf').as_uri(),(prop('FilterName','impress_pdf_Export'),prop('Overwrite',True),
                prop('FilterData',(prop('ExportNotesPages',False),prop('ExportHiddenSlides',True),prop('UseTaggedPDF',True)))))
            DOC.close(True)
            copyfile(OUT/'unit10_praesenz.pdf', ROOT/'assets/pdfs/Geodaten_Slides_Unit10.pdf')
            with (OUT/'moderation.md').open('w') as fp:
                fp.write('# Unit 10 – Erläuterungen und Quellen zu den Folien\n\n')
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


if __name__=='__main__':
    main()
