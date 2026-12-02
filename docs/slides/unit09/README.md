# Unit 09 – Folien für die Präsenzsitzung

Die Folien führen durch die gemeinsame Sitzung für Bachelor und Lehramt. Alle für die Übungen benötigten Angaben stehen auf den Aufgabenfolien. Die Kursseiten erläutern die Beispiele zum Nachlesen.

- [PowerPoint bearbeiten und präsentieren](unit09_praesenz.pptx)
- [PDF der Folien](unit09_praesenz.pdf)
- [Fachliche Erläuterungen und Quellen zu den Folien](moderation.md)

Die 31 Folien enthalten die Aufgaben, die anschließenden Auflösungen und ein freiwilliges Rechenbeispiel. Die PowerPoint-Notizen enthalten fachliche Erläuterungen und Quellen. Die PDF zeigt die sichtbaren Folien.

Die Besprechung der JiTT-Antworten aus Unit 08 ist auf Folie 2 vorgesehen. Die einzige Übungsaufgabe zur Nachbereitung von Unit 09 ist die Beantwortung der JiTT-Fragen im ILIAS-Kurs. Die Fragen und die Bearbeitungsfrist stehen in ILIAS.

## Bearbeitung und Export

Die Gestaltung und die nativen Folienmaster stammen aus [präs_ms02_powerpoint_de.pptx](../Vorlagen/präs_ms02_powerpoint_de.pptx): Noto Sans, Marburger Farben sowie Titel-, Inhalts- und Abschlusslayout. Das Foto-/Kartenmotiv auf der Titel- und Abschlussfolie wurde unverändert und mit seinem ursprünglichen Seitenverhältnis aus der Titelseite von [fb19-praesentationsvorlage_16-9-format.pot](../Vorlagen/fb19-praesentationsvorlage_16-9-format.pot) übernommen. Das Universitätslogo erscheint nur auf Titel und Abschluss. Foliennummern stehen ohne Umrandung in der Fußzeile. Die Originalvorlagen bleiben unverändert.

Texte und Tabellen bestehen aus bearbeitbaren PowerPoint-Formen. Passende Abbildungen der aktuellen Unit-9-Seiten sind als Vektorgrafiken eingebettet, darunter Gradnetz, Achsenreihenfolge, Projektionsvergleich sowie Zuweisen/Transformieren. Die vorhandene Kursillustration auf Folie 3 und das Foto-/Kartenmotiv auf Titel und Abschluss sind Rasterbilder. Der Projektionsvergleich zeigt berechnete Abbildungen gleich großer geodätischer Referenzflächen, keine realen Länderflächen.

Die Dateien wurden mit LibreOffice erstellt. Für die PDF wurde die exportierte PowerPoint erneut geöffnet und gerendert. Nach Änderungen die PDF erneut aus der gespeicherten PowerPoint exportieren und dieselbe Datei als `docs/assets/pdfs/Geodaten_Slides_Unit09.pdf` für die Kursseite übernehmen. Eine Prüfung in Microsoft PowerPoint selbst erfolgte nicht.

Die Präsentation wird erzeugt mit [build_slides.py](build_slides.py). Voraussetzungen: LibreOffice und dessen Python-UNO-Anbindung, hier über `/usr/bin/python3` verfügbar.

```bash
/usr/bin/python3 slides/unit09/build_slides.py
```

Das Skript benötigt beide Originalvorlagen, übernimmt das Foto-/Kartenmotiv unter `assets/fb19-marburg-europa.png` und erzeugt PowerPoint, PDF und die fachlichen Foliennotizen neu. Vorhandene Ausgaben werden überschrieben. Direkte Änderungen an der PowerPoint werden dabei nicht übernommen; solche Änderungen entweder dort behalten oder in das Skript übertragen.

## Quellen

Grundlage sind die aktuellen fünf Kursseiten unter `units/_unit09/`. Die externen Quellen sind auf Folie 30 sowie in den Notizen verlinkt.

- [PROJ: Achsenreihenfolge](https://proj.org/en/stable/faq.html)
- [PROJ: WGS 84 und UTM](https://proj.org/en/stable/usage/quickstart.html)
- [PROJ: Mercator](https://proj.org/en/stable/operations/projections/merc.html)
- [PROJ: flächentreue Zylinderprojektion](https://proj.org/en/stable/operations/projections/cea.html)
- [PROJ: Web Mercator](https://proj.org/en/stable/operations/projections/webmerc.html)

Die fachliche Quellenprüfung stammt vom 07.09.2026. Einstieg und Übungen wurden am 02.12.2026 mit den Kursseiten und den neuen Folien zu Units 07/08 abgeglichen. Die Kursillustration auf der Orientierungsfolie ist die vorhandene KI-generierte Illustration `assets/images/unit09/hero-unit09.jpg`.
