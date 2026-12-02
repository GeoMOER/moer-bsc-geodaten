# Unit 10 – Folien für die Präsenzsitzung

Die 33 Folien führen vom Vergleich der Datenmodelle zum ersten eigenen Projekt in QGIS 3.44.15 „Solothurn“. Die Aufgaben enthalten die benötigten Fälle und die erwartete Antwort oder Handlung. Fachliche Erläuterungen und Quellen stehen in den PowerPoint-Notizen.

- [PowerPoint bearbeiten und präsentieren](unit10_praesenz.pptx)
- [PDF der Folien](unit10_praesenz.pdf)
- [Erläuterungen und Quellen zu den Folien](moderation.md)

## Für die Übungen

Öffnen Sie den vollständig entpackten Ordner des Marburger Übungspakets. Für das lokale Projekt brauchen Sie die Tabelle `gewaesser` aus `data_raw/marburg_basis.gpkg`, das digitale Geländemodell `data_raw/dgm_marburg_10m.tif` und das Bearbeitungsprotokoll `documentation/processing_notes.md`. Der Kontrollpunkt ist erreicht, wenn sich `unit10_einstieg.qgz` nach dem Beenden und Neustarten von QGIS öffnet und beide Datenquellen sichtbar sind.

Die WMS-Demo verwendet den Layer `Naturschutzgebiete` des HLNUG. Für den Vergleich stehen im Paket das Kartenbild `ersatz/wms_schutzgebiete.png`, der Capabilities-Auszug `ersatz/wms_capabilities.xml` und das Quellenblatt `documentation/quellen.md` bereit. Die WMS-Einrichtung auf dem eigenen Gerät ist freiwillig. Die einzige Übungsaufgabe zur Nachbereitung sind die JiTT-Fragen zu Unit 10 in ILIAS.

## Gestaltung und Export

Die Präsentation verwendet die nativen Master, Noto Sans und die Farben der [Universitätsvorlage](../Vorlagen/präs_ms02_powerpoint_de.pptx). Das Titel- und Abschlussmotiv stammt aus der [FB19-Vorlage](../Vorlagen/fb19-praesentationsvorlage_16-9-format.pot). Texte, Tabellen und zusätzliche Landschaftsschemata sind als PowerPoint-Formen bearbeitbar. Die Fachabbildungen stammen aus den Unit-10-Kursseiten, das WMS-Bild aus dem Kurspaket.

Der [Folienbuilder](build_slides.py) benötigt LibreOffice, die Python-UNO-Anbindung, die zwei Vorlagen und das Marburger Übungspaket. Im Verzeichnis `docs/` ausführen:

```bash
/usr/bin/python3 slides/unit10/build_slides.py
```

Der Builder erzeugt PowerPoint und Foliennotizen neu. Die PDF wird aus der erneut geöffneten PowerPoint exportiert. Dieselbe PDF als `docs/assets/pdfs/Geodaten_Slides_Unit10.pdf` für die Kursseite übernehmen. Direkte PowerPoint-Änderungen für künftige Exporte in den Builder übertragen.

## Quellen

Die fünf Kursseiten zu Unit 10 und die QGIS-Kurzcheckliste beschreiben die Übungen. Folie 32 verlinkt auf die Materialien, das deutsche [QGIS-3.44-Benutzerhandbuch](https://docs.qgis.org/3.44/de/docs/user_manual/) und die [HLNUG-Geodienste Naturschutz](https://www.hlnug.de/themen/geografische-informationssysteme/geodienste/naturschutz).
