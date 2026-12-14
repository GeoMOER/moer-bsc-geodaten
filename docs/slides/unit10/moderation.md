# Unit 10 – Erläuterungen und Quellen zu den Folien

## 01 · Arbeiten mit Geodaten – Geodatenmodelle und QGIS

Die Sitzung führt vom Stationspunkt über Gewässer und Gelände zum ersten eigenen QGIS-Projekt. Die Klasse vergleicht lokale Daten mit einem Kartenbild aus einem Webdienst.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-00_overview.html

## 02 · JiTT zu Unit 09

47 abgeschlossene Versuche vom 9. bis 13. Dezember 2026. Insgesamt wurden 449,5 von 470 Punkten erreicht. Für jede Frage wurde der Mittelwert einschließlich Teilpunkten auf zehn Punkte umgerechnet. Das niedrigste Ergebnis beträgt 42 von 47 Punkten. Alle Werte liegen über 80 Prozent.

Quellen / Anschluss an die HTML-Lernumgebung:
https://ilias.uni-marburg.de/goto.php/tst/4908151

## 03 · Wo stehen wir heute im Kurs?

Die Koordinaten und Bezugssysteme aus Unit 09 werden im ersten Projekt wieder aufgegriffen. Nach der Winterpause arbeiten wir im selben Ordner weiter.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-00_overview.html

## 04 · Drei Leitfragen für Unit 10

Die Fragen verbinden die Wahl des Datenmodells mit der Arbeit in QGIS und der Herkunft der Daten.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-00_overview.html#in-dieser-lerneinheit-

## 05 · Was können Sie am Ende dieser Sitzung?

Die fünf Kernziele entsprechen der Kursübersicht. Die beiden Arbeitsphasen bauen aufeinander auf. Der WMS ist eine gemeinsame Vorführung.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-00_overview.html#verbindliche-kernziele

## 06 · Vier Messungen – wie viele Orte?

Die vier Werte vom Firmaneiplatz stammen aus der Messreihe des Marburger Sensorprojekts. Das Stationsverzeichnis ordnet allen vier Zeilen denselben Standort zu.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-01_datenmodelle.html
https://geomoer.github.io/moer-bsc-geodaten/unit10/../unit09/unit09-00_overview.html

## 07 · Wie verläuft die Lahn im Marburger Gelände?

Der Punkt markiert die Station aus Unit 09. Die kräftige blaue Linie zeigt den Fluss. In der Übersicht wurden je 4 × 4 Rasterzellen für die Darstellung gemittelt. Rechts misst der ganze Ausschnitt 50 × 50 m. Jede der 25 Zellen misst 10 × 10 m. Die markierte Zelle enthält die Geländehöhe von 183,1 m. Die vier Temperaturen gehören zur Station. Vor dem Wechsel eine begründete Modellwahl im Plenum einholen.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-01_datenmodelle.html
Darstellung auf der Grundlage von Daten des Hessischen Landesamtes für Naturschutz, Umwelt und Geologie (HLNUG). Gewässernetz 1:25.000, CC BY 4.0, Kursausschnitt. Gelände aus ATKIS DGM1, Hessen Geodatenmanagement, dl-de/zero-2-0.
https://geomoer.github.io/moer-bsc-geodaten/material/marburg.html

## 08 · Welche Information brauchen wir vom Fluss?

Punkt, Linie und Polygon beschreiben den Ort der Station, den Verlauf des Flusses und die Wasserfläche. Links ist nur die dunkelblaue Linie gespeichert. Die Strichstärke sagt nichts über die Flussbreite aus. Rechts führt die Grenze zum Ausgangspunkt zurück und umschließt die Wasserfläche.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-01_datenmodelle.html#beispiel-fluss

## 09 · Was steht in einer Rasterzelle?

Die Rahmen zeigen dieselbe Zelle in Zeile 2, Spalte 3. Im digitalen Geländemodell (DGM) stehen dort 217 m. Der Höhenunterschied zur Zelle links beträgt 6 m. Bei der Landbedeckung wechseln wir von Wald zu Acker. Die Buchstaben bezeichnen Klassen. Auch bei Zahlencodes für Klassen wäre eine Differenz hier nicht sinnvoll.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-01_datenmodelle.html#kontinuierliche-und-kategoriale-raster

## 10 · Projekt, Layer und Datenquelle

QGIS ist ein freies Geoinformationssystem. Ein Layer ist die Kartenebene im Projekt. Die Gewässertabelle liegt in einer GeoPackage-Datei. Ein GeoPackage kann mehrere Tabellen enthalten.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html#projekt-layer-und-datendatei

## 11 · So sieht unser Ziel in QGIS aus

Die Aufnahme aus dem Kursprojekt zeigt die deutsche Oberfläche unter Linux nach dem Neustart. Farben, Symbole und Positionen können sich je nach Rechner unterscheiden. Die weißen Bereiche können außerhalb der verfügbaren Höhenwerte liegen.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html#die-qgis-oberfläche
Darstellung auf der Grundlage von Daten des Hessischen Landesamtes für Naturschutz, Umwelt und Geologie (HLNUG). Gewässernetz 1:25.000, CC BY 4.0, Kursausschnitt. Gelände aus ATKIS DGM1, Hessen Geodatenmanagement, dl-de/zero-2-0.
https://geomoer.github.io/moer-bsc-geodaten/material/marburg.html

## 12 · Unser Arbeitsordner für Marburg

Die Sitzung setzt keine Vorbereitung voraus. Das ZIP enthält auch Dateien für die kommenden Units. Für heute genügt ein neues, leeres Projekt mit zwei lokalen Quellen.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/material/marburg.html
https://geomoer.github.io/moer-bsc-geodaten/material/qgis-kernpfade.html#unit10

## 13 · Die Karte aufbauen

Die Kurzcheckliste enthält die Schritte in derselben Reihenfolge. Die folgenden Folien zeigen die Lösung und die Kontrollen. Die Detailanleitung ist über die Links zugänglich.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/material/qgis-kernpfade.html#unit10
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html#1-die-karte-aufbauen

## 14 · Warum sind die Linien verschwunden?

Der deckende Rasterausschnitt überdeckt die Linien, wenn er oben liegt. Im Paket können Flächen ohne Höhenwerte durchsichtig sein. Bei ausgeschaltetem Gewässerlayer verschwinden alle Linien.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html#layer-organisieren
Darstellung auf der Grundlage von Daten des Hessischen Landesamtes für Naturschutz, Umwelt und Geologie (HLNUG). Gewässernetz 1:25.000, CC BY 4.0, Kursausschnitt. Gelände aus ATKIS DGM1, Hessen Geodatenmanagement, dl-de/zero-2-0.
https://geomoer.github.io/moer-bsc-geodaten/material/marburg.html

## 15 · Welche Zeile gehört zu dieser Linie?

Ein Feature verbindet eine Geometrie mit ihren Attributen. Der südliche Abschnitt 27251 ist in Karte und Tabelle hervorgehoben. Im HTML-Beispiel wechselt die Markierung bei Wahl von 28315 zum nordwestlichen Abschnitt. In QGIS die Gegenrichtung von der Karte zur Zeile zeigen. Die Auswahlfarbe kann abweichen. 272 der 412 Abschnitte haben keinen Namen. Jeder hat eine eigene quell_id.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html#attributtabelle-öffnen
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-01_datenmodelle.html#features-und-attribute
Darstellung auf der Grundlage von Daten des Hessischen Landesamtes für Naturschutz, Umwelt und Geologie (HLNUG). Gewässernetz 1:25.000, CC BY 4.0, Kursausschnitt. Gelände aus ATKIS DGM1, Hessen Geodatenmanagement, dl-de/zero-2-0.
https://geomoer.github.io/moer-bsc-geodaten/material/marburg.html

## 16 · Was steht in den Layereigenschaften?

Zuerst die beiden Layer prüfen. Fragen Sie dann, welches CRS für die Kartenanzeige in Grad zu ändern ist. Stellen Sie in der Demo das Projekt kurz auf EPSG:4326. Vergleichen Sie die Statusleiste mit den Eigenschaften von gewaesser: Layer-CRS EPSG:25832 und Ausdehnung in Metern bleiben erhalten. Die Gewässer bleiben über dem Gelände ausgerichtet. Für die Zuweisung eines Layer-CRS wäre eine gesicherte Angabe zur Quelldatei nötig. Stellen Sie vor dem Speichern wieder EPSG:25832 als Projekt-CRS ein.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html
https://geomoer.github.io/moer-bsc-geodaten/material/qgis-kernpfade.html#unit10

## 17 · Was ändert sich bei der Anzeige in Grad?

Der Wechsel betrifft das Projekt. Die Quelle ist bereits korrekt gekennzeichnet. Die Anzeige lässt sich zurückstellen, ohne die Gewässerdaten umzuschreiben.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html#eigenschaften-und-crs-eines-layers-prüfen

## 18 · Die Karte prüfen und sichern

Im Abschnitt Unit 10 des Paketprotokolls stehen die beiden Dateipfade bereits. Die Kennung darf je nach Auswahl abweichen. Nach dem Neustart muss das Projekt die zwei Dateien ohne Hilfe finden.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/material/qgis-kernpfade.html#unit10
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html#2-die-karte-prüfen-und-sichern

## 19 · So kann Ihr Protokoll aussehen

Die quell_id gehört zur selbst gewählten Linie. Die Ausdehnung gilt jeweils für den ganzen Layer. Beide Wertebereiche sind auf volle Meter gerundet. Die Gewässer reichen über den 20 × 20 km großen Rasterausschnitt hinaus. Auch innerhalb des Rasterrahmens gibt es Zellen ohne gültigen Höhenwert. Sie können in QGIS weiß erscheinen. NoData ist keine Höhe von null Metern.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html#das-protokoll-vergleichen
Darstellung auf der Grundlage von Daten des Hessischen Landesamtes für Naturschutz, Umwelt und Geologie (HLNUG). Gewässernetz 1:25.000, CC BY 4.0, Kursausschnitt. Gelände aus ATKIS DGM1, Hessen Geodatenmanagement, dl-de/zero-2-0.
https://geomoer.github.io/moer-bsc-geodaten/material/marburg.html

## 20 · Findet das Projekt beide Quellen wieder?

Die Karte erscheint mit beiden lokalen Layern. Ein rotes Ausrufezeichen verweist auf eine nicht erreichbare Quelle. Bei einer verdeckten Ebene müssen Häkchen und Reihenfolge geprüft werden.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html#typische-probleme
Darstellung auf der Grundlage von Daten des Hessischen Landesamtes für Naturschutz, Umwelt und Geologie (HLNUG). Gewässernetz 1:25.000, CC BY 4.0, Kursausschnitt. Gelände aus ATKIS DGM1, Hessen Geodatenmanagement, dl-de/zero-2-0.
https://geomoer.github.io/moer-bsc-geodaten/material/marburg.html

## 21 · Welche Quelle liegt auf Ihrem Rechner?

Die Gewässerlinien und das DGM liegen im Paketordner. Der Webdienst liefert auf Anfrage ein Kartenbild. Das Zugriffsdatum hält fest, wann wir das Bild abgerufen haben. Der Datenstand kann älter sein. Quelle, Datenstand und Nutzungsbedingungen stehen in den Metadaten.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-03_datenquellen.html
Bild: assets/images/unit10/download-webdienst.svg

## 22 · Was liefert ein Web Map Service?

Ein Web Map Service (WMS) liefert ein gerendertes Bild für den angeforderten Ausschnitt. Ein solcher Kartendienst kann zusätzlich Objektinformationen anbieten.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-03_datenquellen.html

## 23 · Schutzgebiete aus dem WMS anzeigen

Der HLNUG-Dienst bietet unter anderem den Layer Naturschutzgebiete an. Die Verbindungsadresse sowie die Herkunfts- und Nutzungsangaben sind im Paket dokumentiert.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-03_datenquellen.html

## 24 · Was zeigt das Lahnknie bei Michelbach?

Links zeigt die Schraffur im WMS-Bild die Lage des Gebiets. Rechts gehört zum Polygon die Tabellenzeile mit der Kennung NSG:358 im Layer schutzgebiete. Das Polygon ermöglicht die räumliche Auswahl von Fundorten. Diese Auswahl ist heute noch keine Aufgabe. Für neue WMS-Abfragen zählt das eigene Zugriffsdatum. Der Abruf am 14.12.2026 belegt den Zeitpunkt der Bildanforderung. Der Datenstand kann abweichen. Beide Ausschnitte reichen in EPSG:25832 von 476800 bis 479600 m Ost und von 5632000 bis 5634400 m Nord. Darstellung auf der Grundlage von Daten des Hessischen Ministeriums für Landwirtschaft und Umwelt, Weinbau, Forsten, Jagd und Heimat (HMLU). Keine rechtsverbindliche Auskunft.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-03_datenquellen.html#kurze-übung
https://geomoer.github.io/moer-bsc-geodaten/material/marburg.html
https://www.hlnug.de/themen/geografische-informationssysteme/geodienste/naturschutz
https://geodienste-umwelt.hessen.de/arcgis/services/inspire/schutzgebiete/MapServer/WmsServer

## 25 · Was geben Sie nach der Sitzung weiter?

Die relativen Verweise beginnen im Ordner der Projektdatei und führen in data_raw zu den beiden Quellen. Ein Öffnungstest im kopierten Ordner zeigt, ob die Verweise am neuen Ort funktionieren. Eine gespeicherte WMS-Verbindung benötigt für neue Kartenbilder zusätzlich einen erreichbaren Server.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-00_overview.html#exit-ticket

## 26 · Was nehmen Sie aus Unit 10 mit?

Die Darstellung richtet sich nach der Frage. In QGIS werden Datenquellen als Layer kombiniert. Ein Projekt bewahrt den Arbeitsstand und die Verweise auf diese Quellen.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-00_overview.html
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-04_assignment.html

## 27 · Welche Information liefert das Modell?

Einzelbeobachtungen haben Positionen, Radwege einen Verlauf, Schutzgebiete eine Fläche und Grenze. Die Skizzen im HTML zeigen die drei Geometrien im selben Koordinatengitter. Beim Waldpolygon verdeutlicht der Vergleich von 6 × 4 und 24 × 16 Zellen, wie die Zellgröße die Darstellung des Randes beeinflusst.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-01_datenmodelle.html#kurze-übung
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-01_datenmodelle.html#das-vektormodell
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-01_datenmodelle.html#vektor-und-raster-im-vergleich

## 28 · Arbeitsordner und Projekt vorbereiten

Wie in Unit 07 erschließt die README den Aufbau. documentation/quellen.md beschreibt die Herkunft der Daten. Eigene Arbeitsschritte gehören in documentation/processing_notes.md.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html
https://geomoer.github.io/moer-bsc-geodaten/material/qgis-kernpfade.html#unit10

## 29 · Gewässerlayer laden

Das Gewässernetz stammt aus der Tabelle gewaesser des GeoPackages. Die 412 Linienfeatures sind Datensätze im Ausschnitt, keine Zählung eigenständiger Flüsse.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html
https://geomoer.github.io/moer-bsc-geodaten/material/qgis-kernpfade.html#unit10

## 30 · Höhenraster laden

Das digitale Geländemodell hat 2000 × 2000 Zellen mit 10 m Kantenlänge. Die Zahlen im Raster sind Höhen in Metern. Flächen ohne Höhenwert können durchsichtig erscheinen.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html
https://geomoer.github.io/moer-bsc-geodaten/material/qgis-kernpfade.html#unit10

## 31 · QGIS beenden und das Projekt erneut öffnen

Nach dem vollständigen Beenden von QGIS liest eine neue Sitzung den gespeicherten Projektstand und die gespeicherten Datenpfade.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html
https://geomoer.github.io/moer-bsc-geodaten/material/qgis-kernpfade.html#unit10

## 32 · WMS oder WFS?

Ein WMS liefert Kartenbilder, ein WFS Vektorfeatures einschließlich Geometrie und Attributen.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-03_datenquellen.html
Bild: assets/images/unit10/wms-wfs.svg

## 33 · Materialien und Quellen

Originaldaten, Auszüge, Bildschirmaufnahme, schematischer Fluss und Kartenbild sind im HTML-Kurs beschrieben. Quellen und Lizenzen finden Sie auf der Materialseite und in documentation/quellen.md.

Quellen / Anschluss an die HTML-Lernumgebung:
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-00_overview.html
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-01_datenmodelle.html
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-02_qgigs.html
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-03_datenquellen.html
https://geomoer.github.io/moer-bsc-geodaten/unit10/unit10-04_assignment.html
https://geomoer.github.io/moer-bsc-geodaten/material/qgis-kernpfade.html#unit10
https://docs.qgis.org/3.44/de/docs/user_manual/
https://www.hlnug.de/themen/geografische-informationssysteme/geodienste/naturschutz
https://geodienste-umwelt.hessen.de/arcgis/services/inspire/schutzgebiete/MapServer/WmsServer

## 34 · Vielen Dank für Ihre Aufmerksamkeit

Geodaten · Unit 10 · Fachbereich 19, Philipps-Universität Marburg.

Quellen / Anschluss an die HTML-Lernumgebung:
GeoMOER · Universität Marburg, FB19 · Präsentationsvorlagen.

