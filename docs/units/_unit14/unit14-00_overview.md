---
title: Überblick
published: true
toc: true
header:
  image: assets/images/unit14/DataSwamp_Stage14.png
  image_description: "Fertig gestaltete thematische Karte mit Höhenrelief, Flusslauf und kartographischen Nebenelementen"
  caption: "KI-generierte Illustration, bearbeitet für diesen Kurs"
---

## Rückblick & Fragen

Das Ergebnis aus Unit 13 hat 56 Zeilen. Bei 21 ist die Höhe unbekannt. Die übrigen 35 Meldungen liegen an 34 verschiedenen Positionen. Wie erklären Sie diesen Unterschied jemandem, der die Tabelle noch nie gesehen hat?

## Einführung in Lernabschnitt 14

**Kartenfrage** · Wo liegen die dokumentierten Feuersalamandernachweise bei Marburg und welche Geländehöhen sind ihnen zugeordnet? Gestalten Sie eine A4-Karte für fachlich Interessierte ohne Vorkenntnisse zum Datensatz.

<a href="{{ '/assets/images/unit14/Overview_Unit11-14.png' | relative_url }}" 
   data-lightbox="Fahrplan Abschnitt 14" 
   title="Der Fahrplan des Kurses mit dem Fokus auf Abschnitt 14">
  <img src="{{ '/assets/images/unit14/Overview_Unit11-14.png' | relative_url }}" alt="Der Fahrplan des Kurses mit dem Fokus auf Abschnitt 14" width="800px">
</a>

## In dieser Lerneinheit ...

1. **Wie werden Höhen auf einer Punktkarte lesbar?** [Symbolisierung]({{ '/unit14/unit14-01_symbolisierung.html' | relative_url }})
2. **Wie beeinflussen Klassengrenzen das Kartenbild?** [Klassifizierung]({{ '/unit14/unit14-02_klassifizierung.html' | relative_url }})
3. **Was muss die exportierte Karte erklären?** [Kartenlayout]({{ '/unit14/unit14-03_kartenlayout.html' | relative_url }})

[Der vollständige Weg von den Ausgangsdaten zur Kartenaussage]({{ '/unit14/unit14-05_workflow.html' | relative_url }}) zeigt auch die freiwilligen Vertiefungen.

## Lernziele

### Verbindliche Kernziele

Am Ende der gemeinsamen Sitzung sind Studierende in der Lage, ...

* die vorgegebene Kartenfrage und Zielgruppe in eine lesbare visuelle Hierarchie sowie eine passende Symbolisierung und Farbpalette zu übersetzen,
* gleiche Intervalle und Quantile bei gleicher Klassenzahl und Farbpalette zu vergleichen, eine Methode begründet auszuwählen und ihre Klassengrenzen zu prüfen,
* eine vorbereitete QGIS-Layoutvorlage mit aussagekräftigem Titel, überarbeiteter Legende, Maßstab und Quellenangabe zu einer verständlichen Karte auszuarbeiten,
* die Karte als PDF und PNG zu exportieren und beide Ausgaben in ihrer vorgesehenen Größe zu kontrollieren und
* Gestaltungs- und Klassifizierungsentscheidungen zu dokumentieren sowie eine durch die Daten gedeckte räumliche Aussage mit ihren Grenzen zu formulieren.

### Vertiefung und Nachschlagen

Die ausführlichen Unterseiten ermöglichen außerdem, ...

* weitere Farbpaletten und Klassifizierungsverfahren wie natürliche Unterbrechungen differenzierter zu beurteilen,
* ein Kartenlayout neu anzulegen und zusätzliche Elemente wie Nordpfeil, Koordinatengitter oder Übersichtskarte begründet einzusetzen und
* den vollständigen Geo-Workflow ausgehend von den Eingangsdaten selbstständig zu rekonstruieren und ausführlicher zu dokumentieren.

## Organisatorisches

Verwenden Sie QGIS 3.44.15 und den entpackten Ordner `marburg_geodaten` aus Unit 10. Das Projekt verwendet `EPSG:25832`. Öffnen Sie `documentation/unit14.txt` im Editor. Die Quellen stehen in `documentation/quellen.txt`. [Marburger Übungspaket]({{ '/material/marburg.html' | relative_url }})

## Ablauf der Sitzung

Öffnen Sie `unit14_start.qgz` und speichern Sie sofort eine Kopie als `unit14_abschluss.qgz`. Vergleichen Sie die beiden Beispielkarten, wählen Sie eine Einteilung, überarbeiten Sie das Layout und prüfen Sie die Exporte zu zweit. [Kurzweg für Unit 14]({{ '/material/qgis-kernpfade.html' | relative_url }}#unit14)

### Schwerpunkt und Umfang

Die vorbereitete Karte verwendet `gbif_mit_hoehe_final` aus `ersatz/unit14_results.gpkg`. Geben Sie die Karte in `figures/` als `abschlusskarte_unit14.pdf` und `abschlusskarte_unit14.png` (150 dpi) aus. Eigene Daten einzusetzen oder ein Layout neu aufzubauen ist freiwillig.

<a id="exit-ticket"></a>
<a id="gemeinsam-die-abschlusskarte-prüfen"></a>
<a id="transfer-für-lehramtsstudierende"></a>

## Welche Aussage trägt die Karte?

Die ausgewählten Höhen reichen gerundet von 178,5 bis 323,9 m. Daraus lässt sich keine bevorzugte Höhenlage der Art ableiten. Suchaufwand und fehlende Rasterwerte beeinflussen das Bild. In Unit 15 greifen wir den Weg von der Beobachtung zur Aussage wieder auf.

## Nach der Sitzung

Bearbeiten Sie **Test Unit 14** bis Sonntag, 7. Februar 2027, 23:59 Uhr. Portfolio-Test 4 umfasst die **Termine 12 bis 14 einschließlich Termin 13**. Er wird nach Termin 14 am 3. Februar 2027 freigeschaltet und zählt zu einem Viertel für das Portfolio. Frist für den Portfolio-Test ist Sonntag, 7. Februar 2027, 23:59 Uhr. [Aufgaben und Bedingungen in ILIAS]({{ '/unit14/unit14-04_assignment.html' | relative_url }})

## Folien zu dieser Unit

{% include pdf pdf="Geodaten_Slides_Unit14.pdf" title="Folien zu Unit 14" %}
