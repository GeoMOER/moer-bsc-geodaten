#!/usr/bin/python3
"""Build the Unit 14 classroom deck and matching PDF with LibreOffice UNO."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from praesenz import (ROOT, SITE, TEAL, ORANGE, INK, MUTED, page, picture, text, band,
                       hyperlink, graphic, explain, matrix, pair, opening, roadmap, closing, main)

TITLE = 'Karten und Geo-Workflow'


def build():
    opening(TITLE)
    pair('JiTT zu Unit 13 · Rückblick', 'Offene Fragen · Eine Höhe für jede Meldung?',
         ('5012616638', 'Das DGM liefert 291,8 m. Wie passt diese Nachkommastelle zu einer 10 m breiten Rasterzelle und 25 m Ortsunsicherheit?'),
         ('5012778768', 'Die Tabellenzeile zeigt NULL. Würde ein Punkt in der niedrigsten Höhenklasse diesen Befund korrekt darstellen?'),
         'Welche Fragen sind beim Test zu Unit 13 offen geblieben?', 0)
    matrix('Welche Zeilen kommen auf die Karte?', 'Rückblick · Auflösung',
           ['Bestand', 'Anzahl', 'Bedeutung'],
           [['gbif_mit_hoehe', '56', 'Alle geprüften Nachweise'],
            ['Fehlende Höhe', '21', 'NULL bleibt unbekannt'],
            ['Gültige Zellwerte', '35', 'Gelände an der gemeldeten Position'],
            ['Verschiedene Positionen', '34', 'Zwei Meldungen liegen übereinander']],
           [507,211,712], '35 Meldungen mit Höhe. Wir zählen die Zeilen.', 0)
    roadmap(TITLE, 'Ergebnisse zusammenführen',
            ['Wie werden Höhen auf einer Punktkarte lesbar?', 'Wie beeinflussen Klassengrenzen das Kartenbild?', 'Was muss die exportierte Karte erklären?'])
    explain('Was Sie am Ende können', 'Lernziele · Von der Höhenangabe zur Karte',
            [('Höhen lesbar machen', 'Sie wählen eine passende Farbskala und vergleichen gleiche Intervalle und Quantile bei fünf Klassen.'),
             ('Eine Karte für andere gestalten', 'Sie passen Titel, Methodenangabe und Legende an. Sie kontrollieren Maßstab, Quellen, PDF und PNG.'),
             ('Eine Aussage begründen', 'Sie dokumentieren Ihre Entscheidung, übernehmen eine Rückmeldung und erklären, was die Karte offenlässt.')],
            'Ergebnis · eine lesbare A4-Karte und ein nachvollziehbares Protokoll.', 0)
    pair('Welche Frage beantwortet die Karte?', 'Feuersalamander bei Marburg · A4 quer',
         ('Kartenfrage', 'Wo liegen die dokumentierten Feuersalamandernachweise bei Marburg und welche Geländehöhen sind ihnen zugeordnet?'),
         ('Zielgruppe', 'Fachlich interessierte Personen kennen den Datensatz noch nicht. Sie müssen die Bedeutung eines Punktes und seiner Farbe erkennen.'),
         'Ein Punkt steht für eine Meldung. Die Farbe steht für die Geländehöhe.', 1)
    graphic('Welche Farben zeigen eine Reihenfolge?', 'Symbolisierung · Von niedrigen zu hohen Werten',
            'farbpaletten', 'Höhen ordnen', 'Helle bis dunkle Farbtöne zeigen eine Reihenfolge. Eine dünne Kontur hält auch helle Punkte vor dem Gelände sichtbar.')
    graphic('Was soll zuerst auffallen?', 'Visuelle Hierarchie · Hauptinformation und Kontext',
            'visuelle-hierarchie', 'Die Punkte zuerst', 'Das Gelände dient der Orientierung. Ein kräftiger Hintergrund erschwert den Vergleich. Die FFH-Gebiete beantworten eine andere Frage.')
    explain('Eine Arbeitskopie für die Abschlusskarte', 'QGIS 3.44.15 · marburg_geodaten',
            [('Öffnen Sie unit14_start.qgz', 'Speichern Sie sofort über Projekt → Speichern als … eine Kopie namens unit14_abschluss.qgz im selben Ordner.'),
             ('Prüfen Sie „Geländehöhe am Nachweisort [m]“', 'Quelle ist gbif_mit_hoehe_final aus ersatz/unit14_results.gpkg. Das Feld hoehe_m enthält 35 Zahlen aus der Auswertung von Unit 13.'),
             ('Öffnen Sie documentation/unit14.txt', 'Tragen Sie die Herkunft ein. Vermerken Sie die 35 gezeigten und die 21 wegen fehlender Höhe ausgelassenen Nachweise.')],
            'Das Layout abschlusskarte_unit14 enthält schon alle nötigen Daten.')
    p = page('Gleiche Daten, andere Farben', 'Gleiche Intervalle und Quantile · je fünf Klassen',
             'Beide Karten verwenden 35 Meldungen. NABU|naturgucker über GBIF, DOI 10.15468/uc1apo, CC BY 4.0. DGM1 Hessen Geodatenmanagement, dl-de/zero-2-0. Auswahl und Darstellung GeoMOER.', 2)
    for x, name, label in [(85,'intervalle','Gleiche Intervalle'),(815,'quantile','Quantile')]:
        path = ROOT/f'assets/data/marburg/klassifizierung_{name}.png'
        hyperlink(text(p,x,209,655,48,label,23,TEAL,True),SITE+f'assets/data/marburg/{path.name}')
        picture(p,path,x,263,685,685*1240/1753)
    text(p,88,771,1430,56,'Öffnen Sie für die Details beide PNG-Dateien im Ordner ersatz.',20,MUTED)
    pair('Was bleibt bei fünf Klassen gleich?', 'Klassifizierung · dieselben 35 Höhen von 178,5 bis 323,9 m',
         ('Gleiche Intervalle', 'Jede Klasse überdeckt rund 29,1 Höhenmeter. Die Zahl der Meldungen kann von Klasse zu Klasse stark schwanken.'),
         ('Quantile', 'Jede Klasse soll ähnlich viele Zeilen enthalten. Die Höhenbereiche dürfen unterschiedlich breit sein. Gleiche Werte können die Aufteilung erschweren.'),
         'Die Farbe kann wechseln, obwohl die Höhe eines Punkts dieselbe bleibt.', 2)
    explain('A · Entscheiden Sie sich für eine Methode', 'Einzelarbeit · 15 Minuten · Arbeitskopie und documentation/unit14.txt',
            [('Vergleichen Sie die Legenden der beiden Bilder', 'Öffnen Sie in ersatz die Dateien klassifizierung_intervalle.png und klassifizierung_quantile.png. Suchen Sie jeweils die Klasse für 291,8 m.'),
             ('Layer „Geländehöhe am Nachweisort [m]“ → Symbolisierung', 'Wählen Sie Abgestuft, hoehe_m, fünf Klassen und eine Hell-Dunkel-Skala. Gleiche Intervalle oder Quantile wählen → Klassifizieren → Anwenden.'),
             ('Prüfen und begründen Sie Ihre Wahl', 'Vergleichen Sie alle Grenzen mit dem passenden Bild. Notieren Sie Methode, Grenzen in m, Farbwahl und einen Grund. Speichern Sie die Arbeitskopie.')],
            'Eine Person nennt beide Klassen für 291,8 m. Alle prüfen die Wahl.', 2, True)
    matrix('A · Dieselbe Höhe, zwei Klassen', 'Auflösung · gerundete Grenzen in m · von niedrig nach hoch',
           ['Methode', 'Klasse für 291,8 m', 'Zeilen je Klasse'],
           [['Gleiche Intervalle', '4 · über 265,8 bis 294,8', '7 · 12 · 9 · 4 · 3'],
            ['Quantile', '5 · über 267,7 bis 323,9', '7 · 7 · 7 · 7 · 7'],
            ['Was zeigt der Wechsel?', 'eine andere Einteilung', 'jeweils 35 Zeilen']],
           [456,540,434], 'Gleiche Höhenschritte oder gleich große Gruppen? Die Frage entscheidet.', 2)
    p = page('Was muss das Layout erklären?', 'Beispiel · A4 quer · Quantile',
             'Die Methode steht in einem eigenen Textfeld oberhalb der Legende. Quellen und Lizenzen bleiben im Layout erhalten.', 3)
    picture(p,ROOT/'assets/data/marburg/abschlusskarte_beispiel.png',80,215,850,601)
    text(p,974,245,535,500,'Titel mit Art und Raum\n\nMethode und fünf Klassen\n\nMeter in der Legende\n\n35 mit und 21 ohne Höhe\n\nMaßstab und Quellen',23,INK,True)
    explain('B · Gestalten und exportieren Sie', 'Einzelarbeit · 15 Minuten · unit14_abschluss.qgz und vorhandenes Layout',
            [('Projekt → Layouts → abschlusskarte_unit14', 'Ändern Sie den Titel in den Elementeigenschaften. Ersetzen Sie „Klassifizierung wählen und begründen“ durch Methode und Klassenzahl.'),
             ('Prüfen Sie die Legende am Punktlayer', 'Benennen Sie die Höhe mit Einheit. Prüfen Sie fünf Farben und Grenzen, Ausschnitt, Maßstab, Quellen und Lizenzen. Speichern Sie das Projekt.'),
             ('Exportieren Sie in figures', 'Layout → Als PDF exportieren und Als Bild exportieren. Name jeweils abschlusskarte_unit14, PNG mit 150 dpi. Öffnen Sie beide Dateien.')],
            'Eine Person zeigt den Export. Alle vergleichen Methode und Legende.', task=True)
    pair('B · Methodentext und Legende abgleichen', 'Auflösung · Beispiel für eine Korrektur',
         ('Möglicher Fehler', 'Über der Legende steht noch „Klassifizierung wählen und begründen“. Die Karte zeigt bereits fünf Klassen gleicher Breite.'),
         ('Korrektur', 'Ersetzen Sie das separate Textfeld durch „Gleiche Intervalle · 5 Klassen“. Kontrollieren Sie die Einheit m und jede Grenze im Export.'),
         'Prüfen Sie das Textfeld nach jedem Wechsel der Methode.')
    explain('C · Lesen Sie die Karte zu zweit', 'Partnerarbeit · 12 Minuten · PDF, PNG und documentation/unit14.txt',
            [('Tauschen Sie die Rollen nach der ersten Karte', 'Lesen Sie ohne Erklärung eine Punktfarbe ab. Nennen Sie Methode, Einheit und die fehlenden Meldungen. Prüfen Sie Schrift und Quellen in beiden Dateien.'),
             ('Geben Sie jeweils einen konkreten Verbesserungsvorschlag', 'Korrigieren Sie Ihre Karte und speichern Sie das Projekt. Exportieren und öffnen Sie PDF und PNG erneut. Kontrollieren Sie die geänderte Stelle.'),
             ('Halten Sie Ihr Ergebnis in unit14.txt fest', 'Was haben Sie geändert oder bewusst weggelassen? Formulieren Sie eine räumliche Aussage und nennen Sie eine Grenze der Interpretation.')],
            'Ein Paar zeigt die Korrektur. Alle prüfen die Aussage an der exportierten Karte.', task=True)
    pair('C · Was zeigt die fertige Karte?', 'Auflösung · Beispiel einer begründeten Kartenaussage',
         ('Aus den Daten ablesbar', 'Die 35 Meldungen mit gültiger Höhe liegen an 34 Positionen bei Marburg. Die Geländehöhen reichen von rund 178,5 bis 323,9 m.'),
         ('Was offenbleibt', 'Bei 21 Meldungen fehlt die Höhe. Wo gesucht wurde, wissen wir nur teilweise. Eine bevorzugte Höhenlage der Art lässt sich daraus nicht ableiten.'),
         'Ergänzen Sie bei Bedarf den Hinweis auf fehlende Höhen im Layout.', 5)
    graphic('Vom Fund zur überprüfbaren Aussage', 'Ausblick auf Unit 15 · gemeinsame Rückschau',
            'karten-workflow', 'Unser Beispiel', '79 Meldungen, 56 nach der Ortsprüfung, 35 mit Höhenwert. Die vier FFH-Treffer bilden ein eigenes Ergebnis. In Unit 15 führen wir die Schritte zusammen.', 5)
    closing('7. Februar')


if __name__ == '__main__':
    main(14, TITLE, build)
