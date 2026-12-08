---
title: Einführung in QGIS
published: true
toc: true
header:
  image: assets/images/unit10/DataSwamp_Stage10.png
  image_description: "Luftbildlandschaft mit überlagerten Punkten, Linien, Polygonflächen und Rasterzellen"
  caption: "KI-generierte Illustration, bearbeitet für diesen Kurs"
---

<!-- Introtext: Vom konzeptionellen Datenmodell zur praktischen Arbeit in einem GIS. -->

> **Verbindlicher Praxisweg:** Die [QGIS-Kurzcheckliste für Unit 10]({{ '/material/qgis-kernpfade.html#unit10' | relative_url }}) führt vom neuen Projekt bis zur Kontrolle nach dem erneuten Öffnen. Die ausführlichen Abschnitte auf dieser Seite dienen zugleich zum Nachschlagen.

## Was ist ein GIS?

Ein **Geoinformationssystem**, kurz **GIS**, ist eine Softwareumgebung zum Erfassen, Verwalten, Darstellen, Untersuchen und Analysieren von Geodaten. Es verbindet räumliche Geometrien und Rasterwerte mit den zugehörigen Sachdaten.

Mit einem GIS können wir beispielsweise:

* Punkt-, Linien-, Polygon- und Rasterdaten gemeinsam darstellen,
* Eigenschaften einzelner Objekte untersuchen,
* Layer nach Attributen filtern und unterschiedlich symbolisieren,
* Koordinatenreferenzsysteme prüfen und transformieren,
* räumliche Beziehungen analysieren und
* Karten für die Weitergabe von Ergebnissen erstellen.

In diesem Kurs verwenden wir **QGIS 3.44.15 „Solothurn“**. QGIS ist ein freies und quelloffenes Geoinformationssystem, das auf verschiedenen Betriebssystemen genutzt werden kann.

> **Merksatz:** Ein GIS ist mehr als ein Zeichenprogramm für Karten. Es verknüpft räumliche Darstellung, Datenverwaltung und Analyse.

## Projekt, Layer und Datendatei

Zu Beginn müssen drei Begriffe klar voneinander unterschieden werden.

### QGIS-Projekt

Ein **QGIS-Projekt** speichert den aktuellen Arbeitsstand. Dazu gehören beispielsweise:

* die eingebundenen Layer,
* deren Reihenfolge und Darstellung,
* der aktuelle Kartenausschnitt,
* das CRS des Projekts und
* gegebenenfalls erstellte Kartenlayouts.

Die Projektdatei besitzt üblicherweise die Dateiendung `.qgz`. Sie enthält in der Regel nicht automatisch alle verwendeten Geodatensätze, sondern verweist auf deren Speicherorte.

### Layer

Ein **Layer** ist eine in QGIS eingebundene räumliche Informationsebene. Ein Projekt kann beispielsweise getrennte Layer für Straßen, Gewässer, Gemeindegrenzen und Höhenwerte enthalten.

Layer können aus lokalen Dateien, Datenbanken oder webbasierten Diensten stammen. Ihre Reihenfolge beeinflusst, was in der Kartenansicht sichtbar ist.

### Datendatei

Die **Datendatei** enthält die eigentlichen Geodaten. Eine Datei kann einen oder mehrere Layer enthalten. Beispiele sind ein GeoPackage, eine GeoJSON-Datei oder ein GeoTIFF.

| Begriff | enthält beziehungsweise beschreibt | Beispiel |
|---|---|---|
| Projekt | Arbeitsstand und Verweise | `unit10_einstieg.qgz` |
| Layer | in QGIS verwendete Informationsebene | `gewaesser` |
| Datendatei | gespeicherte Geodaten | `data_raw/marburg_basis.gpkg` |

> **Wichtig:** Wird nur die Projektdatei weitergegeben, fehlen auf einem anderen Rechner möglicherweise die zugehörigen Datendateien.

![Ein QGIS-Projekt speichert Einstellungen und Verweise; Layer beziehen ihre eigentlichen Daten aus Dateien oder Webdiensten.]({{ '/assets/images/unit10/projekt-layer-datei.svg' | relative_url }})

## Die QGIS-Oberfläche

Die genaue Anordnung kann je nach Betriebssystem und persönlicher Einstellung etwas unterschiedlich aussehen. Die grundlegenden Bereiche bleiben jedoch gleich.

### Menüleiste und Werkzeugleisten

Die **Menüleiste** bietet Zugriff auf die Funktionen von QGIS. Häufig verwendete Werkzeuge sind zusätzlich als Symbole in **Werkzeugleisten** erreichbar.

Am Anfang benötigen wir vor allem Werkzeuge zum:

* Öffnen und Speichern von Projekten,
* Hinzufügen von Daten,
* Vergrößern und Verkleinern des Kartenausschnitts,
* Verschieben der Karte,
* Auswählen von Features und
* Abfragen von Objektinformationen.

### Browser

Der **Browser** zeigt Datenquellen an, die QGIS öffnen kann. Dazu gehören Ordner und Dateien auf dem Rechner, GeoPackages, Datenbanken sowie eingerichtete Webdienste.

Viele Datensätze können aus dem Browser durch Doppelklick oder per Drag-and-drop in das Projekt geladen werden.

### Layer-Bereich

Der **Layer-Bereich** listet alle Layer des aktuellen Projekts auf. Hier können Layer:

* ein- und ausgeblendet,
* umbenannt,
* gruppiert,
* in ihrer Reihenfolge verändert und
* aus dem Projekt entfernt werden.

Das Entfernen eines Layers aus dem Projekt löscht normalerweise nicht die ursprüngliche Datendatei.

### Kartenansicht

Die **Kartenansicht** zeigt die sichtbaren Layer. Der dargestellte Ausschnitt kann verschoben, vergrößert und verkleinert werden. Die Kartenansicht ist keine eigene Datendatei, sondern eine aktuelle Darstellung der eingebundenen Daten.

### Statusleiste

Die **Statusleiste** enthält unter anderem Informationen zu Maßstab, Mauskoordinaten und dem CRS des Projekts. Diese Angaben helfen dabei, die aktuelle Darstellung räumlich einzuordnen.

![Schematische Übersicht der wichtigsten Bereiche einer QGIS-Oberfläche.]({{ '/assets/images/unit10/qgis-oberflaeche.svg' | relative_url }})

Die Abbildung ist ein Schema der Oberfläche. Position und Symbole einzelner Werkzeuge können je nach QGIS-Version, Betriebssystem und persönlicher Konfiguration abweichen.

## Einen Arbeitsordner vorbereiten

Entpacken Sie das vollständige [Marburger Übungspaket]({{ '/material/marburg.html' | relative_url }}). Öffnen Sie den Ordner mit der `README.md`. Für Unit 10 sind folgende Dateien wichtig. Die Projektdatei legen Sie selbst an.

```text
marburg_geodaten/
  README.md
  data_raw/
    marburg_basis.gpkg
    dgm_marburg_10m.tif
  data_output/
  documentation/
    quellen.md
    processing_notes.md
  unit10_einstieg.qgz
```

* In `data_raw` liegen unveränderte Ausgangsdaten.
* In `data_output` werden neu erzeugte Dateien gespeichert.
* In `documentation` liegen Quellenangaben und Arbeitsnotizen.
* Die Projektdatei liegt im übergeordneten Arbeitsordner.

Verwenden Sie eindeutige Dateinamen und vermeiden Sie es, Eingabedaten versehentlich zu überschreiben.

## Ein neues Projekt anlegen

1. Öffnen Sie QGIS und wählen Sie **Projekt → Neu**.
2. Klicken Sie unten rechts in der Statusleiste auf die Anzeige des Projekt-Koordinatenreferenzsystems. In der deutschen Oberfläche steht dafür auch die Abkürzung **KBS**. Suchen Sie nach `25832`, wählen Sie **ETRS89 / UTM zone 32N** und bestätigen Sie die Auswahl. Unten rechts sollte jetzt `EPSG:25832` stehen.
3. Wählen Sie **Projekt → Speichern als …** und speichern Sie `unit10_einstieg.qgz` im Ordner neben der `README.md`.

Das Projekt-CRS bestimmt, in welchem Koordinatenreferenzsystem die Layer gemeinsam in der Kartenansicht dargestellt werden. QGIS kann Layer mit unterschiedlichen bekannten CRS für die Anzeige dynamisch in das Projekt-CRS transformieren.

> **Achtung:** Die dynamische Darstellung verändert nicht automatisch das CRS der ursprünglichen Datendatei.

## Lokale Daten laden

QGIS bietet mehrere Wege, lokale Geodaten zu öffnen. Zwei besonders wichtige sind:

* über den **Browser** und
* über die **Datenquellenverwaltung**.

### Über den Browser

1. Navigieren Sie im Browser zum Arbeitsordner.
2. Öffnen Sie den Ordner `data_raw`.
3. Prüfen Sie, welche Datensätze QGIS erkennt.
4. Ziehen Sie einen Datensatz in die Kartenansicht oder doppelklicken Sie auf den gewünschten Layer.

### Über die Datenquellenverwaltung
{: id="über-den-datenquellenmanager"}

1. Öffnen Sie die **Datenquellenverwaltung**.
2. Wählen Sie je nach Dateityp **Vektor** oder **Raster**. Sie können den passenden Bereich auch direkt über **Layer → Layer hinzufügen → Vektorlayer hinzufügen …** oder **Rasterlayer hinzufügen …** öffnen.
3. Wählen Sie die Datei aus.
4. Fügen Sie den gewünschten Layer dem Projekt hinzu.

Nach dem Laden erscheint der Layer im Layer-Bereich und – sofern Position und CRS korrekt sind – in der Kartenansicht.

## In der Karte navigieren

Für die erste Orientierung genügen wenige Werkzeuge:

* **Verschieben:** Kartenausschnitt bewegen, ohne die Daten zu verändern.
* **Vergrößern und Verkleinern:** Maßstab der Darstellung ändern.
* **Auf Layer zoomen:** Kartenausschnitt auf die räumliche Ausdehnung eines Layers setzen.
* **Gesamtausdehnung anzeigen:** alle sichtbaren Daten in der Kartenansicht erfassen.

Wenn ein geladener Layer nicht sichtbar erscheint, zoomen Sie zunächst auf seine Ausdehnung. Bleibt er an einer unplausiblen Stelle, prüfen Sie Datenquelle und CRS.

## Layer organisieren

Die Reihenfolge im Layer-Bereich entspricht einer Stapelung von oben nach unten. Oben liegende Flächen- oder Rasterlayer können darunterliegende Layer verdecken.

Mit dem Kontrollkästchen neben dem Layernamen blenden Sie die Ebene ein oder aus. Ziehen Sie den Namen mit der Maus nach oben oder unten, um die Zeichenreihenfolge zu ändern. Im Marburger Projekt liegt `gewaesser` über dem Höhenraster, damit die Linien auf der Geländedarstellung sichtbar sind. Im Layer-Bereich können Sie auch Anzeigenamen vergeben und zusammengehörige Ebenen gruppieren.

Ein umbenannter Layer erhält im Projekt lediglich einen neuen Anzeigenamen. Der Name der ursprünglichen Datendatei wird dadurch nicht verändert.

[![Dieselben zwei Punkte sind unter einer deckenden Polygonfläche verborgen. Werden die Punkte im Layerstapel nach oben verschoben, sind beide sichtbar. Daten und Ausschnitt bleiben unverändert.]({{ '/assets/images/unit10/layerreihenfolge.svg' | relative_url }})]({{ '/assets/images/unit10/layerreihenfolge.svg' | relative_url }})

*Im schematischen Vergleich ändert sich ausschließlich die Reihenfolge zweier Layer. Ein verdeckter Punkt ist weiterhin in der Attributtabelle vorhanden. Prüfen Sie bei scheinbar fehlenden Daten deshalb auch Reihenfolge und Füllung.*

## Features und Attribute untersuchen

Bei einem Vektorlayer können Sie räumliche Objekte und ihre Sachdaten gemeinsam untersuchen.

### Objektinformationen abfragen

Aktivieren Sie den gewünschten Layer und verwenden Sie das Werkzeug zum **Abfragen von Objekten**. Klicken Sie anschließend auf ein Feature in der Karte. QGIS zeigt die zugehörigen Attribute an.

### Attributtabelle öffnen

Öffnen Sie über das Kontextmenü eines Vektorlayers die **Attributtabelle**. Prüfen Sie:

* Wie viele Zeilen und Spalten enthält die Tabelle?
* Welche Spalte könnte als eindeutige ID dienen?
* Welche Datentypen besitzen die Attribute?
* Welches Tabellenobjekt gehört zu einem ausgewählten Feature?

Die Auswahl ist miteinander verknüpft: Ein in der Karte ausgewähltes Feature kann in der Tabelle hervorgehoben werden und umgekehrt.

## Eigenschaften und CRS eines Layers prüfen

Öffnen Sie die Eigenschaften eines Layers und suchen Sie nach Informationen zu:

* Datenquelle und Speicherort,
* Geometrietyp beziehungsweise Rastertyp,
* räumlicher Ausdehnung,
* Koordinatenreferenzsystem,
* Attributfeldern oder Rasterbändern und
* Darstellung beziehungsweise Symbolisierung.

Notieren Sie den EPSG-Code des Layers und vergleichen Sie ihn mit dem Projekt-CRS. Unterschiedliche CRS sind nicht automatisch ein Fehler, solange sie korrekt definiert sind und QGIS sie für die Darstellung transformieren kann.

**Demonstration mit dem Marburger Projekt:** Für eine Kartenanzeige in Grad lässt sich unten rechts das Projekt-CRS auf `EPSG:4326` umstellen. Unter **Eigenschaften → Information** zeigt der Layer `gewaesser` weiterhin `EPSG:25832` und dieselbe Ausdehnung in Metern. QGIS rechnet die Positionen für die Anzeige um. Das Zuweisen eines Layer-CRS ist ein anderer Vorgang: Bei fehlender oder falscher Kennung wird das aus der Quelle belegte CRS angegeben. Für den weiteren Kursweg steht das Projekt wieder auf `EPSG:25832`.

## Praktische Übung

Sie können den Praxisweg aus der Sitzung in QGIS 3.44.15 mit dem [Marburger Übungspaket]({{ '/material/marburg.html' | relative_url }}) nachvollziehen. Das Ergebnis ist ein gespeichertes Projekt mit Gewässerlinien und Geländehöhen.

1. **Projekt anlegen.** Folgen Sie den Schritten unter [Ein neues Projekt anlegen](#ein-neues-projekt-anlegen). Die Projektdatei heißt `unit10_einstieg.qgz`, das Projekt-CRS ist `EPSG:25832`.
2. **Gewässer laden.** Öffnen Sie im Browser-Bedienfeld von QGIS den Ordner `data_raw`. Klappen Sie `marburg_basis.gpkg` auf und doppelklicken Sie auf den enthaltenen Layer `gewaesser`.
3. **Höhenraster laden.** Doppelklicken Sie im selben Ordner auf `dgm_marburg_10m.tif`. Ziehen Sie im Layer-Bereich `gewaesser` über `dgm_marburg_10m` und setzen Sie bei beiden Layern das Häkchen.
4. **Kartenausschnitt einstellen.** Klicken Sie mit der rechten Maustaste auf den Rasterlayer und wählen Sie **Auf Layer zoomen**. Das Raster zeigt Geländehöhen für einen Teil der Region. In diesem Ausschnitt liegen die Gewässerlinien über dem Raster. Wenn Sie den Gewässerlayer ausblenden, bleibt das Gelände sichtbar. Blenden Sie die Gewässer anschließend wieder ein.
5. **Karte und Tabelle verbinden.** Aktivieren Sie im Layer-Bereich `gewaesser`. Markieren Sie mit dem Auswahlwerkzeug eine sichtbare Linie. Klicken Sie mit der rechten Maustaste auf den Gewässerlayer und wählen Sie **Attributtabelle öffnen**. Die vollständige Tabelle enthält 412 Gewässerobjekte. Beschränken Sie die Anzeige unten in der Tabelle auf die ausgewählten Objekte. Lesen Sie die `quell_id` Ihrer markierten Linie ab. Zum Vergleich: Die Zeile mit der `quell_id` 23608 gehört zu einem Abschnitt des Mühlgrabens. Ihre eigene Auswahl kann eine andere Kennung haben.
6. **Quellen dokumentieren.** Öffnen Sie für jeden Layer die Eigenschaften und lesen Sie unter **Information** die Quelle, das Koordinatenreferenzsystem und die räumliche Ausdehnung ab. In `documentation/processing_notes.md` finden Sie unter **Unit 10** die Pfade in den Zeilen **Vektor** und **Raster**. Ergänzen Sie in der Zeile **Datenmodelle und Layer-CRS geprüft** für jeden Layer das Modell, den EPSG-Code und die Ausdehnung. Beide Quellen verwenden `EPSG:25832`. Der Gewässerlayer enthält Linien. Das DGM speichert Höhenwerte in 2 000 × 2 000 Rasterzellen von jeweils 10 × 10 m. Die Gewässerlinien reichen über den Rasterausschnitt hinaus.
7. **Projekt wieder öffnen.** Speichern Sie über **Projekt → Speichern** und wählen Sie anschließend **Projekt → QGIS beenden**. Starten Sie QGIS erneut. Wählen Sie **Projekt → Öffnen …** und öffnen Sie `unit10_einstieg.qgz` aus Ihrem Arbeitsordner.
8. **Ergebnis prüfen.** Die Gewässerlinien sollten wieder vor dem Höhenraster zu sehen sein. Schalten Sie den Gewässerlayer aus und wieder ein. Wenn dabei nur die Linien verschwinden und wieder erscheinen, sind beide Datenquellen erreichbar und werden gezeichnet. Tragen Sie das Ergebnis in die Protokollzeile **Projekt nach erneutem Öffnen vollständig** ein.

Die Ausdehnungen aus den Layereigenschaften können Sie mit der folgenden Tabelle vergleichen. Die Werte sind auf ganze Meter gerundet und beziehen sich auf `EPSG:25832`.

| Layer | Ostwert min.–max. (m) | Nordwert min.–max. (m) |
|---|---:|---:|
| `gewaesser` | 461 784–498 204 | 5 608 586–5 647 018 |
| `dgm_marburg_10m` | 474 000–494 000 | 5 619 000–5 639 000 |

## Typische Probleme

| Problem | mögliche Ursache | erster Prüfschritt |
|---|---|---|
| Layer wird nicht angezeigt | Kartenausschnitt liegt an anderer Stelle | auf Layerausdehnung zoomen |
| Layer liegt an falscher Position | CRS fehlt oder ist falsch zugewiesen | Layer-CRS und Metadaten prüfen |
| Projekt zeigt ein rotes Ausrufezeichen | Datendatei wurde verschoben oder umbenannt | Datenpfad reparieren |
| Attributtabelle lässt sich nicht öffnen | gewählter Layer ist kein Vektorlayer | Datenmodell prüfen |
| ein Layer verdeckt andere | ungünstige Layerreihenfolge | Reihenfolge im Layer-Bereich ändern |
| Änderungen fehlen nach Neustart | Projekt wurde nicht gespeichert | Projekt erneut speichern |

## Zusammenfassung

* QGIS verbindet räumliche Darstellung, Datenverwaltung und Analyse.
* Ein Projekt speichert den Arbeitsstand und verweist auf die verwendeten Datenquellen.
* Layer sind räumliche Informationsebenen innerhalb eines Projekts.
* Browser, Layer-Bereich, Kartenansicht, Werkzeugleisten und Statusleiste bilden die wichtigsten Teile der Oberfläche.
* Vektor- und Rasterdaten können über den Browser oder die Datenquellenverwaltung geladen werden.
* Bei Vektorlayern sind Features in der Karte mit Zeilen der Attributtabelle verknüpft.
* Das CRS von Layer und Projekt sollte geprüft, aber nicht miteinander verwechselt werden.
* Eine klare Ordnerstruktur und regelmäßiges Speichern verhindern viele typische Fehler.

## Weiterführende Informationen

* [QGIS-Benutzerhandbuch](https://docs.qgis.org/3.44/de/docs/user_manual/)
* [QGIS-Oberfläche](https://docs.qgis.org/3.44/de/docs/user_manual/introduction/qgis_gui.html)
* [Daten in QGIS öffnen](https://docs.qgis.org/3.44/de/docs/user_manual/managing_data_source/opening_data.html)
* [Arbeiten mit QGIS-Projekten](https://docs.qgis.org/3.44/de/docs/user_manual/introduction/project_files.html)
