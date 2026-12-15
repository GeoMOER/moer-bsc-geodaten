---
title: Einführung in QGIS
published: true
toc: true
header:
  image: assets/images/unit10/DataSwamp_Stage10.png
  image_description: "Luftbildlandschaft mit überlagerten Punkten, Linien, Polygonflächen und Rasterzellen"
  caption: "KI-generierte Illustration, bearbeitet für diesen Kurs"
---

{% include unit10-bildstil.html %}

<!-- Introtext: Vom konzeptionellen Datenmodell zur praktischen Arbeit in einem GIS. -->

**Ihr Ziel ist eine Karte mit der Station Firmaneiplatz und den Gewässern über dem Gelände.** Die [Kurzcheckliste]({{ '/material/qgis-kernpfade.html' | relative_url }}#unit10) führt Sie durch beide Arbeitsphasen. Wenn Sie einen einzelnen Schritt nachlesen möchten, springen Sie direkt zur [praktischen Übung](#praktische-übung).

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

Die Projektdatei hat die Endung `.qgz`. Im Marburger Projekt verweist sie auf die beiden Datendateien im Ordner `data_raw`. Ein **relativer Pfad** beschreibt den Weg von der Projektdatei zur Datenquelle. So bedeutet `./data_raw/dgm_marburg_10m.tif`, dass QGIS im Unterordner `data_raw` neben der Projektdatei nach dem Höhenraster sucht. Wenn Sie den gesamten Ordner kopieren, bleibt dieser Weg gleich.

### Layer

Ein **Layer** ist eine in QGIS eingebundene räumliche Informationsebene. Ein Projekt kann beispielsweise getrennte Layer für Straßen, Gewässer, Gemeindegrenzen und Höhenwerte enthalten.

Layer können aus lokalen Dateien, Datenbanken oder webbasierten Diensten stammen. Ihre Reihenfolge beeinflusst, was in der Kartenansicht sichtbar ist.

### Datendatei

Eine **Datendatei** enthält die eigentlichen Geodaten. Ein **GeoPackage** ist eine Datei mit der Endung `.gpkg`, in der mehrere Tabellen mit Geodaten liegen können. In einer solchen Tabelle gehören die Geometrie und die beschreibenden Angaben zu einem Objekt zusammen.

Klappen Sie im QGIS-Browser `data_raw/marburg_basis.gpkg` auf. Die Symbole neben den Tabellennamen zeigen die Geometrietypen.

![Der QGIS-Browser zeigt im GeoPackage marburg_basis.gpkg die Tabellen firmaneiplatz, gewaesser, orientierung, schutzgebiete und untersuchungsgebiet.]({{ '/assets/images/unit10/qgis-geopackage.png' | relative_url }})

Aus dieser Datei laden Sie zuerst zwei Layer. `firmaneiplatz` zeigt die Messstation als Punkt und `gewaesser` die Gewässer als Linien. Für den späteren [Vergleich mit einem Kartenbild](unit10-03_datenquellen.html#kurze-übung) nutzen wir die Flächen aus `schutzgebiete`. Das Höhenraster liegt in einer eigenen Datei mit der Endung `.tif`.

| Begriff | enthält beziehungsweise beschreibt | Beispiel |
|---|---|---|
| Projekt | Arbeitsstand und Verweise | `unit10_einstieg.qgz` |
| Layer | in QGIS verwendete Informationsebene | `gewaesser` |
| Datendatei | gespeicherte Geodaten | `data_raw/marburg_basis.gpkg` |

> **Wichtig:** Wird nur die Projektdatei weitergegeben, fehlen auf einem anderen Rechner möglicherweise die zugehörigen Datendateien.

![Ein QGIS-Projekt speichert Einstellungen und Verweise; Layer beziehen ihre eigentlichen Daten aus Dateien oder Webdiensten.]({{ '/assets/images/unit10/projekt-layer-datei.svg' | relative_url }})

## Die QGIS-Oberfläche

Diese Aufnahme zeigt das fertig gespeicherte Marburger Projekt nach dem erneuten Öffnen in QGIS 3.44.15 unter Linux. Die Position der Bedienfelder, Symbole und Farben kann auf Ihrem Gerät abweichen. Öffnen Sie das Bild für eine größere Ansicht.

[![QGIS mit Browser links oben, drei aktivierten Layern links unten, rotem Stationspunkt und blauen Gewässerlinien über dem Gelände rechts und EPSG:25832 unten rechts.]({{ '/assets/images/unit10/qgis-marburg.png' | relative_url }})]({{ '/assets/images/unit10/qgis-marburg.png' | relative_url }})

| Wo im Bild? | Woran orientieren Sie sich? |
|---|---|
| Links oben | Im **Browser** suchen Sie die Dateien des entpackten Ordners. |
| Links unten | Im Bereich **Layer** liegen der Stationspunkt und die Gewässer über dem Höhenraster. Die Häkchen schalten die Ebenen ein und aus. |
| Rechts | In der **Kartenansicht** sehen Sie den beschrifteten Firmaneiplatz und blaue Linien über dem Gelände. Außerhalb der verfügbaren Höhenwerte sind weiterhin Linien sichtbar. |
| Unten rechts | Die **Statusleiste** zeigt das Koordinatenreferenzsystem (CRS) des Projekts, hier `EPSG:25832`. |

*Aufnahme aus dem Kursprojekt. Die kleinen weißen Bereiche am Rand des Höhenbilds können durch fehlende Höhenwerte entstehen.*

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

## Einen Arbeitsordner vorbereiten

Entpacken Sie das vollständige [Marburger Übungspaket]({{ '/material/marburg.html' | relative_url }}). Öffnen Sie den Ordner mit der `README.txt`. Für Unit 10 sind folgende Dateien wichtig. Die Projektdatei legen Sie selbst an.

```text
marburg_geodaten/
  README.txt
  data_raw/
    marburg_basis.gpkg
    dgm_marburg_10m.tif
  data_output/
  documentation/
    quellen.txt
    unit10.txt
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
3. Wählen Sie **Projekt → Speichern als …** und speichern Sie `unit10_einstieg.qgz` im Ordner neben der `README.txt`.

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

1. Öffnen Sie oben im Menü **Layer → Datenquellenverwaltung** oder drücken Sie **Strg+L**.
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

Mit dem Kontrollkästchen neben dem Layernamen blenden Sie die Ebene ein oder aus. Ziehen Sie den Namen mit der Maus nach oben oder unten, um die Zeichenreihenfolge zu ändern. Im Marburger Projekt steht `firmaneiplatz` oben, `gewaesser` in der Mitte und `dgm_marburg_10m` unten. Im Layer-Bereich können Sie auch Anzeigenamen vergeben und zusammengehörige Ebenen gruppieren.

Ein umbenannter Layer erhält im Projekt lediglich einen neuen Anzeigenamen. Der Name der ursprünglichen Datendatei wird dadurch nicht verändert.

### Die Zeichenreihenfolge ausprobieren

Für diesen Vergleich betrachten wir nur Gewässer und Gelände. Die Linien sind blau. Beim Wechsel der Reihenfolge bleiben Kartenausschnitt und Daten gleich.

{% include unit10-layer.html %}

Die Rasterzellen im gezeigten Ausschnitt sind deckend. Liegt das Höhenraster oben, verdeckt es die Linien, obwohl beide Layer eingeschaltet sind. **In QGIS ziehen Sie `gewaesser` über `dgm_marburg_10m`.** Wenn dann nur die Linien auf den Wechsel des Häkchens reagieren, stimmt die Reihenfolge.

*Darstellung auf der Grundlage von Daten des Hessischen Landesamtes für Naturschutz, Umwelt und Geologie (HLNUG), [Gewässernetz 1:25.000](https://www.hlnug.de/themen/geografische-informationssysteme/geodienste/wasser), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Geländehöhen aus dem ATKIS DGM1 von Hessen Geodatenmanagement, [dl-de/zero-2-0](https://www.govdata.de/dl-de/zero-2-0). Ausschnitt und Vereinfachung für den Kurs. [Daten und Bearbeitung]({{ '/material/marburg.html' | relative_url }})*

## Features und Attribute untersuchen

Bei einem Vektorlayer können Sie räumliche Objekte und ihre Sachdaten gemeinsam untersuchen.

### Objektinformationen abfragen

Aktivieren Sie den gewünschten Layer und verwenden Sie das Werkzeug zum **Abfragen von Objekten**. Klicken Sie anschließend auf ein Feature in der Karte. QGIS zeigt die zugehörigen Attribute an. Für die markierte Tabellenzeile in der zweiten Aufgabe brauchen Sie das **Auswahlwerkzeug**.

### Attributtabelle öffnen

Öffnen Sie über das Kontextmenü eines Vektorlayers die **Attributtabelle**. Prüfen Sie:

* Wie viele Zeilen und Spalten enthält die Tabelle?
* Welche Spalte könnte als eindeutige ID dienen?
* Welche Datentypen besitzen die Attribute?
* Welches Tabellenobjekt gehört zu einem ausgewählten Feature?

Karte und Attributtabelle sind verknüpft. Aktivieren Sie in QGIS den Layer `gewaesser` und klicken Sie mit dem **Auswahlwerkzeug** auf eine einzelne Linie. Lassen Sie sich unten in der Attributtabelle nur die ausgewählten Objekte anzeigen. Bei genau einer ausgewählten Linie bleibt eine Zeile mit ihrer `quell_id` übrig. Hier sehen Sie den umgekehrten Weg von der Tabellenzeile zur Karte.

{% include unit10-lahn.html %}

Die Farben in Ihrem Projekt können anders aussehen. Achten Sie beim Abgleich auf die Kennung `quell_id`.

## Eigenschaften und CRS eines Layers prüfen

Öffnen Sie die Eigenschaften eines Layers und suchen Sie nach Informationen zu:

* Datenquelle und Speicherort,
* Geometrietyp beziehungsweise Rastertyp,
* räumlicher Ausdehnung,
* Koordinatenreferenzsystem,
* Attributfeldern oder Rasterbändern und
* Darstellung beziehungsweise Symbolisierung.

Notieren Sie den EPSG-Code des Layers und vergleichen Sie ihn mit dem Projekt-CRS. Unterschiedliche CRS sind nicht automatisch ein Fehler, solange sie korrekt definiert sind und QGIS sie für die Darstellung transformieren kann.

### Die Karte soll Grad anzeigen. Was ändern Sie?

Für die gemeinsame Ansicht ändern Sie **das Projekt-CRS** über die Anzeige unten rechts. Öffnen Sie danach beim Layer `gewaesser` über die rechte Maustaste **Eigenschaften → Information**. Vergleichen Sie die Kennung und die Ausdehnung vor und nach dem Wechsel.

| Was prüfen Sie? | Zu Beginn | Anzeige in Grad |
|---|---|---|
| Projekt-CRS | EPSG:25832 | EPSG:4326 |
| CRS von `gewaesser` | EPSG:25832 | EPSG:25832 |
| Ostwerte des Layers, gerundet | 461 784 bis 498 204 m | 461 784 bis 498 204 m |

**Für die Anzeige in Grad genügt der Wechsel des Projekt-CRS.** QGIS rechnet die Positionen für die Kartenansicht um. Stellen Sie das Projekt vor dem Speichern wieder auf `EPSG:25832`.

### Zuweisen, darstellen oder reprojizieren?

Der Firmaneiplatz ist im GeoPackage in `EPSG:25832` gespeichert. Der Punkt liegt bei rund **483 950 m Ost und 5 629 198 m Nord**. In `EPSG:4326` entspricht das **8,772181° Ost und 50,814287° Nord**. Der Ort ist derselbe. Was Sie in QGIS tun, hängt vom Ziel ab.

- **CRS zuweisen.** Fehlt die Kennung oder ist sie falsch, prüfen Sie zuerst die Angaben zur Quelle. Weisen Sie dem Layer das belegte CRS der vorhandenen Koordinaten zu. Die Zahlen bleiben gleich. Bei unserer Station stimmt die Kennung bereits.
- **Darstellen.** Soll nur die Karte Grad anzeigen, ändern Sie unten rechts das Projekt-CRS. Die Koordinaten in der Datei bleiben in Metern gespeichert.
- **Reprojizieren.** Soll eine neue Datei die Koordinaten in Grad enthalten, wählen Sie beim Export des Punktlayers `EPSG:4326` als Ziel-CRS. QGIS rechnet die Koordinaten um und speichert die neuen Werte in der Ausgabedatei.

[Zuweisen und Transformieren in Unit 09]({{ '/unit09/unit09-03_projektionen.html' | relative_url }}#crs-zuweisen-oder-daten-transformieren)

## Praktische Übung

Sie können den Praxisweg aus der Sitzung in QGIS 3.44.15 mit dem [Marburger Übungspaket]({{ '/material/marburg.html' | relative_url }}) nachvollziehen. Das Ergebnis ist ein gespeichertes Projekt mit dem Firmaneiplatz, Gewässerlinien und Geländehöhen.

### 1. Die Karte aufbauen

1. **Projekt anlegen.** Folgen Sie den Schritten unter [Ein neues Projekt anlegen](#ein-neues-projekt-anlegen). Die Projektdatei heißt `unit10_einstieg.qgz`, das Projekt-CRS ist `EPSG:25832`.
2. **Linien und Punkt laden.** Öffnen Sie im QGIS-Browser `data_raw` und klappen Sie `marburg_basis.gpkg` auf. Doppelklicken Sie zuerst auf `gewaesser`, dann auf `firmaneiplatz`. Der rote Punkt markiert Station 24 aus [Unit 09]({{ '/unit09/unit09-00_overview.html' | relative_url }}). Der Layer `orientierung` dient erst in Unit 14 der Stadtbeschriftung.
3. **Gelände ergänzen.** Doppelklicken Sie in `data_raw` auf `dgm_marburg_10m.tif`. Ordnen Sie die Layer mit der Maus von oben nach unten an. Oben steht `firmaneiplatz`, darunter `gewaesser`, ganz unten `dgm_marburg_10m`. Setzen Sie alle drei Häkchen.
4. **Kartenausschnitt einstellen.** Klicken Sie mit der rechten Maustaste auf das Raster und wählen Sie **Auf Layer zoomen**.

**Ihre Kontrolle.** Suchen Sie den beschrifteten Firmaneiplatz. Blenden Sie die Gewässer aus. Der Punkt und das Gelände bleiben sichtbar. Blenden Sie die Linien wieder ein. Vergleichen Sie Ihre Karte mit der [QGIS-Aufnahme](#die-qgis-oberfläche).

### 2. Die Karte prüfen und sichern

Öffnen Sie `documentation/unit10.txt` mit dem Editor (Notepad). Schreiben Sie Ihre Antworten direkt ans Zeilenende.

1. **Linie auswählen.** Aktivieren Sie `gewaesser` und markieren Sie mit dem Auswahlwerkzeug eine Linie. Öffnen Sie mit einem Rechtsklick auf den Layer die **Attributtabelle**. Lassen Sie unten nur ausgewählte Objekte anzeigen. Tragen Sie die Kennung der markierten Zeile bei **Meine quell_id** ein. Das Namensfeld darf leer sein.
2. **Gewässer und Gelände vergleichen.** Öffnen Sie für diese beiden Layer jeweils **Eigenschaften → Information**. Vergleichen Sie die Quelle mit dem vorgegebenen Pfad. Ergänzen Sie Datenmodell, EPSG-Code, kleinsten und größten Ost- und Nordwert sowie beim Raster die Zellgröße.
3. **Projekt wieder öffnen.** Prüfen Sie das Projekt-CRS `EPSG:25832`. Speichern Sie das Projekt und beenden Sie QGIS. Starten Sie QGIS neu und öffnen Sie `unit10_einstieg.qgz` über **Projekt → Öffnen …**.
4. **Ergebnis prüfen.** Sind alle drei Layer sichtbar? Schalten Sie die Gewässer aus und wieder ein. Halten Sie unter **Nach dem Neustart** fest, was Sie beobachten. Speichern Sie das Protokoll mit **Strg+S**.

### Das Protokoll vergleichen

Ein Lahnabschnitt hat die `quell_id` **27251**. Ihre Kennung hängt von der gewählten Linie ab. Der Gewässerlayer enthält Linien, das Gelände besteht aus Rasterzellen von 10 × 10 m. Beide verwenden `EPSG:25832`. Beim Ausblenden der Gewässer bleiben der Stationspunkt und das Gelände sichtbar.

Die Ausdehnungen aus den Layereigenschaften können Sie mit der folgenden Tabelle vergleichen. Die Werte sind auf ganze Meter gerundet und beziehen sich auf `EPSG:25832`.

| Layer | Ostwert min.–max. (m) | Nordwert min.–max. (m) |
|---|---:|---:|
| `gewaesser` | 461 784–498 204 | 5 608 586–5 647 018 |
| `dgm_marburg_10m` | 474 000–494 000 | 5 619 000–5 639 000 |

**Warum verlaufen Gewässerlinien auch durch weiße Bereiche?** Die Ausdehnung beschreibt das umschließende Rechteck eines Layers. Innerhalb des Rechtecks können Werte fehlen.

<div class="u10-ausdehnung">
  <a href="{{ '/assets/images/unit10/marburg-ausdehnung.svg' | relative_url }}"><img src="{{ '/assets/images/unit10/marburg-ausdehnung.svg' | relative_url }}" alt="Das Gewässernetz reicht über das 20 mal 20 Kilometer große Raster hinaus. Innerhalb des Rasters gibt es Flächen mit Höhenwerten und schraffierte Lücken."></a>
  <div>
    <strong>Die beiden Layer im Vergleich</strong>
    <p><span class="u10-zeichen" style="border:2px dashed #004899"></span>Der blau gestrichelte Rahmen umfasst alle 412 Gewässerlinien.</p>
    <p><span class="u10-zeichen" style="border:2px solid #b43e1d"></span>Das rotbraune Quadrat zeigt die Ausdehnung des Höhenrasters von 20 × 20 km.</p>
    <p><span class="u10-zeichen" style="background:#9ed6c4"></span>Grün zeigt Zellen mit Höhenwert.</p>
    <p><span class="u10-zeichen" style="background:repeating-linear-gradient(135deg,#faf7ed 0 4px,#c3a369 4px 5px)"></span>Die Schraffur zeigt Zellen ohne Höhenwert (NoData). In QGIS erscheinen sie hier weiß.</p>
  </div>
</div>

*Berechnet aus den beiden Dateien des [Marburger Übungspakets]({{ '/material/marburg.html' | relative_url }}). Gewässernetz 1:25.000 des HLNUG, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), für die Darstellung vereinfacht. Gelände aus dem ATKIS DGM1 von Hessen Geodatenmanagement, [dl-de/zero-2-0](https://www.govdata.de/dl-de/zero-2-0).*

**Nach dem Neustart** sollte Ihre Ansicht dem [Kursbeispiel](#die-qgis-oberfläche) entsprechen. Die Linienfarbe dürfen Sie frei wählen. Halten Sie auch fest, wenn Sie einen Dateipfad reparieren mussten.

## Typische Probleme

| Problem | mögliche Ursache | erster Prüfschritt |
|---|---|---|
| Layer wird nicht angezeigt | Kartenausschnitt liegt an anderer Stelle | auf Layerausdehnung zoomen |
| Layer liegt an falscher Position | CRS fehlt oder ist falsch zugewiesen | Layer-CRS und Metadaten prüfen |
| Projekt zeigt ein rotes Ausrufezeichen | Datendatei wurde verschoben oder umbenannt | Datenpfad reparieren |
| Attributtabelle lässt sich nicht öffnen | gewählter Layer ist kein Vektorlayer | Datenmodell prüfen |
| ein Layer verdeckt andere | ungünstige Layerreihenfolge | Reihenfolge im Layer-Bereich ändern |
| Änderungen fehlen nach Neustart | falsche Projektdatei geöffnet oder Änderungen nicht gespeichert | Projektdatei und Speicherort prüfen. Fehlende Änderungen erneut ausführen und speichern. |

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
