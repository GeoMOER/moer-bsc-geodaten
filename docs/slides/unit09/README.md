# Unit 09 – Folien für die Präsenzsitzung

Wie kommt die Niederschlagsstation Wiesenweg auf die Karte? Die fiktive Station aus Unit 07 führt durch die Präsenzsitzung für Bachelor und Lehramt.

- [PowerPoint bearbeiten und präsentieren](unit09_praesenz.pptx)
- [PDF der Folien](unit09_praesenz.pdf)
- [Fachliche Erläuterungen und Quellen zu den Folien](moderation.md)

## Für die Sitzung

Nach dem Titel folgt eine austauschbare JiTT-Folie zu Unit 08. Folie 3 nennt die fünf Lernziele, Folie 4 den Ablauf. Der fachliche Einstieg auf Folie 5 zeigt die Angaben zur Station Wiesenweg aus der Methodenbeschreibung von Unit 07 als Tabelle.

Es gibt zwei zusammenhängende Arbeitsphasen. Auf Folie 10 erstellen die Studierenden zu zweit ein Prüfprotokoll für fünf Ortsangaben (12 Minuten). Auf Folie 19 schreiben sie eine Arbeitsanweisung für eine Entfernungsmessung zwischen drei Stationen und klären einen fehlerhaften Export (15 Minuten). Während jeder Arbeitsphase bleibt die vollständige Aufgabe mit den nötigen Daten sichtbar. Die anschließenden Folien zeigen die begründeten Ergebnisse.

Die Sitzung endet auf Folie 22 mit dem JiTT-Hinweis und dem Ausblick auf QGIS. Folien 23 und 24 dienen zum Nachlesen. Die Notizen verweisen auf die [HTML-Einheit](https://geomoer.github.io/moer-bsc-geodaten/unit09/unit09-00_overview.html).

## Bearbeitung und Export

Die Gestaltung und die nativen Folienmaster stammen aus der [Marburger PowerPoint-Vorlage](../Vorlagen/präs_ms02_powerpoint_de.pptx). Das Foto-/Kartenmotiv auf Titel und Abschluss stammt aus der [FB19-Vorlage](../Vorlagen/fb19-praesentationsvorlage_16-9-format.pot). Text, Tabellenzellen und die schematischen Gitter sind bearbeitbare PowerPoint-Formen. Die Kursgrafiken sind eingebettet.

Der [Builder](build_slides.py) benötigt LibreOffice und dessen Python-UNO-Anbindung. Aus dem Verzeichnis `docs/` starten.

```bash
/usr/bin/python3 slides/unit09/build_slides.py
```

Der Builder erzeugt PowerPoint und fachliche Notizen neu. Er öffnet die gespeicherte PowerPoint für den PDF-Export erneut und legt dieselbe Datei als [PDF für die Kursseite](../../assets/pdfs/Geodaten_Slides_Unit09.pdf) ab. Direkte PowerPoint-Änderungen vor einem erneuten Lauf in den Builder übertragen oder separat sichern.
