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

Die Gewässerlinien und das Höhenraster können Sie im Marburger Projekt auch ohne Internetverbindung anzeigen. Wie bekommen Sie zusätzlich die Naturschutzgebiete an der Lahn in die Karte? Für diesen Überblick kann ein Server QGIS ein passendes Kartenbild liefern. Wir zeigen das in der [gemeinsamen Demonstration](#einen-wms-in-qgis-einbinden).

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

Der Schutzgebiets-Dienst aus der Sitzung ist beim [HLNUG](https://www.hlnug.de/themen/geografische-informationssysteme/geodienste/naturschutz) beschrieben. Über das [Geoportal Hessen](https://www.geoportal.hessen.de/) können Sie freiwillig weitere Themen recherchieren.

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

Die WMS-Demonstration ergänzt die Arbeit mit den lokalen Dateien. Wer sie auf dem eigenen Gerät nacharbeiten möchte, kann die folgenden Schritte im bereits geprüften Marburger Projekt ausprobieren. Für den Offline-Vergleich liegen `ersatz/wms_schutzgebiete.png`, `ersatz/wms_capabilities.xml` und `documentation/quellen.md` im Übungspaket.

Für die Übung wird folgende Verbindung verwendet:

| Angabe | Wert |
|---|---|
| Name der Verbindung | HLNUG Schutzgebiete Hessen |
| WMS-Dienstadresse | `https://geodienste-umwelt.hessen.de/arcgis/services/inspire/schutzgebiete/MapServer/WmsServer` |
| auszuwählender Layer | `Naturschutzgebiete` |
| Metadatenseite | [HLNUG: Geodienste Naturschutz](https://www.hlnug.de/themen/geografische-informationssysteme/geodienste/naturschutz) |
| Ersatzmaterial bei Ausfall | `ersatz/wms_schutzgebiete.png`, `ersatz/wms_capabilities.xml`, `documentation/quellen.md` im [Marburger Übungspaket und Anleitung]({{ '/material/marburg.html' | relative_url }}) |

### 1. Datenquellenverwaltung öffnen
{: id="1-datenquellenmanager-öffnen"}

Öffnen Sie in QGIS die **Datenquellenverwaltung** und wählen Sie den Bereich **WMS/WMTS**.

### 2. Verbindung anlegen

1. Erstellen Sie eine neue Verbindung.
2. Tragen Sie einen eindeutigen Namen ein.
3. Fügen Sie die bereitgestellte Dienstadresse ein.
4. Speichern Sie die Verbindung.

Für frei zugängliche Dienste sind normalerweise keine Zugangsdaten nötig. Verwenden Sie Anmeldedaten nur, wenn der Anbieter dies ausdrücklich vorsieht.

### 3. Verbindung herstellen

Wählen Sie die gespeicherte Verbindung und stellen Sie die Verbindung zum Server her. QGIS ruft die vom Dienst angebotenen Informationen ab und zeigt die verfügbaren Layer an.

Prüfen Sie:

* Titel und Beschreibung der Layer,
* mögliche Unterlayer,
* angebotene Bildformate,
* verfügbare Koordinatenreferenzsysteme und
* gegebenenfalls verfügbare Stile.

### 4. Layer hinzufügen

1. Wählen Sie den vorgesehenen WMS-Layer aus.
2. Fügen Sie ihn dem Projekt hinzu.
3. Schließen Sie die Datenquellenverwaltung.
4. Verschieben Sie den WMS im Layer-Bereich an eine sinnvolle Position.
5. Zoomen Sie auf Ihr Untersuchungsgebiet.

Ein flächendeckender WMS liegt meist unter eigenen Punkt-, Linien- und Polygonlayern, damit diese sichtbar bleiben.

## Den WMS untersuchen

Der Name des Layers, die verantwortliche Stelle und die unterstützten Koordinatenreferenzsysteme lassen sich in der Dienstbeschreibung nachlesen. Im Offline-Material enthält `wms_capabilities.xml` diese Angaben für den gespeicherten Stand des Dienstes. Das PNG zeigt sein Kartenbild. Aufgenommene Layer, Maßstab und Darstellung richten sich nach der Anfrage an den Server.

Manche WMS erlauben eine Sachabfrage an einer angeklickten Kartenposition. Für eine räumliche Analyse, etwa die Auswahl aller Nachweispunkte innerhalb von Schutzgebieten, brauchen wir die Geometrien der Gebiete. Diese liefert im Marburger Paket der lokale Vektorlayer `schutzgebiete`.

## Lokale Daten und WMS kombinieren

Im selben Kartenausschnitt können Sie einen lokalen Layer und den WMS übereinanderlegen. Blenden Sie dafür das Höhenraster vorübergehend aus und lassen Sie `gewaesser` über dem WMS zeichnen. Beim Ausblenden des WMS verschwinden die Schutzgebiete aus der Ansicht. Die Gewässerlinien stammen weiterhin aus dem lokalen GeoPackage. Ihre Attribute lassen sich auch offline in der Tabelle öffnen. QGIS kann beide Quellen gemeinsam darstellen, wenn ihre räumlichen Bezugssysteme bekannt sind.

Wer den Vergleich nacharbeitet, kann anschließend den lokalen Projektstand wiederherstellen, indem der WMS aus dem Projekt entfernt und das Höhenraster eingeblendet wird.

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

Beide Ansichten zeigen das Naturschutzgebiet **Lahnknie bei Michelbach** im selben Ausschnitt. Er ist 2,8 km breit und 2,4 km hoch. Norden liegt oben. Was können Sie mit der Fläche jeweils tun?

<div class="u10-reihe u10-dienst">
  <div>
    <strong>WMS · Kartenbild</strong>
    <a href="{{ '/assets/images/unit10/wms-lahnknie.png' | relative_url }}"><img src="{{ '/assets/images/unit10/wms-lahnknie.png' | relative_url }}" alt="Die violette Schraffur im WMS-Kartenbild zeigt die Lage des Naturschutzgebiets Lahnknie bei Michelbach."></a>
    <p>Die Schraffur zeigt, wo das Gebiet liegt. Die Striche gehören zum Kartenbild.</p>
  </div>
  <div>
    <strong>GeoPackage · Polygon</strong>
    <a href="{{ '/assets/images/unit10/lahnknie-polygon.svg' | relative_url }}"><img src="{{ '/assets/images/unit10/lahnknie-polygon.svg' | relative_url }}" alt="Das lokale Polygon NSG:358 bildet im selben Ausschnitt die Fläche des Naturschutzgebiets grün ab."></a>
    <p>In QGIS können Sie die Fläche im Layer <code>schutzgebiete</code> auswählen. Unten sehen Sie drei Attribute der zugehörigen Tabellenzeile.</p>
  </div>
</div>

| `quell_id` | `name` | `kategorie` |
|---|---|---|
| NSG:358 | Lahnknie bei Michelbach | NSG |

*Darstellung auf der Grundlage von Daten des Hessischen Ministeriums für Landwirtschaft und Umwelt, Weinbau, Forsten, Jagd und Heimat (HMLU). [HLNUG, WMS Naturschutzgebiete](https://www.hlnug.de/themen/geografische-informationssysteme/geodienste/naturschutz), Abruf am 14.12.2026. Das Polygon stammt aus dem [Marburger Übungspaket]({{ '/material/marburg.html' | relative_url }}). Beide Ansichten verwenden EPSG:25832. Die Datenstände können voneinander abweichen. Keine rechtsverbindliche Auskunft.*

**Welche Fundorte liegen im Schutzgebiet?** Für eine räumliche Auswahl brauchen wir die Gebietsgrenze und das Innere als auswertbare Geometrie. Beides liefert das lokale Polygon. Der lokale Layer `schutzgebiete` enthält zwölf Naturschutzgebiete und zehn FFH-Gebiete. Für den Vergleich mit dem WMS-Layer `Naturschutzgebiete` sind die zwölf Polygone mit dem Wert `NSG` im Attribut `kategorie` maßgeblich.

Die Dienstadresse, der Layername `Naturschutzgebiete`, der Anbieter, die Nutzungsangaben und die räumliche Referenz lassen sich anhand der Dienstbeschreibung und der Dateien im Paket nachvollziehen. Bei einer eigenen Abfrage ergänzen Sie das Zugriffsdatum in `documentation/processing_notes.md`. Haben Sie die gespeicherten Dateien verwendet, halten Sie dort den Offline-Vergleich fest.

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
