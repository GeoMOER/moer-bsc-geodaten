---
title: Geodaten finden und einbinden
published: true
toc: true
header:
  image: assets/images/unit10/DataSwamp_Stage10.png
  image_description: "Luftbildlandschaft mit überlagerten Punkten, Linien, Polygonflächen und Rasterzellen"
  caption: "KI-generierte Illustration, bearbeitet für diesen Kurs"
---

{% include unit10-bildstil.html %}

<!-- Introtext: Von lokalen Übungsdaten zu realen Geodatenquellen und webbasierten Diensten. -->

## Woher kommen Geodaten?

Im [GeoPackage](unit10-02_qgigs.html#datendatei) mit dem Firmaneiplatz und den Gewässern steckt auch die Tabelle `schutzgebiete`. Sie enthält die Schutzgebiete als Flächen. Dieselben Gebiete können Sie sich über das Internet als Kartenbild anzeigen lassen. Wann genügt das Bild und wann brauchen Sie die Flächen? Wir zeigen das in der [gemeinsamen Demonstration](#einen-wms-in-qgis-einbinden).

Geodaten werden unter anderem erhoben und veröffentlicht von:

* Vermessungs- und Katasterbehörden,
* Umwelt- und Naturschutzbehörden,
* statistischen Ämtern,
* Städten, Gemeinden und Landkreisen,
* Forschungseinrichtungen,
* internationalen Organisationen,
* Unternehmen sowie
* gemeinschaftlich getragenen Projekten wie OpenStreetMap.

Ein Datensatz ist nicht allein deshalb geeignet, weil er sich herunterladen oder in QGIS anzeigen lässt. Vor seiner Verwendung müssen Inhalt, räumliche Abdeckung, Aktualität, Qualität und Nutzungsbedingungen geprüft werden.

> **Merksatz:** Eine verlässliche Geodatenquelle liefert nicht nur Daten, sondern auch Informationen darüber, was die Daten bedeuten und wie sie entstanden sind.

## Geoportale und Open Data

Ein **Geoportal** ist ein Webangebot, über das räumliche Daten gesucht, betrachtet und teilweise heruntergeladen oder als Webdienst genutzt werden können. Geoportale bündeln häufig Daten verschiedener Behörden und Themenbereiche.

Typische Funktionen sind:

* Suche nach Themen, Orten oder Datensätzen,
* Vorschau in einer Webkarte,
* Anzeige von Metadaten,
* Download von Geodatendateien und
* Bereitstellung von Dienstadressen für GIS-Software.

**Open Data** bezeichnet Daten, die unter festgelegten offenen Bedingungen genutzt und weiterverwendet werden dürfen. „Im Internet sichtbar“ bedeutet jedoch nicht automatisch „frei verwendbar“. Prüfen Sie deshalb immer Lizenz, Quellenangabe und mögliche Einschränkungen.

Der Schutzgebiets-Dienst aus der Sitzung ist beim [Hessischen Landesamt für Naturschutz, Umwelt und Geologie (HLNUG)](https://www.hlnug.de/themen/geografische-informationssysteme/geodienste/naturschutz) beschrieben. Über das [Geoportal Hessen](https://www.geoportal.hessen.de/) können Sie freiwillig weitere Themen recherchieren.

## Metadaten prüfen

**Metadaten** sind Daten über Daten. Sie helfen zu beurteilen, ob ein Datensatz zur eigenen Fragestellung passt und korrekt interpretiert werden kann.

Prüfen Sie möglichst mindestens folgende Angaben:

| Frage | benötigte Metadaten |
|---|---|
| Was wird dargestellt? | Titel, Beschreibung, Variablen und Klassen |
| Wer ist verantwortlich? | herausgebende Stelle und Kontakt |
| Welches Gebiet wird abgedeckt? | räumliche Ausdehnung |
| Aus welchem Zeitraum stammen die Daten? | Erhebungsdatum und Aktualität |
| Wie detailliert sind die Daten? | Maßstab, Lagegenauigkeit oder Rasterauflösung |
| Wie sind die Daten räumlich referenziert? | CRS und EPSG-Code |
| Wie wurden die Daten erzeugt? | Erhebungs- und Verarbeitungsmethode |
| Darf ich die Daten verwenden? | Lizenz und Bedingungen der Quellenangabe |
| Wie kann ich sie beziehen? | Downloadformat oder Webdienst |

> **Wichtig:** Speichern Sie Metadaten und Quellenangaben gemeinsam mit den verwendeten Daten. Ein nicht mehr nachvollziehbarer Datensatz verliert einen großen Teil seines wissenschaftlichen Wertes.

## Download oder Webdienst?

![Ein Download erzeugt eine lokale, dokumentierbare Kopie; ein Webdienst liefert seine Antwort bei jeder Anfrage von einem externen Server.]({{ '/assets/images/unit10/download-webdienst.svg' | relative_url }})

Das Abrufdatum gibt an, wann Sie die Antwort des Servers erhalten haben. Wann die zugrunde liegenden Daten erhoben oder zuletzt überarbeitet wurden, erfahren Sie aus den Metadaten.

### Download

Bei einem **Download** wird eine Kopie des Datensatzes lokal gespeichert. Sie kann anschließend unabhängig vom Webangebot in QGIS geöffnet und – abhängig von Format und Lizenz – analysiert oder bearbeitet werden.

Vorteile:

* Daten bleiben für den dokumentierten Arbeitsstand verfügbar,
* Verarbeitung ist auch ohne Internetverbindung möglich,
* umfangreiche Analysen sind meist einfacher und
* die verwendete Version kann archiviert werden.

Nachteile:

* Dateien benötigen lokalen Speicherplatz,
* Aktualisierungen müssen selbst beschafft werden und
* große Datensätze können lange Lade- und Downloadzeiten verursachen.

### Webdienst

Bei einem **Webdienst** fragt QGIS Daten oder Kartenansichten über das Internet direkt von einem Server ab. Es wird nicht zwingend eine vollständige lokale Kopie gespeichert.

Vorteile:

* Daten werden zentral bereitgestellt,
* aktuelle Inhalte können ohne erneuten manuellen Download erscheinen und
* große Datenbestände lassen sich zunächst betrachten, ohne sie vollständig herunterzuladen.

Nachteile:

* eine Internetverbindung ist erforderlich,
* Verfügbarkeit und Geschwindigkeit hängen vom Server ab,
* Funktionen können eingeschränkt sein und
* Änderungen des Dienstes können die Reproduzierbarkeit beeinträchtigen.

## WMS: eine Karte als Dienst

Ein **Web Map Service**, kurz **WMS**, liefert auf Anfrage gerenderte Kartenbilder. QGIS übermittelt unter anderem den gewünschten Kartenausschnitt, die Bildgröße und das CRS. Der Server erzeugt daraus eine passende Kartenansicht.

Ein WMS eignet sich besonders:

* als Hintergrundkarte,
* zur visuellen Orientierung,
* zur Vorschau auf verfügbare Themen und
* zum Überlagern eigener Daten mit amtlichen Karteninhalten.

Ein WMS liefert normalerweise nicht die vollständigen zugrunde liegenden Vektorobjekte oder Rasterwerte. Daher können die dargestellten Features meist nicht wie ein lokaler Vektorlayer bearbeitet oder frei analysiert werden. Manche Dienste erlauben über eine Objektabfrage dennoch den Abruf begrenzter Sachinformationen für einen angeklickten Ort.

> **Merksatz:** Ein WMS liefert in erster Linie eine fertige Kartenansicht – nicht den vollständigen ursprünglichen Geodatensatz.

## WFS: Vektorobjekte als Dienst

Ein **Web Feature Service**, kurz **WFS**, stellt Vektorfeatures mit Geometrien und Attributen bereit. Anders als bei einem WMS erhält QGIS nicht nur ein Kartenbild, sondern räumliche Objekte, die – abhängig vom Dienst – abgefragt, gefiltert und analysiert werden können.

| Merkmal | WMS | WFS |
|---|---|---|
| überträgt vor allem | Kartenbild | Vektorfeatures |
| Geometrien und Attribute frei verfügbar | normalerweise nein | grundsätzlich ja |
| Darstellung | weitgehend vom Server vorgegeben | in QGIS veränderbar |
| typische Nutzung | Orientierung und Hintergrund | Abfrage und Analyse von Vektordaten |
| Datenmenge | oft vergleichsweise klein pro Bild | kann bei vielen Features groß werden |

WFS wird in dieser Unit nur zur Abgrenzung eingeführt. Die gemeinsame Demonstration konzentriert sich auf den WMS.

<!-- WMTS und WCS nur ergänzen, wenn sie im weiteren Kurs tatsächlich verwendet werden. -->

[![Dasselbe schematische Gebiet wird vom WMS als gerendertes Kartenbild geliefert, vom WFS als Geometrien mit Attributen wie ID und Gebietstyp. Einzelne WMS-Sachabfragen ersetzen keinen vollständigen Featurelayer.]({{ '/assets/images/unit10/wms-wfs.svg' | relative_url }})]({{ '/assets/images/unit10/wms-wfs.svg' | relative_url }})

*Der sichtbare Inhalt allein verrät nicht, welche Daten geliefert wurden. Für die räumliche Auswahl von Schutzgebieten brauchen wir die Geometrien, beispielsweise aus einem WFS oder einem Vektordownload.*

## Dienstadresse und Portalseite unterscheiden

Für die Verbindung in QGIS benötigen Sie die **Dienstadresse** des WMS. Das ist nicht immer dieselbe URL wie die sichtbare Seite des Geoportals.

Eine Portalseite ist für Menschen gestaltet und enthält Suche, Beschreibung und Vorschau. Die Dienstadresse ist ein technischer Endpunkt, über den QGIS standardisierte Anfragen an den Server sendet.

Geoportale kennzeichnen diese Adresse beispielsweise als:

* WMS-Adresse,
* Dienst-URL,
* GetCapabilities-URL oder
* Schnittstelle.

Kopieren Sie die angegebene Dienstadresse möglichst direkt aus den Metadaten. Versuchen Sie nicht, sie aus der Adresse der Webkarte zu erraten.

## Einen WMS in QGIS einbinden

In der Sitzung zeigen wir die Verbindung gemeinsam. Sie können sie freiwillig im Marburger Projekt ausprobieren. Der **Web Map Service (WMS)** des HLNUG liefert uns ein Kartenbild der Naturschutzgebiete. Für einen [Vergleich am Lahnknie](#kurze-übung) haben wir das Bild und die Fläche aus der lokalen Datei bereits vorbereitet.

### 1. Datenquellenverwaltung öffnen
{: id="1-datenquellenmanager-öffnen"}

Wählen Sie in QGIS oben in der Menüleiste **Layer → Datenquellenverwaltung** oder drücken Sie **Strg+L**. Klicken Sie links auf **WMS/WMTS** und oben auf **Neu**.

[![Die Datenquellenverwaltung in QGIS 3.44.15 zeigt links WMS/WMTS und oben die Schaltfläche Neu neben Verbinden.]({{ '/assets/images/unit10/qgis-datenquellenverwaltung.png' | relative_url }})]({{ '/assets/images/unit10/qgis-datenquellenverwaltung.png' | relative_url }})

### 2. Verbindung anlegen

Geben Sie unter **Verbindungsdetails** im Feld **Name** den Namen `HLNUG Schutzgebiete Hessen` ein. Unter diesem Namen finden Sie die Verbindung später wieder.

Kopieren Sie die folgende **Dienstadresse** vollständig in das Feld **URL** direkt darunter.

```text
https://geodienste-umwelt.hessen.de/arcgis/services/inspire/schutzgebiete/MapServer/WmsServer
```

[![Unter Verbindungsdetails steht im Feld Name der selbst gewählte Verbindungsname HLNUG Schutzgebiete Hessen und im Feld URL die vollständige Dienstadresse.]({{ '/assets/images/unit10/qgis-wms-verbindung.png' | relative_url }})]({{ '/assets/images/unit10/qgis-wms-verbindung.png' | relative_url }})

Für diesen öffentlichen Dienst brauchen Sie keine Anmeldung. Lassen Sie die übrigen Einstellungen unverändert und klicken Sie auf **OK**.

### 3. Verbindung herstellen

Wählen Sie im Bereich **WMS/WMTS** oben `HLNUG Schutzgebiete Hessen` aus und klicken Sie auf **Verbinden**. QGIS zeigt die Liste der verfügbaren Layer. Falls die Liste leer bleibt, prüfen Sie die Adresse im Feld **URL**. Bei einem Dienstausfall öffnen Sie das gespeicherte Bild `ersatz/wms_schutzgebiete.png` aus dem [Übungspaket]({{ '/material/marburg.html' | relative_url }}).

### 4. Layer hinzufügen

Wählen Sie **Naturschutzgebiete** und klicken Sie auf **Hinzufügen**, dann auf **Schließen**. Blenden Sie das Höhenraster aus. Ziehen Sie den WMS-Layer unter die Gewässerlinien. Schalten Sie den WMS aus und wieder ein. Nur die Darstellung der Schutzgebiete ändert sich.

## Den WMS untersuchen

Der Name des Layers, die verantwortliche Stelle und die unterstützten Koordinatenreferenzsysteme lassen sich in der Dienstbeschreibung nachlesen. Für den Offline-Vergleich finden Sie Anbieter, Layername und verwendetes CRS in `documentation/quellen.txt`. In der PNG-Datei sehen Sie das gespeicherte Kartenbild. Aufgenommene Layer, Maßstab und Darstellung richten sich nach der Anfrage an den Server.

Manche WMS erlauben eine Sachabfrage an einer angeklickten Kartenposition. Um eine einzelne Fläche auszuwählen und ihre Grenze zu verwenden, brauchen wir das Polygon. Im Marburger Paket liegt es im Vektorlayer `schutzgebiete`.

## Lokale Daten und WMS kombinieren

Im selben Kartenausschnitt können Sie einen lokalen Layer und den WMS übereinanderlegen. Blenden Sie dafür das Höhenraster vorübergehend aus und lassen Sie `firmaneiplatz` und `gewaesser` über dem WMS zeichnen. Beim Ausblenden des WMS verschwinden die Schutzgebiete aus der Ansicht. Die Gewässerlinien stammen weiterhin aus dem lokalen GeoPackage. Ihre Attribute lassen sich auch offline in der Tabelle öffnen. QGIS kann beide Quellen gemeinsam darstellen, wenn ihre räumlichen Bezugssysteme bekannt sind.

Falls Sie den WMS selbst geladen haben, entfernen Sie ihn nach dem Vergleich aus dem Projekt und blenden Sie das Höhenraster wieder ein. Sie sehen wieder Firmaneiplatz, Gewässer und Gelände.

## Typische Probleme

| Problem | mögliche Ursache | erster Prüfschritt |
|---|---|---|
| Verbindung schlägt fehl | Portalseite statt Dienstadresse verwendet | WMS-URL in den Metadaten prüfen |
| keine Layer werden aufgelistet | Server nicht erreichbar oder URL fehlerhaft | URL und Internetverbindung prüfen |
| WMS bleibt leer | Ausschnitt oder Maßstab ungeeignet | auf Untersuchungsgebiet zoomen |
| Layer liegen nicht übereinander | CRS-Information fehlt oder ist ungeeignet | Layer- und Projekt-CRS prüfen |
| Darstellung lädt sehr langsam | Server oder Verbindung ist ausgelastet | kleineren Ausschnitt wählen und erneut laden |
| Attributtabelle fehlt | WMS liefert ein Kartenbild | WFS oder Downloadmöglichkeit suchen |
| gewünschte Analyse ist nicht möglich | zugrunde liegende Daten fehlen | geeigneten Download oder Datendienst suchen |

## Datenquellen dokumentieren

Für jeden verwendeten Datensatz oder Dienst sollten mindestens folgende Angaben gespeichert werden:

* vollständiger Titel,
* herausgebende Stelle,
* URL der Portalseite beziehungsweise des Dienstes,
* Zugriffs- oder Downloaddatum,
* Datenstand oder Aktualisierungsdatum,
* räumliche Abdeckung und Auflösung beziehungsweise Maßstab,
* CRS,
* Lizenz und geforderte Quellenangabe sowie
* verwendeter Layer oder verwendete Datei.

Diese Informationen gehören zur wissenschaftlichen Dokumentation und werden später für Metadaten, Methodenbeschreibung und Quellenangaben benötigt.

## Beispiel aus der WMS-Demonstration
{: id="kurze-übung"}

**Wann reicht das Bild, wann hilft das Polygon?** Wir wechseln von der Marburger Übersicht zum Naturschutzgebiet **Lahnknie bei Michelbach**. Der Firmaneiplatz liegt außerhalb dieses Ausschnitts. Die beiden Karten zeigen dasselbe Gebiet auf 2,8 × 2,4 km. Norden liegt oben.

Links sehen Sie das Bild des WMS. Rechts sehen Sie das Polygon aus der Tabelle `schutzgebiete` in `marburg_basis.gpkg`. Beide Ansichten sind vorbereitet. Sie müssen für diesen Vergleich keinen weiteren Layer laden.

<div class="u10-reihe u10-dienst">
  <div>
    <strong>Kartenbild vom WMS</strong>
    <a href="{{ '/assets/images/unit10/wms-lahnknie.png' | relative_url }}"><img src="{{ '/assets/images/unit10/wms-lahnknie.png' | relative_url }}" alt="Die violette Schraffur im WMS-Kartenbild zeigt die Lage des Naturschutzgebiets Lahnknie bei Michelbach."></a>
    <p>Die violette Schraffur zeigt, wo das Gebiet liegt. Für die Orientierung reicht dieses Bild.</p>
  </div>
  <div>
    <strong>Polygon aus dem GeoPackage</strong>
    <a href="{{ '/assets/images/unit10/lahnknie-polygon.svg' | relative_url }}"><img src="{{ '/assets/images/unit10/lahnknie-polygon.svg' | relative_url }}" alt="Das lokale Polygon NSG:358 bildet im selben Ausschnitt die Fläche des Naturschutzgebiets grün ab."></a>
    <p>Wenn Sie im Layer <code>schutzgebiete</code> das grüne Polygon auswählen, markiert QGIS die zugehörige Tabellenzeile. Das kennen Sie schon von der Gewässerlinie.</p>
  </div>
</div>

| `quell_id` | `name` | `kategorie` |
|---|---|---|
| NSG:358 | Lahnknie bei Michelbach | NSG |

*Darstellung auf der Grundlage von Daten des Hessischen Ministeriums für Landwirtschaft und Umwelt, Weinbau, Forsten, Jagd und Heimat (HMLU). [HLNUG, WMS Naturschutzgebiete](https://www.hlnug.de/themen/geografische-informationssysteme/geodienste/naturschutz), Abruf am 14.12.2026. Das Polygon stammt aus dem [Marburger Übungspaket]({{ '/material/marburg.html' | relative_url }}). Beide Ansichten verwenden EPSG:25832. Die Datenstände können voneinander abweichen. Keine rechtsverbindliche Auskunft.*

Die Kennung `NSG:358` gehört zur Fläche „Lahnknie bei Michelbach“. `NSG` steht für Naturschutzgebiet. So lässt sich die Fläche auch in einer Tabelle mit vielen Gebieten eindeutig wiederfinden.

**Wann brauchen wir das Polygon?** In Unit 11 laden wir Beobachtungen von Feuersalamandern als Punkte. In Unit 12 prüfen wir an anderen Schutzgebieten, welche dieser Punkte im Gebiet liegen. Dazu vergleicht QGIS die Lage jedes Punktes mit der Fläche des jeweiligen Polygons.

Tragen Sie am Ende von `documentation/unit10.txt` das Datum des WMS-Abrufs aus der Vorführung ein. Wenn wir das gespeicherte Bild verwendet haben, tragen Sie „Ersatzbild“ ein. Speichern Sie mit **Strg+S**.

## Zusammenfassung

* Geodaten stammen von vielen unterschiedlichen öffentlichen, wissenschaftlichen und privaten Stellen.
* Geoportale helfen beim Suchen, Betrachten und Beziehen räumlicher Daten.
* Metadaten sind notwendig, um Eignung, Qualität, Aktualität und Nutzungsbedingungen zu beurteilen.
* Ein Download erzeugt eine lokale Kopie; ein Webdienst stellt Inhalte über das Internet bereit.
* Ein WMS liefert vor allem gerenderte Kartenbilder.
* Ein WFS stellt Vektorfeatures mit Geometrien und Attributen bereit.
* Für QGIS wird die technische Dienstadresse benötigt, nicht lediglich die Adresse einer Portalseite.
* Datenquelle, Layer, CRS, Lizenz und Zugriffsdatum müssen nachvollziehbar dokumentiert werden.

## Weiterführende Informationen

* [QGIS: WMS/WMTS Client](https://docs.qgis.org/3.44/de/docs/user_manual/working_with_ogc/ogc_client_support.html#wms-wmts-client)
* [QGIS-Übung zu Web Map Services](https://docs.qgis.org/3.44/de/docs/training_manual/online_resources/wms.html)
* [QGIS-Übung zu Web Feature Services](https://docs.qgis.org/3.44/de/docs/training_manual/online_resources/wfs.html)
