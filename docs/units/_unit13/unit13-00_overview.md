---
title: Überblick
published: true
toc: true
header:
  image: assets/images/unit13/DataSwamp_Stage13.png
  image_description: "Digitales Geländemodell, das in sichtbare Rasterzellen mit markierten Beobachtungspunkten übergeht"
  caption: "KI-generierte Illustration, bearbeitet für diesen Kurs"
---

## Rückblick & Fragen

In Unit 12 haben vier Nachweise mindestens ein FFH-Gebiet geschnitten. Für die Höhenfrage interessiert uns jeder geprüfte Nachweis. Laden Sie deshalb die 56 Zeilen aus Unit 11.

## Einführung in Lernabschnitt 13

In Unit 10 zeigte das Geländeraster am Firmaneiplatz rund 183,1 m. Jetzt lesen wir automatisiert die Zelle unter jedem Punkt aus. Die Zelle beschreibt einen Geländeausschnitt. Was passiert, wenn dort kein Wert vorliegt?

<a href="{{ '/assets/images/unit13/Overview_Unit11-14.png' | relative_url }}" 
   data-lightbox="Fahrplan Abschnitt 13" 
   title="Der Fahrplan des Kurses mit dem Fokus auf Abschnitt 13">
  <img src="{{ '/assets/images/unit13/Overview_Unit11-14.png' | relative_url }}" alt="Der Fahrplan des Kurses mit dem Fokus auf Abschnitt 13" width="800px">
</a>

## In dieser Lerneinheit ...

1. **Wie beschreibt ein Raster das Gelände?** [Rastermodell]({{ '/unit13/unit13-01_rasterdaten.html' | relative_url }})
2. **Was sagen Zellgröße, Farbe und fehlende Werte aus?** [Rastereigenschaften]({{ '/unit13/unit13-02_rastereigenschaften.html' | relative_url }})
3. **Wie bekommt jeder Nachweis ein Höhenfeld?** [Abtasten in QGIS]({{ '/unit13/unit13-03_raster_qgis.html' | relative_url }})

## Lernziele

### Verbindliche Kernziele

Am Ende der gemeinsamen Sitzung sind Studierende in der Lage, ...

* das Rastermodell vom Vektormodell zu unterscheiden, den Aufbau eines Rasters zu erklären und ein digitales Geländemodell fachlich einzuordnen,
* Zellgröße, Ausdehnung, CRS, Einheit und NoData eines Rasterlayers zu prüfen sowie räumliche Auflösung von räumlicher Genauigkeit zu unterscheiden,
* ein kontinuierliches Höhenraster in QGIS geeignet darzustellen und einzelne Zellwerte abzufragen,
* Rasterwerte an Punktpositionen zu ermitteln, als Feld `hoehe_m` zu speichern und fehlende Werte als `NULL` zu erhalten und
* die Ausgabe durch Stichproben zu kontrollieren und ihre Aussagekraft anhand der Raster- und Koordinatenunsicherheit zu beurteilen.

### Vertiefung und Nachschlagen

Die ausführlichen Unterseiten ermöglichen außerdem, ...

* kontinuierliche und kategoriale Raster sowie Gelände- und Oberflächenmodelle genauer zu vergleichen,
* Rasterausrichtung, Datentypen, Bänder und Neuabtastung zu untersuchen und
* Werteverteilungen mit Histogrammen zu analysieren und mehrere Raster systematisch zu vergleichen.

## Organisatorisches

Verwenden Sie QGIS 3.44.15 und den entpackten Ordner `marburg_geodaten` aus Unit 10. Das Projekt verwendet `EPSG:25832`. Öffnen Sie `documentation/unit13.txt` im Editor. Die Quellen stehen in `documentation/quellen.txt`. [Marburger Übungspaket]({{ '/material/marburg.html' | relative_url }})

## Ablauf der Sitzung

Öffnen Sie ein neues Projekt `unit13_raster.qgz`. Untersuchen Sie das digitale Geländemodell (DGM), fragen Sie zwei Zellen ab und übertragen Sie die Werte auf die Punkte. Kontrollieren Sie die Datei nach dem erneuten Laden. [Kurzweg für Unit 13]({{ '/material/qgis-kernpfade.html' | relative_url }}#unit13)

### Schwerpunkt und Umfang

In `data_output/unit13_results.gpkg` enthält `gbif_mit_hoehe` alle 56 Nachweise. Das Dezimalfeld `hoehe_m` enthält 35 Zahlen und 21 fehlende Werte (`NULL`). Histogramm und Rastervergleich sind freiwillig.

<a id="exit-ticket"></a>
<a id="gemeinsam-auflösung-und-genauigkeit-unterscheiden"></a>
<a id="transfer-für-lehramtsstudierende"></a>

## Wie genau ist eine Höhe am Fundort?

Die Zelle ist 10 m breit. Für die ausgewählten Meldungen beträgt der Unsicherheitsradius 25 m. Der tatsächliche Fund kann in einer anderen Zelle liegen. Unit 14 stellt die 35 Nachweise mit gültiger Höhe dar.

## Nach der Sitzung

Bearbeiten Sie **Test Unit 13** bis Sonntag, 31. Januar 2027, 23:59 Uhr. Portfolio-Test 4 umfasst die **Termine 12 bis 14 einschließlich Termin 13**. Er wird nach Termin 14 am 3. Februar 2027 freigeschaltet und zählt zu einem Viertel für das Portfolio. Frist für den Portfolio-Test ist Sonntag, 7. Februar 2027, 23:59 Uhr. [Aufgaben und Bedingungen in ILIAS]({{ '/unit13/unit13-04_assignment.html' | relative_url }})

## Folien zu dieser Unit

{% include pdf pdf="Geodaten_Slides_Unit13.pdf" title="Folien zu Unit 13" %}
