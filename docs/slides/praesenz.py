"""Shared Marburg presentation template and export for Units 12–14."""
from pathlib import Path
import importlib.util
import shutil
import subprocess
import tempfile
import time
import uuid
from zipfile import ZipFile

import uno

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT/'slides/Vorlagen/präs_ms02_powerpoint_de.pptx'
FB19 = ROOT/'slides/Vorlagen/fb19-praesentationsvorlage_16-9-format.pot'
SITE = 'https://geomoer.github.io/moer-bsc-geodaten/'
RECORDS = []

spec = importlib.util.spec_from_file_location('unit10_slide_helpers', ROOT/'slides/unit10/build_slides.py')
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
             f'Universität Marburg | Fachbereich 19 · Geographie | Geodaten · Unit {UNIT}', 10, MUTED)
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


def page(title, section, note, number=3):
    return slide(title, section, note, SITE + f'unit{UNIT}/' + PAGES[number])


def rows(p, items, highlight='', task=False):
    for i, (head, detail) in enumerate(items):
        y = 220 + 160*i
        box(p, 85, y, 61, 61, TEAL, ellipse=True)
        text(p, 85, y+7, 61, 48, str(i+1), 25, WHITE, True, 'CENTER')
        text(p, 180, y, 1320, 52, head, 27, bold=True)
        text(p, 180, y+56, 1320, 100, detail, 22, MUTED)
    if highlight:
        band(p, highlight, y=710, size=21)
    if task:
        hyperlink(text(p, 95, 797, 620, 42, 'Anleitung mit allen Schritten', 17, TEAL, True),
                  SITE + f'unit{UNIT}/' + PAGES[task])
        hyperlink(text(p, 965, 797, 525, 42, 'Kurzweg · Unit '+str(UNIT), 17, TEAL, True),
                  SITE + f'material/qgis-kernpfade.html#unit{UNIT}')


def explain(title, section, items, highlight, number=3, task=False):
    p = page(title, section, '\n'.join(f'{a}. {b}' for a, b in items), number)
    rows(p, items, highlight, number if task else False)


def pair(title, section, left, right, summary, number=3):
    p = page(title, section, left[1]+' '+right[1], number)
    for x, (heading, detail), color in [(85,left,TEAL), (805,right,ORANGE)]:
        card(p, x, 232, 690, 427, heading, detail, color, size=23)
    band(p, summary, y=708, size=22)


def matrix(title, section, headers, items, widths, summary, number=3):
    p = page(title, section, '\n'.join(' · '.join(r) for r in items), number)
    table(p, headers, items, widths, row_h=86, size=21)
    band(p, summary, y=710, size=22)


def graphic(title, section, asset, heading, detail, number=1, unit=None):
    import re
    path = ROOT / f'assets/images/unit{unit or UNIT}/{asset}.svg'
    w, h = map(float, re.search('viewBox="0 0 ([0-9]+) ([0-9]+)"', path.read_text()).groups())
    p = page(title, section, detail, number)
    height = min(595, 1010*h/w)
    width = height*w/h
    picture(p, path, 90, 218+(595-height)/2, width, height)
    card(p, 140+width, 245, 1370-width, 510, heading, detail, size=22)


def opening(title):
    p = slide('Arbeiten mit Geodaten – '+title, f'Unit {UNIT}', title,
              SITE + f'unit{UNIT}/' + PAGES[0], kind='title')
    picture(p, FB19_IMAGE, 44, 350, 539, 539*135/394)
    text(p, 625, 285, 850, 300, 'Arbeiten mit Geodaten\n– '+title, 35, WHITE)
    text(p, 625, 614, 840, 70, f'Unit {UNIT}', 28, WHITE)
    text(p, 625, 744, 840, 100, 'Fachbereich 19 · Geographie\nPhilipps-Universität Marburg', 19, WHITE)


def roadmap(today, after, questions):
    p = page('Wo stehen wir heute im Kurs?', 'Kursfahrplan', today+' · '+after, 0)
    picture(p, ROOT/f'assets/images/unit{UNIT}/Overview_Unit11-14.png', 85, 215, 1040, 585)
    box(p, 1167, 265, 8, 213, ORANGE)
    text(p, 1195, 264, 325, 60, f'Heute · Unit {UNIT}', 23, ORANGE, True)
    text(p, 1195, 330, 325, 180, today, 21, bold=True)
    text(p, 1195, 555, 325, 55, f'Danach · Unit {UNIT+1}', 19, MUTED, True)
    text(p, 1195, 616, 325, 160, after, 20, MUTED)
    p = page(f'Drei Leitfragen für Unit {UNIT}', 'Orientierung', '\n'.join(questions), 0)
    steps(p, [(q, '') for q in questions], y=270, gap=163)


def closing(deadline):
    pair('Ihre Aufgaben in ILIAS', 'Je Test ein Versuch mit höchstens 30 Minuten',
         ('Studienleistung', f'Test Unit {UNIT} · zehn JiTT-Fragen\nUnbenotet, ab 50 % bestanden.\n\nBis Sonntag, {deadline} 2027, 23:59 Uhr.'),
         ('Prüfungsleistung', 'Portfolio-Test 4 nach Termin 14. Er umfasst die Termine 12 bis 14 einschließlich 13.\n\nBis Sonntag, 7. Februar 2027, 23:59 Uhr.'),
         'Planen Sie für beide Tests jeweils einen eigenen Versuch ein.', 4)
    p = slide('Vielen Dank für Ihre Aufmerksamkeit', 'Abschluss', 'Arbeiten mit Geodaten',
              SITE + f'unit{UNIT}/' + PAGES[0], kind='closing')
    box(p, 44, 44, 809, 807, 0xF7DEED)
    picture(p, FB19_IMAGE, 915, 350, 640, 640*135/394)
    text(p, 100, 380, 700, 250, 'Vielen Dank für Ihre Aufmerksamkeit', 41, INK)
    text(p, 165, 710, 620, 110, f'Geodaten · Unit {UNIT}\nFachbereich 19 · Geographie', 18, INK)


def main(unit, title, build):
    global DOC, MASTERS, UNIT, OUT, PAGES, FB19_IMAGE
    UNIT = unit
    OUT = ROOT / f'slides/unit{unit}'
    FB19_IMAGE = OUT/'assets/fb19-marburg-europa.png'
    PAGES = [f.stem+'.html' for f in sorted((ROOT/f'units/_unit{unit}').glob('*.md'))]
    RECORDS.clear()
    with tempfile.TemporaryDirectory(prefix=f'geomoer-unit{unit}-') as profile:
        pipe = f'geomoer_unit{unit}_' + uuid.uuid4().hex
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
            DOC.DocumentProperties.Title = f'Unit {unit} – {title}'
            DOC.DocumentProperties.Subject = f'Geodaten · Unit {unit} · Präsenzlehre'
            DOC.DocumentProperties.Author = 'GeoMOER'
            build()
            pptx = OUT/f'unit{unit}_praesenz.pptx'
            DOC.storeAsURL(pptx.as_uri(), (prop('FilterName', 'Impress MS PowerPoint 2007 XML'), prop('Overwrite', True)))
            DOC.close(True)
            DOC = desktop.loadComponentFromURL(pptx.as_uri(), '_blank', 0, (prop('Hidden', True),))
            base.DOC = DOC
            assert DOC.getDrawPages().Count == len(RECORDS)
            DOC.storeToURL((OUT/f'unit{unit}_praesenz.pdf').as_uri(), (prop('FilterName', 'impress_pdf_Export'), prop('Overwrite', True),
                prop('FilterData', (prop('ExportNotesPages', False), prop('ExportHiddenSlides', True), prop('UseTaggedPDF', True)))))
            DOC.close(True)
            shutil.copyfile(OUT/f'unit{unit}_praesenz.pdf', ROOT/f'assets/pdfs/Geodaten_Slides_Unit{unit}.pdf')
            with (OUT/'moderation.md').open('w') as fp:
                fp.write(f'# Unit {unit} – Erläuterungen und Quellen zu den Folien\n\n')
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
