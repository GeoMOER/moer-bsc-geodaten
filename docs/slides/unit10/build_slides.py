#!/usr/bin/python3
"""Build the Unit 10 classroom deck with LibreOffice UNO (no downloads).

Run with /usr/bin/python3, which provides the distro's python3-uno package.
Text, tables and diagrams remain editable PowerPoint shapes.
"""
from pathlib import Path
import math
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


def table(page, headers, rows, widths, y=235, row_h=86, size=24, colors=None, x0=85):
    for r, values in enumerate([headers] + rows):
        x = x0
        for j, (value, width) in enumerate(zip(values, widths)):
            fill = INK if r == 0 else (WHITE if r % 2 else PALE)
            box(page, x, y + r * row_h, width - 3, row_h - 3, fill)
            color = WHITE if r == 0 else (colors.get(r - 1, INK) if colors else INK)
            text(page, x + 18, y + r * row_h + 17, width - 36, row_h - 20,
                 value, size, color, r == 0)
            x += width


def river(page, x, as_area):
    """Show the same river reach as a centreline or as a water surface."""
    box(page,x,292,690,275,PALE,GRID)
    middle=[(30,492),(152,430),(246,408),(375,445),(496,370),(654,340)]
    if as_area:
        widths=[9,16,19,23,11,8]
        upper=[(x+px,py-half) for (px,py),half in zip(middle,widths)]
        lower=[(x+px,py+half) for (px,py),half in zip(middle,widths)]
        poly(page,upper+lower[::-1],TEAL,0x83C6D9,55,True)
    else:
        poly(page,[(x+px,py) for px,py in middle],TEAL,width=115)


def raster(page,x,y,cell=64,classes=False,color_by_value=False):
    heights=[[210,214,219,224],[205,211,217,221],[201,207,213,218],[198,203,209,215]]
    landcover=['WWAS','WWAA','WAAS','WASS'] if color_by_value else ['WWAS']*4
    height_colors=[0xEAF5F7,0xC8E8E3,0xA0D1C0,0x70B29C]
    class_colors={'W':0xB8DBBF,'A':0xF5DFAB,'S':0xE7C7CA}
    for r,row in enumerate(heights):
        for c,height in enumerate(row):
            label=landcover[r][c] if classes else str(height)
            color=height_colors[c]
            if color_by_value:
                color=class_colors[label] if classes else height_colors[(height-198)//7]
            box(page,x+c*cell,y+r*cell,cell-2,cell-2,color,GRID)
            text(page,x+c*cell,y+r*cell+cell*.25,cell-2,cell*.65,label,17,INK,False,'CENTER')


def build():
    model=COURSE+'unit10-01_datenmodelle.html'
    qgis=COURSE+'unit10-02_qgigs.html'
    sources=COURSE+'unit10-03_datenquellen.html'
    assignment=COURSE+'unit10-04_assignment.html'
    overview=COURSE+'unit10-00_overview.html'
    core='https://geomoer.github.io/moer-bsc-geodaten/material/qgis-kernpfade.html#unit10'

    p=slide('Geodatenmodelle, QGIS und Datenquellen', 'Unit 10',
        'Die Sitzung verbindet Vektor- und Rastermodelle mit einem lokalen Projekt in QGIS 3.44.15 „Solothurn“. Der Arbeitsordner enthält Projektdatei, Geodaten und Dokumentation.',
        'GeoMOER · Universität Marburg, FB19 · Präsentationsvorlagen.',
        kind='title')
    picture(p,FB19_IMAGE,44,350,539,539*135/394)
    text(p,625,285,850,300,'Geodatenmodelle,\nQGIS und\nDatenquellen',44,WHITE)
    text(p,625,614,840,70,'Unit 10',28,WHITE)
    text(p,625,744,840,100,'Fachbereich 19 · Geographie\nPhilipps-Universität Marburg',19,WHITE)

    p=slide('JiTT · Rückblick auf Unit 09', 'Rückblick',
        'Die Besprechung knüpft an die tatsächlichen Rückmeldungen zu Unit 09 an.')
    sh=box(p,100,237,1400,545,PALE,GRID)
    sh.Name='JiTT Unit 09'
    text(p,180,430,1240,130,'[JiTT-Frage und Antwortverteilung\naus Unit 09]',38,TEAL,False,'CENTER')

    p=slide('Von Datenmodellen zum ersten QGIS-Projekt', 'Unit 10 · Orientierung',
        'Das Ergebnis ist ein gespeichertes Projekt, das beide lokalen Datenquellen beim erneuten Öffnen wiederfindet.',
        overview)
    picture(p,ROOT/'assets/images/unit10/hero-unit10.jpg',85,225,1430,1430/6)
    for x,label,body in [(85,'Modell wählen','Vektor und Raster\nunterscheiden'),(570,'Projekt aufbauen','Layer und Datenquellen\nprüfen'),(1055,'Ergebnis sichern','Speichern, schließen\nund erneut öffnen')]:
        card(p,x,495,460,205,label,body,size=23)
    band(p,'Verbindliches Ergebnis: unit10_einstieg.qgz öffnet beide lokalen Layer.',size=22)

    p=slide('Zwei Modelle räumlicher Wirklichkeit', 'Datenmodelle · Vergleichen',
        'Ein Vektorfeature beschreibt ein einzelnes Objekt mit Geometrie und Attributen. In einem Raster steht jeder Zelle ein Wert zu. Das Modell hängt von der Frage, dem Maßstab und den verfügbaren Daten ab.',
        model+'\nBild: assets/images/unit10/datenmodelle.svg')
    picture(p,ROOT/'assets/images/unit10/datenmodelle.svg',200,215,1200,600)

    p=slide('Wie lässt sich ein Fluss darstellen?', 'Datenmodelle · Begründung',
        'Ein Fluss kann als Linie seinen Verlauf beschreiben. Erfasst man seine Ufer als Grenze einer Fläche, lässt sich die Wasserfläche darstellen.',
        model)
    for x,as_area,label in [(85,False,'Linie'),(820,True,'Polygon')]:
        text(p,x+15,218,650,55,label,27,TEAL,True)
        river(p,x,as_area)
    text(p,100,586,1390,75,'Dasselbe Gewässer soll einmal als Linie und einmal als Fläche dargestellt werden.',24)
    text(p,100,684,1390,129,'Zu zweit · 1 Minute: Nennen Sie für jede Darstellung eine Frage, die sich mit ihr beantworten lässt.',25,TEAL,True)

    p=slide('Vom Fluss zur Rasterzelle', 'Auflösung · Vektor und Raster',
        'Die Flusslinie gibt den Verlauf an. Ein Polygon zeigt die Ausdehnung zwischen den Ufern. In einem Raster kann ein Zellwert beispielsweise eine Höhe in Metern oder eine Landbedeckungsklasse bezeichnen.',
        model)
    text(p,90,213,1420,87,'Die Linie zeigt, wo der Fluss verläuft. Das Polygon zeigt, welche Fläche zwischen den Ufern vom Wasser bedeckt ist.',24,TEAL,True)
    text(p,110,334,660,57,'Geländehöhe in Metern',25,bold=True)
    raster(p,150,410,67,color_by_value=True)
    text(p,820,334,660,57,'Landbedeckung je Zelle',25,bold=True)
    raster(p,870,410,67,classes=True,color_by_value=True)
    text(p,820,695,670,84,'W = Wald · A = Acker · S = Siedlung',20)
    text(p,110,695,670,84,'Beispielwerte in einem regelmäßigen Gitter',20)

    p=slide('Welches Modell passt zu welcher Frage?', 'Partnerarbeit · Datenmodelle',
        'Die Modellauswahl folgt der Information, die die jeweilige Frage verlangt.',
        model)
    table(p,['Fall','Was möchten Sie darstellen?'],[
        ['A','Die Fundorte einzelner Feuersalamander.'],['B','Den Verlauf der Radwege in Marburg.'],
        ['C','Die Fläche eines Schutzgebiets mit ihrer Grenze.'],['D','Die Geländehöhe überall im Ausschnitt.'],
        ['E','Die Landbedeckungsklasse für jede Zelle eines Satellitenbildes.']],
        [205,1225],y=214,row_h=70,size=21)
    text(p,90,661,1420,150,'Zu zweit · 2 Minuten: Ordnen Sie A–E Punkt, Linie, Polygon oder Raster zu. Begründen Sie C und D in je einem Satz.',24,TEAL,True)

    p=slide('Welche Information liefert das Modell?', 'Auflösung · Datenmodelle',
        'Einzelbeobachtungen haben Positionen, Radwege einen Verlauf, Schutzgebiete eine Fläche und Grenze. Höhenwerte und Landbedeckungsklassen können als Zellwerte vorliegen.',
        model)
    table(p,['Fall','Modell','Was bleibt erhalten?'],[
        ['A · Fundort','Punkt','Position einer Beobachtung'],
        ['B · Radweg','Linie','Verlauf des Wegs'],
        ['C · Schutzgebiet','Polygon','Die Grenze umschließt die geschützte Fläche.'],
        ['D · Höhe','Raster','Jede belegte Zelle trägt einen Höhenwert.'],
        ['E · Landbedeckung','Raster','Jede Zelle trägt eine Klasse, etwa Wald.']],
        [330,265,835],y=212,row_h=78,size=20)
    band(p,'Eine Linie zeigt den Grenzverlauf. Das Polygon erfasst auch die geschützte Fläche.',y=720,size=20)

    p=slide('Projekt, Layer und Datenquelle', 'QGIS · Begriffe unterscheiden',
        'Die QGZ-Datei speichert unter anderem Projekt-CRS, Layerreihenfolge, Darstellungsregeln, Kartenausschnitt und Verweise auf Datenquellen.',
        qgis+'\nBild: assets/images/unit10/projekt-layer-datei.svg\n'+QDOC+'introduction/project_files.html')
    picture(p,ROOT/'assets/images/unit10/projekt-layer-datei.svg',210,215,1180,507)
    band(p,'Projektdatei und Geodatendateien gehören zusammen – sind aber nicht dasselbe.',size=21)

    p=slide('Warum fehlen die Layer?', 'Abstimmung · Projekt weitergeben',
        'Im Beispiel liegen die beiden lokalen Geodatendateien außerhalb der QGZ-Datei.',
        qgis)
    text(p,110,220,1380,110,'Sie kopieren nur unit10_einstieg.qgz.\nAuf dem anderen Rechner fehlen die Layer.',29,bold=True)
    steps(p,[('A · Die qgz-Datei enthält automatisch alle Daten.',''),
             ('B · Die gespeicherten Datenpfade sind nicht erreichbar.',''),
             ('C · QGIS hat beim Kopieren die Geometrien gelöscht.','')],y=385,gap=100)
    band(p,'30 Sekunden allein: Wählen Sie A, B oder C und begründen Sie.',size=24)

    p=slide('Projekt und Daten gemeinsam erhalten', 'Auflösung · Dateipfade',
        'Relative Pfade können auf einem anderen Rechner weiterhin funktionieren, wenn die Dateien zusammen mit dem Projekt an der erwarteten relativen Position liegen.',
        qgis)
    steps(p,[('Antwort B: Die Quellen sind nicht erreichbar.','Das Projekt speichert Verweise auf Speicherorte.'),
             ('Arbeitsordner zusammenhalten','data_raw, documentation und Projekt nicht getrennt verschieben.'),
             ('Projekt erneut öffnen','Beide Layer müssen ohne Pfadreparatur erreichbar sein.')])
    band(p,'Speichern allein genügt nicht: Wiederöffnen und kontrollieren.',size=24)

    p=slide('Orientierung in QGIS 3.44.15', 'QGIS · Orientierung',
        'In QGIS 3.44.15 lassen sich Datenquellen im Browser öffnen. Die aktivierten Layer und ihre Reihenfolge bestimmen die Inhalte der Kartenansicht. Die Anordnung der Bedienfelder kann je nach Installation variieren.',
        qgis+'\nBild: assets/images/unit10/qgis-oberflaeche.svg\n'+QDOC+'introduction/qgis_gui.html')
    picture(p,ROOT/'assets/images/unit10/qgis-oberflaeche.svg',275,210,1050,588)

    p=slide('Unser verbindlicher Praxisweg', 'Praxis · Ziel und Reihenfolge',
        'Das Marburger Übungspaket enthält die lokale Vektor- und Rasterquelle. Für die spätere WMS-Demonstration ist ein Bild im Paket enthalten.',
        core)
    steps(p,[('Projekt speichern','unit10_einstieg.qgz im Hauptordner'),
             ('Zwei lokale Layer laden und prüfen','gewaesser + dgm_marburg_10m.tif'),
             ('Speichern, schließen, erneut öffnen','Beide Quellen ohne Reparatur erreichbar')])
    package_link=text(p,180,646,1270,65,'Marburger Übungspaket herunterladen (.zip) und entpacken',21,TEAL,True)
    hyperlink(package_link,'https://geomoer.github.io/moer-bsc-geodaten/assets/data/marburg/marburg_geodaten.zip')
    band(p,'Fertig heißt: Das Projekt öffnet Gewässerlayer und DGM erneut.',size=23)

    p=slide('Arbeitsordner und Projekt vorbereiten', 'Praxis · Schritt 1',
        'Wie in Unit 07 erschließt die README den Aufbau. documentation/quellen.md beschreibt die Herkunft der Daten. Eigene Arbeitsschritte gehören in documentation/processing_notes.md.',
        qgis+'\n'+core)
    text(p,100,222,1400,65,'Öffnen Sie den entpackten Ordner marburg_geodaten.',27,bold=True)
    text(p,105,322,695,340,'README.md\ndata_raw/\ndocumentation/quellen.md\ndocumentation/processing_notes.md',23,TEAL,True)
    text(p,825,315,670,315,'Projekt → Neu. Klicken Sie unten rechts auf die CRS-Angabe und wählen Sie EPSG:25832. Speichern Sie als unit10_einstieg.qgz direkt im Hauptordner.',24)
    text(p,100,689,1410,118,'Wie in Unit 07 erschließt die README die Ablage. quellen.md nennt die Herkunft, processing_notes.md hält Ihre Arbeitsschritte fest.',22,TEAL,True)

    p=slide('Gewässerlayer laden', 'Praxis · Schritt 2',
        'Das Gewässernetz stammt aus der Tabelle gewaesser des GeoPackages. Die 412 Linienfeatures sind Datensätze im Ausschnitt, keine Zählung eigenständiger Flüsse.',
        qgis+'\n'+core)
    steps(p,[('Öffnen Sie im Browser den Ordner data_raw.','Verwenden Sie den entpackten Paketordner.'),
             ('Klappen Sie marburg_basis.gpkg auf.','Doppelklicken Sie auf die Tabelle gewaesser.'),
             ('Zoomen Sie auf den Gewässerlayer.','Rechtsklick auf gewaesser → Auf Layer zoomen.')])
    band(p,'Kontrollwert: gewaesser · 412 Linienfeatures · EPSG:25832',size=22)

    p=slide('Höhenraster laden', 'Praxis · Schritt 3',
        'Das digitale Geländemodell hat 2000 × 2000 Zellen mit 10 m Kantenlänge. Die Zahlen im Raster sind Höhen in Metern. Flächen ohne Höhenwert können durchsichtig erscheinen.',
        qgis+'\n'+core)
    steps(p,[('Öffnen Sie data_raw im QGIS-Browser.','Doppelklicken Sie auf dgm_marburg_10m.tif.'),
             ('Zoomen Sie auf den Rasterlayer.','Rechtsklick auf den Rasterlayer → Auf Layer zoomen.'),
             ('Eigenschaften kurz prüfen','Raster · 2000 × 2000 · 10 m · EPSG:25832')])
    band(p,'Jetzt sind genau ein Vektorlayer und ein Rasterlayer geladen.',size=23)

    p=slide('Verdeckt heißt nicht gelöscht', 'Praxis · Layerreihenfolge',
        'Ein deckendes Raster über den Linien kann deren Darstellung verdecken. Ein Umordnen im Layer-Bereich lässt die Geodaten unverändert.',
        qgis+'\nBild: assets/images/unit10/layerreihenfolge.svg')
    picture(p,ROOT/'assets/images/unit10/layerreihenfolge.svg',115,210,425,499)
    card(p,600,240,915,205,'Im Layer-Bereich','gewaesser nach oben\ndgm_marburg_10m darunter',size=27)
    card(p,600,485,915,205,'Kontrollfrage','Sind beide Layer vorhanden und sinnvoll sichtbar?',ORANGE,size=25)
    band(p,'Die Reihenfolge ändert die Darstellung – nicht die Daten.',size=23)

    p=slide('Beide Layer kurz bedienen', 'Praxis · Karte und Layer',
        'Verschwindet beim Ausblenden des Gewässerlayers nur die Linienzeichnung und beim Ausblenden des DGM nur das Höhenbild, lassen sich die beiden Informationsebenen in der Karte unterscheiden.',
        qgis+'\n'+core)
    steps(p,[('Sichtbarkeit testen','Gewässer und DGM einzeln ein- und ausblenden.'),
             ('Gemeinsamen Ausschnitt wählen','Zoomen Sie auf den Rasterlayer. Schalten Sie beide Layer wieder ein.'),
             ('Ansicht kontrollieren','Sehen Sie Gewässerlinien über dem Höhenbild?')])
    band(p,'Zwischenstand: beide Layer geladen, sichtbar und als Modell erkannt.',size=22)

    p=slide('Feature und Tabellenzeile verbinden', 'Praxis · Vektordaten prüfen',
        'Beim Gewässerlayer gehört zu jeder Feature-Geometrie genau eine Tabellenzeile. Das Feld quell_id enthält die Kennung aus der Quelle. Der Wert hängt vom ausgewählten Gewässerfeature ab.',
        qgis)
    text(p,96,226,1410,98,'Wählen Sie in gewaesser eine Linie aus und finden Sie ihre Zeile in der Tabelle.',26,bold=True)
    steps(p,[('Ein Feature auswählen','Aktivieren Sie gewaesser. Klicken Sie mit dem Auswahlwerkzeug auf eine Linie.'),
             ('Zugehörige Zeile finden','Rechtsklick auf gewaesser → Attributtabelle öffnen. Zeigen Sie die Auswahl an.'),
             ('Ergebnis festhalten','Lesen Sie die quell_id der markierten Zeile ab. Ein Beispiel ist 23608 beim Mühlgraben.')],y=348,gap=151)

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
    text(p,95,748,1405,83,'Die Karte soll in Grad angezeigt werden. Welches CRS ändern Sie: das des Gewässerlayers oder das des Projekts?',19,TEAL,True)

    p=slide('Kontrollen dokumentieren', 'Praxis · processing_notes.md',
        'Projekt, Datenquelle, Modell, Layer-CRS und räumliche Ausdehnung werden für den späteren Wiedergebrauch im Paketprotokoll dokumentiert.',
        qgis+'\n'+core)
    text(p,95,215,1410,88,'Öffnen Sie documentation/processing_notes.md im Texteditor und ergänzen Sie den Abschnitt „Unit 10“.',24,bold=True)
    table(p,['Layer','Quelle','Modell und CRS'],[
        ['Gewässer','data_raw/marburg_basis.gpkg, Tabelle gewaesser','Linienvektor, EPSG:25832'],
        ['DGM','data_raw/dgm_marburg_10m.tif','Höhenraster, EPSG:25832']],
        [265,660,505],y=333,row_h=108,size=20)
    text(p,95,678,1410,125,'Tragen Sie bei „Datenmodelle und Layer-CRS geprüft“ auch die ausgelesenen Ausdehnungen ein. Lassen Sie das Ergebnis des Öffnungstests noch frei.',21,TEAL,True)

    p=slide('QGIS beenden und das Projekt erneut öffnen', 'Praxis · Funktionstest',
        'Nach dem vollständigen Beenden von QGIS liest eine neue Sitzung den gespeicherten Projektstand und die gespeicherten Datenpfade.',
        qgis+'\n'+core)
    steps(p,[('Speichern Sie unit10_einstieg.qgz.','Beide Layer sind eingeschaltet. Die Gewässerlinien liegen über dem DGM.'),
             ('Beenden Sie QGIS vollständig.','Öffnen Sie die gespeicherte Projektdatei im Hauptordner mit QGIS.'),
             ('Kontrollieren Sie den Wiederstart.','Sind die Linien über dem Höhenbild sichtbar? Blenden Sie die Gewässer aus und wieder ein.')],gap=156)
    band(p,'Erwartet: Beide Layer sind sichtbar, ihre Datenpfade sind gültig.',size=22)

    p=slide('Nach dem Öffnen fehlt ein Layer', 'Praxis · Fehlerdiagnose',
        'In diesem Fall kann QGIS eine bereits im Projekt verzeichnete Datenquelle nicht finden.',
        qgis)
    text(p,115,255,250,250,'!',110,ORANGE,True,'CENTER')
    text(p,430,245,1050,185,'Ein Layer ist nach dem Öffnen\nnicht erreichbar.',35,bold=True)
    steps(p,[('A · Datenpfad und Dateiname prüfen',''),('B · Ein zufälliges CRS zuweisen',''),('C · Den Layer sofort neu erzeugen','')],y=475,gap=85)
    band(p,'30 Sekunden zu zweit: Wählen Sie A, B oder C und begründen Sie.',size=23)

    p=slide('Ablage prüfen – dann Ergebnis sichern', 'Auflösung · Öffnungstest',
        'Nach einer Änderung des Datenpfads zeigt ein weiterer Öffnungstest, ob QGIS den gespeicherten Arbeitsstand einschließlich beider Quellen wiederherstellen kann.',
        qgis+'\n'+core)
    steps(p,[('Antwort A: Datenpfad prüfen','Sind data_raw und Dateien am erwarteten Ort?'),
             ('Falls nötig: Pfad reparieren','Die vorhandene Datei am richtigen Speicherort zuweisen.'),
             ('Öffnungstest protokollieren','Notieren Sie, ob beide Layer beim Wiederöffnen sichtbar waren.')])
    band(p,'Kernpfad fertig: Gewässerlayer und DGM öffnen ohne Pfadreparatur.',size=21)

    p=slide('Welche Quelle liegt auf Ihrem Rechner?', 'Datenquellen · Übergang',
        'Ein Download liegt lokal vor. Ein Webdienst antwortet auf einzelne Anfragen über das Netzwerk. Datenstand, Quelle und Nutzungsbedingungen gehören bei beiden zur Dokumentation.',
        sources+'\nBild: assets/images/unit10/download-webdienst.svg')
    picture(p,ROOT/'assets/images/unit10/download-webdienst.svg',200,215,1200,540)
    band(p,'Das lokale Projekt funktioniert bereits – jetzt folgt die WMS-Demo.',size=22)

    p=slide('Was liefert ein Web Map Service?', 'Datenquellen · Gemeinsame Beobachtung',
        'Ein Web Map Service (WMS) liefert ein gerendertes Bild für den angeforderten Ausschnitt. Ein solcher Kartendienst kann zusätzlich Objektinformationen anbieten.',
        sources)
    text(p,95,237,1410,125,'Ein Web Map Service (WMS) liefert auf Anfrage ein Kartenbild für den gewählten Ausschnitt.',29,bold=True)
    card(p,85,402,695,245,'Lokale Quelle','Die Gewässer liegen als Linien im GeoPackage vor.',size=23)
    card(p,820,402,695,245,'Webdienst','Das HLNUG liefert ein Bild der Schutzgebiete.',size=23)
    text(p,95,695,1410,115,'Zu zweit während der Demo: Was zeigt das Kartenbild? Welche Daten brauchen Sie für die Analyse einzelner Objekte? Antworten Sie in zwei Sätzen.',22,TEAL,True)

    p=slide('Schutzgebiete aus dem WMS anzeigen', 'Gemeinsame Demonstration',
        'Der HLNUG-Dienst bietet unter anderem den Layer Naturschutzgebiete an. Die Verbindungsadresse sowie die Herkunfts- und Nutzungsangaben sind im Paket dokumentiert.',
        sources)
    steps(p,[('Datenquellenverwaltung → WMS/WMTS','Neue Verbindung: HLNUG Schutzgebiete Hessen.'),
             ('Dienstadresse einfügen und verbinden','Wählen Sie den Layer Naturschutzgebiete und fügen Sie ihn hinzu.'),
             ('Gemeinsamen Ausschnitt betrachten','Legen Sie den WMS zwischen die Gewässerlinien und das DGM.')],y=221,gap=145)
    link=text(p,102,679,1390,62,'Dienstadresse des HLNUG (auch in documentation/quellen.md)',22,TEAL,True)
    hyperlink(link,WMS_URL)
    text(p,102,754,1390,72,'Am eigenen Gerät ist die WMS-Einrichtung freiwillig.',21,MUTED)

    p=slide('Was können Sie im Kartenbild untersuchen?', 'Auflösung · Online und mit Ersatzmaterial',
        'Die vorbereitete WMS-Abbildung und der gespeicherte Capabilities-Auszug beziehen sich auf den im Paket dokumentierten Abruf. Eine lokale Linie kann als Feature ausgewählt werden. Im WMS-Kartenbild ist dieselbe Art geometrischer Auswertung nicht verfügbar.',
        sources+'\nErsatzbild aus assets/data/marburg/marburg_geodaten.zip')
    box(p,85,226,475,475,PALE,GRID)
    picture(p,WMS_IMAGE,98,239,449,449)
    text(p,85,711,500,91,'HLNUG · Naturschutzgebiete\nKartenbild aus dem Übungspaket',17,MUTED)
    text(p,605,230,900,77,'Eine mögliche Antwort',26,TEAL,True)
    text(p,605,320,900,212,'Das WMS-Bild zeigt die Lage der Naturschutzgebiete. Ihre Grenzen lassen sich im lokalen Layer schutzgebiete an den zwölf Polygonen mit kategorie = NSG untersuchen.',25)
    text(p,605,565,900,215,'Zum Nachschlagen: ersatz/wms_schutzgebiete.png, ersatz/wms_capabilities.xml und documentation/quellen.md. Im Protokoll Abrufdatum oder Offline-Ersatz vermerken.',21)

    p=slide('Exit-Ticket: Was speichert Ihr Projekt?', 'Abschluss · Ohne Nachschlagen',
        'Das Exit-Ticket greift die Projektdatei und die Quellen des eigenen Öffnungstests auf.',
        overview)
    text(p,100,249,1400,99,'Sie möchten einer anderen Person Ihre Karte weitergeben.',29,bold=True)
    text(p,100,403,1390,195,'Was steckt in unit10_einstieg.qgz, und welche Dateien braucht die andere Person, damit sie Gewässer und Höhenmodell sehen kann?',32)
    band(p,'1 Minute zu zweit: Formulieren Sie ohne Nachschlagen eine kurze Antwort.',size=22)

    p=slide('Was gehört zum vollständigen Arbeitsordner?', 'Auflösung · Nachbereitung',
        'Die Projektdatei enthält Darstellungsregeln und Verweise. Die eigentlichen Gewässergeometrien und Rasterwerte liegen in den Dateien im Datenordner. Die einzige Übungsaufgabe sind die JiTT-Fragen zu Unit 10.',
        assignment)
    text(p,100,217,1400,72,'Eine mögliche Antwort',26,TEAL,True)
    text(p,100,298,1400,219,'Das QGIS-Projekt speichert die Ansicht, die Layerreihenfolge und die Pfade. Die Gewässerlinien liegen in marburg_basis.gpkg, die Höhen in dgm_marburg_10m.tif. Geben Sie den Arbeitsordner mit seiner Struktur weiter.',26,bold=True)
    card(p,85,530,695,200,'Nachbereitung','Beantworten Sie die JiTT-Fragen zu Unit 10 in ILIAS.',size=22)
    card(p,820,530,695,200,'Unit 11','Nach der Winterpause arbeiten Sie im selben Ordner mit Beobachtungspunkten weiter.',size=21)
    link=text(p,101,762,1400,55,'Zur Übungsaufgabe auf der Kursseite',21,TEAL,True)
    hyperlink(link,assignment)

    p=slide('WMS oder WFS?', 'Reserve · Datenquellen unterscheiden',
        'Ein WMS liefert Kartenbilder, ein WFS Vektorfeatures einschließlich Geometrie und Attributen.',
        sources+'\nBild: assets/images/unit10/wms-wfs.svg')
    picture(p,ROOT/'assets/images/unit10/wms-wfs.svg',120,210,380,501)
    card(p,550,245,965,200,'WMS','Kartenbild für Orientierung und Hintergrund',size=27)
    card(p,550,485,965,200,'WFS','Vektorfeatures mit Geometrien und Attributen',ORANGE,size=27)
    band(p,'Ähnlicher sichtbarer Inhalt – technisch unterschiedliche Lieferung.',size=21)

    p=slide('Materialien und Quellen', 'Reserve · zum Nachschlagen',
        'Die Kursabbildungen stellen fachliche Zusammenhänge schematisch dar. Das WMS-Ersatzbild stammt aus dem Marburger Übungspaket.',
        '\n'.join([overview,model,qgis,sources,assignment,core,QDOC,HLNUG,WMS_URL]))
    links=[('GeoMOER · Überblick Unit 10',overview),
           ('GeoMOER · QGIS-Kernpfad Unit 10',core),
           ('GeoMOER · Einführung in QGIS',qgis),
           ('GeoMOER · Datenquellen und WMS',sources),
           ('QGIS 3.44 · Benutzerhandbuch',QDOC),
           ('HLNUG · Geodienste Naturschutz',HLNUG)]
    for i,(label,url) in enumerate(links):
        sh=text(p,110,222+i*71,1380,60,label,25,TEAL,True)
        hyperlink(sh,url)
    text(p,110,676,1390,124,'Paketstand: 08.09.2026 · Kursversion: QGIS 3.44.15 „Solothurn“\nLayout: Universität-Marburg-Vorlage · Titel-/Abschlussbild: FB19-Vorlage\nLehrabbildungen: vorhandene SVGs der Unit 10',17,MUTED)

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
            DOC=desktop.loadComponentFromURL(TEMPLATE.as_uri(),'_blank',0,(prop('Hidden',True),))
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
