---
title: Überblick
published: true
toc: true
header:
  image: assets/images/unit11/DataSwamp_Stage11.png
  image_description: "Wald- und Kulturlandschaft mit verteilten Beobachtungspunkten und angedeuteten Unsicherheitsbereichen"
  caption: "KI-generierte Illustration, bearbeitet für diesen Kurs"
---

## Rückblick & Fragen

Am Firmaneiplatz haben wir in Unit 10 einen Messort als Punkt dargestellt. Wie viele Punkte sehen Sie, wenn für denselben Ort mehrere Beobachtungen vorliegen? Nach dem Rückblick auf Unit 10 gehen wir dieser Frage mit Feuersalamandernachweisen aus Marburg nach.

## Einführung in Lernabschnitt 11

Ein Punkt auf der Karte kann für eine Station, eine Probe oder einen gemeldeten Fund stehen. In dieser Unit folgen Sie einem Nachweis von der Tabellenzeile bis zur Karte. Dabei entscheiden Sie, welche Ortsangaben für die Karte genau genug sind und was eine Lücke auf der Karte bedeuten kann.

<a href="{{ '/assets/images/unit11/Overview_Unit11-14.png' | relative_url }}" 
   data-lightbox="Fahrplan Abschnitt 11" 
   title="Der Fahrplan des Kurses mit dem Fokus auf Abschnitt 11">
  <img src="{{ '/assets/images/unit11/Overview_Unit11-14.png' | relative_url }}" alt="Der Fahrplan des Kurses mit dem Fokus auf Abschnitt 11" width="800px">
</a>

## In dieser Lerneinheit ...

1. **Was stellt ein Punkt auf der Karte dar?** [Punktdaten]({{ '/unit11/unit11-01_punktdaten.html' | relative_url }})
2. **Welche Nachweise eignen sich für unsere Karte?** [Beobachtungen bei GBIF]({{ '/unit11/unit11-02_gbif.html' | relative_url }})
3. **Wie entsteht aus einer CSV-Datei ein geprüfter Punktlayer?** [Anleitung für QGIS]({{ '/unit11/unit11-03_punkte_qgis.html' | relative_url }})

## Lernziele

### Verbindliche Kernziele

Am Ende der gemeinsamen Sitzung sind Studierende in der Lage, ...

* Geometrie und Attribute eines Punktfeatures zu unterscheiden und einen GBIF Occurrence Record als dokumentierten Nachweis einzuordnen,
* Koordinatenfelder der CSV-Datei zu erkennen, auf Plausibilität zu prüfen und mit dem richtigen Import-CRS als Punktlayer in QGIS zu laden,
* zentrale GBIF-Felder und Einschränkungen der Beobachtungsdaten zu beurteilen und eine begründete Qualitätsregel als Auswahl anzuwenden,
* die ausgewählten Punktfeatures in das gemeinsame Ausgabe-CRS zu transformieren, als GeoPackage zu speichern und das Ergebnis zu kontrollieren und
* Datenquelle, Lizenz, Auswahlregel und Verarbeitung zu dokumentieren sowie eine durch die Daten gedeckte Aussage zur Punktkarte zu formulieren.

### Vertiefung und Nachschlagen

Die ausführlichen Unterseiten ermöglichen außerdem, ...

* weitere Anwendungen und Grenzen des Punktmodells zu vergleichen,
* eigene GBIF-Suchen und Downloads einschließlich DOI und Zitation vorzubereiten und
* zusätzliche zeitliche und fachliche Filter, Dublettenprüfungen, Qualitätsflags und Symbolisierungen zu untersuchen.

## Organisatorisches

Verwenden Sie QGIS **3.44.15** und den entpackten Ordner `marburg_geodaten` aus Unit 10. Darin finden Sie die Daten und das Protokoll `documentation/unit11.txt`. Bei Bedarf können Sie das [Marburger Übungspaket]({{ '/material/marburg.html' | relative_url }}) erneut in einen eigenen Ordner entpacken.

## Ablauf der Sitzung

Wir lesen gemeinsam einen Nachweis, laden die Tabelle in QGIS, wählen geeignete Zeilen aus und speichern die Auswahl. Zum Schluss vergleichen wir die Karte mit der Attributtabelle. Der [Kurzweg für Unit 11]({{ '/material/qgis-kernpfade.html' | relative_url }}#unit11) fasst die Schritte zusammen.

### Schwerpunkt und Umfang

**Ihr Ergebnis** ist der Layer `gbif_checked` in `data_output/unit11_results.gpkg` mit 56 Nachweisen in `EPSG:25832`. Bewahren Sie den gesamten Ordner für Units 12 und 13 auf. Wenn der eigene Export fehlt, verwenden Sie denselben Layer aus `ersatz/unit11_results.gpkg` und vermerken den Grund im Protokoll. Eine eigene GBIF-Suche und weitere Filter sind freiwillig.

<a id="exit-ticket"></a>
<a id="transfer-für-lehramtsstudierende"></a>
<a id="gemeinsam-eine-punktkarte-interpretieren"></a>

## Was belegt die Karte?

Die 56 Nachweise verteilen sich auf 45 verschiedene Koordinatenpaare. Einige Symbole liegen übereinander. Die Tabelle zählt Meldungen. Wie viele verschiedene Tiere beobachtet wurden, bleibt offen. Eine Lücke kann durch fehlende Beobachtungen oder unsere Auswahl entstehen.

## Nach der Sitzung

Für die Studienleistung bearbeiten Sie **Test Unit 11**. Zusätzlich wird nach Termin 11 **Portfolio-Test 3** zur Prüfungsleistung über die **Termine 8 bis 11** freigeschaltet. Für beide endet die Frist am **Sonntag, 17. Januar 2027 um 23:59 Uhr**. [Beide Aufgaben in ILIAS und ihre Bedingungen]({{ '/unit11/unit11-04_assignment.html' | relative_url }})

## Folien zu dieser Unit

{% include pdf pdf="Geodaten_Slides_Unit11.pdf" title="Folien zu Unit 11" %}
