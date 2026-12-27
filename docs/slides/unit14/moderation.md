# Unit 14 – Erläuterungen und Quellen zu den Folien

## 01 · Arbeiten mit Geodaten – Karten und Geo-Workflow

Karten und Geo-Workflow

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit14/unit14-00_overview.html

## 02 · JiTT zu Unit 13 · Rückblick

Das DGM liefert 291,8 m. Wie passt diese Nachkommastelle zu einer 10 m breiten Rasterzelle und 25 m Ortsunsicherheit? Die Tabellenzeile zeigt NULL. Würde ein Punkt in der niedrigsten Höhenklasse diesen Befund korrekt darstellen?

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit14/unit14-00_overview.html

## 03 · Welche Zeilen kommen auf die Karte?

gbif_mit_hoehe · 56 · Alle geprüften Nachweise
Fehlende Höhe · 21 · NULL bleibt unbekannt
Gültige Zellwerte · 35 · Gelände an der gemeldeten Position
Verschiedene Positionen · 34 · Zwei Meldungen liegen übereinander

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit14/unit14-00_overview.html

## 04 · Wo stehen wir heute im Kurs?

Karten und Geo-Workflow · Ergebnisse zusammenführen

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit14/unit14-00_overview.html

## 05 · Drei Leitfragen für Unit 14

Wie werden Höhen auf einer Punktkarte lesbar?
Wie beeinflussen Klassengrenzen das Kartenbild?
Was muss die exportierte Karte erklären?

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit14/unit14-00_overview.html

## 06 · Was Sie am Ende können

Höhen lesbar machen. Sie wählen eine passende Farbskala und vergleichen gleiche Intervalle und Quantile bei fünf Klassen.
Eine Karte für andere gestalten. Sie passen Titel, Methodenangabe und Legende an. Sie kontrollieren Maßstab, Quellen, PDF und PNG.
Eine Aussage begründen. Sie dokumentieren Ihre Entscheidung, übernehmen eine Rückmeldung und erklären, was die Karte offenlässt.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit14/unit14-00_overview.html

## 07 · Welche Frage beantwortet die Karte?

Wo liegen die dokumentierten Feuersalamandernachweise bei Marburg und welche Geländehöhen sind ihnen zugeordnet? Fachlich interessierte Personen kennen den Datensatz noch nicht. Sie müssen die Bedeutung eines Punktes und seiner Farbe erkennen.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit14/unit14-01_symbolisierung.html

## 08 · Welche Farben zeigen eine Reihenfolge?

Helle bis dunkle Farbtöne zeigen eine Reihenfolge. Eine dünne Kontur hält auch helle Punkte vor dem Gelände sichtbar.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit14/unit14-01_symbolisierung.html

## 09 · Was soll zuerst auffallen?

Das Gelände dient der Orientierung. Ein kräftiger Hintergrund erschwert den Vergleich. Die FFH-Gebiete beantworten eine andere Frage.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit14/unit14-01_symbolisierung.html

## 10 · Eine Arbeitskopie für die Abschlusskarte

Öffnen Sie unit14_start.qgz. Speichern Sie sofort über Projekt → Speichern als … eine Kopie namens unit14_abschluss.qgz im selben Ordner.
Prüfen Sie „Geländehöhe am Nachweisort [m]“. Quelle ist gbif_mit_hoehe_final aus ersatz/unit14_results.gpkg. Das Feld hoehe_m enthält 35 Zahlen aus der Auswertung von Unit 13.
Öffnen Sie documentation/unit14.txt. Tragen Sie die Herkunft ein. Vermerken Sie die 35 gezeigten und die 21 wegen fehlender Höhe ausgelassenen Nachweise.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit14/unit14-03_kartenlayout.html

## 11 · Gleiche Daten, andere Farben

Beide Karten verwenden 35 Meldungen. NABU|naturgucker über GBIF, DOI 10.15468/uc1apo, CC BY 4.0. DGM1 Hessen Geodatenmanagement, dl-de/zero-2-0. Auswahl und Darstellung GeoMOER.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit14/unit14-02_klassifizierung.html

## 12 · Was bleibt bei fünf Klassen gleich?

Jede Klasse überdeckt rund 29,1 Höhenmeter. Die Zahl der Meldungen kann von Klasse zu Klasse stark schwanken. Jede Klasse soll ähnlich viele Zeilen enthalten. Die Höhenbereiche dürfen unterschiedlich breit sein. Gleiche Werte können die Aufteilung erschweren.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit14/unit14-02_klassifizierung.html

## 13 · A · Entscheiden Sie sich für eine Methode

Vergleichen Sie die Legenden der beiden Bilder. Öffnen Sie in ersatz die Dateien klassifizierung_intervalle.png und klassifizierung_quantile.png. Suchen Sie jeweils die Klasse für 291,8 m.
Layer „Geländehöhe am Nachweisort [m]“ → Symbolisierung. Wählen Sie Abgestuft, hoehe_m, fünf Klassen und eine Hell-Dunkel-Skala. Gleiche Intervalle oder Quantile wählen → Klassifizieren → Anwenden.
Prüfen und begründen Sie Ihre Wahl. Vergleichen Sie alle Grenzen mit dem passenden Bild. Notieren Sie Methode, Grenzen in m, Farbwahl und einen Grund. Speichern Sie die Arbeitskopie.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit14/unit14-02_klassifizierung.html

## 14 · A · Dieselbe Höhe, zwei Klassen

Gleiche Intervalle · 4 · über 265,8 bis 294,8 · 7 · 12 · 9 · 4 · 3
Quantile · 5 · über 267,7 bis 323,9 · 7 · 7 · 7 · 7 · 7
Was zeigt der Wechsel? · eine andere Einteilung · jeweils 35 Zeilen

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit14/unit14-02_klassifizierung.html

## 15 · Was muss das Layout erklären?

Die Methode steht in einem eigenen Textfeld oberhalb der Legende. Quellen und Lizenzen bleiben im Layout erhalten.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit14/unit14-03_kartenlayout.html

## 16 · B · Gestalten und exportieren Sie

Projekt → Layouts → abschlusskarte_unit14. Ändern Sie den Titel in den Elementeigenschaften. Ersetzen Sie „Klassifizierung wählen und begründen“ durch Methode und Klassenzahl.
Prüfen Sie die Legende am Punktlayer. Benennen Sie die Höhe mit Einheit. Prüfen Sie fünf Farben und Grenzen, Ausschnitt, Maßstab, Quellen und Lizenzen. Speichern Sie das Projekt.
Exportieren Sie in figures. Layout → Als PDF exportieren und Als Bild exportieren. Name jeweils abschlusskarte_unit14, PNG mit 150 dpi. Öffnen Sie beide Dateien.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit14/unit14-03_kartenlayout.html

## 17 · B · Methodentext und Legende abgleichen

Über der Legende steht noch „Klassifizierung wählen und begründen“. Die Karte zeigt bereits fünf Klassen gleicher Breite. Ersetzen Sie das separate Textfeld durch „Gleiche Intervalle · 5 Klassen“. Kontrollieren Sie die Einheit m und jede Grenze im Export.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit14/unit14-03_kartenlayout.html

## 18 · C · Lesen Sie die Karte zu zweit

Tauschen Sie die Rollen nach der ersten Karte. Lesen Sie ohne Erklärung eine Punktfarbe ab. Nennen Sie Methode, Einheit und die fehlenden Meldungen. Prüfen Sie Schrift und Quellen in beiden Dateien.
Geben Sie jeweils einen konkreten Verbesserungsvorschlag. Korrigieren Sie Ihre Karte und speichern Sie das Projekt. Exportieren und öffnen Sie PDF und PNG erneut. Kontrollieren Sie die geänderte Stelle.
Halten Sie Ihr Ergebnis in unit14.txt fest. Was haben Sie geändert oder bewusst weggelassen? Formulieren Sie eine räumliche Aussage und nennen Sie eine Grenze der Interpretation.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit14/unit14-03_kartenlayout.html

## 19 · C · Was zeigt die fertige Karte?

Die 35 Meldungen mit gültiger Höhe liegen an 34 Positionen bei Marburg. Die Geländehöhen reichen von rund 178,5 bis 323,9 m. Bei 21 Meldungen fehlt die Höhe. Wo gesucht wurde, wissen wir nur teilweise. Eine bevorzugte Höhenlage der Art lässt sich daraus nicht ableiten.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit14/unit14-05_workflow.html

## 20 · Vom Fund zur überprüfbaren Aussage

79 Meldungen, 56 nach der Ortsprüfung, 35 mit Höhenwert. Die vier FFH-Treffer bilden ein eigenes Ergebnis. In Unit 15 führen wir die Schritte zusammen.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit14/unit14-05_workflow.html

## 21 · Ihre Aufgaben in ILIAS

Test Unit 14 · zehn JiTT-Fragen
Unbenotet, ab 50 % bestanden.

Bis Sonntag, 7. Februar 2027, 23:59 Uhr. Portfolio-Test 4 nach Termin 14. Er umfasst die Termine 12 bis 14 einschließlich 13.

Bis Sonntag, 7. Februar 2027, 23:59 Uhr.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit14/unit14-04_assignment.html

## 22 · Vielen Dank für Ihre Aufmerksamkeit

Arbeiten mit Geodaten

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit14/unit14-00_overview.html

