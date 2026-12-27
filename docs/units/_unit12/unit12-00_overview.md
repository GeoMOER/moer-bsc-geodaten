---
title: Überblick
published: true
toc: true
header:
  image: assets/images/unit12/DataSwamp_Stage12.png
  image_description: "Flusslandschaft mit Schutzgebietsfläche und Beobachtungspunkten innerhalb und außerhalb des Gebietes"
  caption: "KI-generierte Illustration, bearbeitet für diesen Kurs"
---

## Rückblick & Fragen

In Unit 11 haben Sie 56 Nachweise an 45 Positionen gespeichert. Nun fragen wir, welche der gemeldeten Positionen in einem Schutzgebiet oder genau auf dessen Grenze liegen.

## Einführung in Lernabschnitt 12

Dazu brauchen Sie die Grenzen als Flächen. Den Verlauf eines Gewässers beschreibt dagegen eine Linie. Mit beiden Geometrien prüfen wir, was ein räumlicher Treffer bedeutet und wie sich die Entscheidung dokumentieren lässt. FFH steht für Fauna-Flora-Habitat.

<a href="{{ '/assets/images/unit12/Overview_Unit11-14.png' | relative_url }}" 
   data-lightbox="Fahrplan Abschnitt 12" 
   title="Der Fahrplan des Kurses mit dem Fokus auf Abschnitt 12">
  <img src="{{ '/assets/images/unit12/Overview_Unit11-14.png' | relative_url }}" alt="Der Fahrplan des Kurses mit dem Fokus auf Abschnitt 12" width="800px">
</a>

## In dieser Lerneinheit ...

1. **Wann brauchen wir Punkte, Linien oder Flächen?** [Vektordaten]({{ '/unit12/unit12-01_vektordaten.html' | relative_url }})
2. **Welche Daten eignen sich für eine räumliche Auswahl?** [Geoportale]({{ '/unit12/unit12-02_geoportale.html' | relative_url }})
3. **Welche Nachweise und Gewässer schneiden FFH-Gebiete?** [Auswahl in QGIS]({{ '/unit12/unit12-03_vektoren_qgis.html' | relative_url }})

## Lernziele

### Verbindliche Kernziele

Am Ende der gemeinsamen Sitzung sind Studierende in der Lage, ...

* Punkt, Linie und Polygon zu unterscheiden und für eine einfache Fragestellung einen passenden Vektorgeometrietyp auszuwählen,
* die Eignung einer Vektordatenquelle anhand zentraler Metadaten zu prüfen und einen WMS von einem analysierbaren Download beziehungsweise WFS zu unterscheiden,
* Linien- und Polygonlayer in QGIS zu laden und eine vorgegebene Attributauswahl durchzuführen,
* Punkte und Linien mit der räumlichen Beziehung „schneidet“ (`intersects`) zu Polygonen auszuwählen, die Behandlung eines Grenzfalls zu erklären und die Ergebnisse dauerhaft zu speichern und
* Datenquellen, CRS, Auswahlregeln, Featurezahlen und fachliche Grenzen des Ergebnisses nachvollziehbar zu dokumentieren.

### Vertiefung und Nachschlagen

Die ausführlichen Unterseiten ermöglichen außerdem, ...

* Aufbau, Multipart-Geometrien, Generalisierung und Grenzdefinitionen von Linien und Polygonen genauer zu untersuchen,
* GeoPackage, GeoJSON und Shapefile mit ihren jeweiligen Eigenschaften einzuordnen und
* selbst nach Daten in Geoportalen zu suchen, einen WFS einzubinden sowie Längen- und Flächenattribute zu berechnen.

## Organisatorisches

Verwenden Sie QGIS 3.44.15 und den entpackten Ordner `marburg_geodaten` aus Unit 10. Das Projekt verwendet `EPSG:25832`. Öffnen Sie `documentation/unit12.txt` im Editor. Die Quellen stehen in `documentation/quellen.txt`. [Marburger Übungspaket]({{ '/material/marburg.html' | relative_url }})

## Ablauf der Sitzung

Erstellen Sie `unit12_vectors.qgz`. Untersuchen Sie zuerst die Gebietskategorie. Verwenden Sie die gespeicherten FFH-Gebiete für zwei unabhängige Vergleiche mit den Nachweisen und den Gewässern. [Kurzweg für Unit 12]({{ '/material/qgis-kernpfade.html' | relative_url }}#unit12)

### Schwerpunkt und Umfang

Speichern Sie drei Layer in `data_output/unit12_results.gpkg`. Die Attributauswahl liefert zehn FFH-Objekte, die räumlichen Auswahlen liefern vier Nachweise und 106 vollständige Gewässerlinien. Eigene Downloads und Messungen sind freiwillig.

<a id="exit-ticket"></a>
<a id="gemeinsam-einen-räumlichen-grenzfall-erklären"></a>
<a id="transfer-für-lehramtsstudierende"></a>

## Warum zählt der Rand mit?

Schon ein gemeinsamer Ort genügt für „schneidet“. Ein Punkt auf dem Rand erfüllt die Bedingung. Der tatsächliche Beobachtungsort kann wegen der Ortsunsicherheit auf beiden Seiten der Grenze liegen. In Unit 13 starten Sie wieder mit allen 56 Nachweisen aus Unit 11.

## Nach der Sitzung

Bearbeiten Sie **Test Unit 12** bis Sonntag, 24. Januar 2027, 23:59 Uhr. Portfolio-Test 4 umfasst die **Termine 12 bis 14 einschließlich Termin 13**. Er wird nach Termin 14 am 3. Februar 2027 freigeschaltet und zählt zu einem Viertel für das Portfolio. Frist für den Portfolio-Test ist Sonntag, 7. Februar 2027, 23:59 Uhr. [Aufgaben und Bedingungen in ILIAS]({{ '/unit12/unit12-04_assignment.html' | relative_url }})

## Folien zu dieser Unit

{% include pdf pdf="Geodaten_Slides_Unit12.pdf" title="Folien zu Unit 12" %}
