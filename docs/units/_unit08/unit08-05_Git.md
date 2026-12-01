---
title: Automation
published: true
toc: true
header:
  image: assets/images/unit08/DataSwamp_Stage08.png
  image_description: "Streuobstwiese"
  caption: "Image: ulrichstill [CC BY-SA 2.0 DE] via [wikimedia.org](https://commons.wikimedia.org/wiki/File:Tuebingen_Streuobstwiese.jpg)"
---

Im Kapitel zur Benennung von Dateien haben Sie gelernt, Bearbeitungsstände mit Dateinamen wie `_v01` und `_v02` zu unterscheiden. Das funktioniert, wird aber Scripten schnell unübersichtlich: Es entstehen viele Kopien, und niemand weiß, was sich zwischen `_v02` und `_v03` geändert hat. **Versionskontrolle** löst genau dieses Problem. In diesem Kapitel betrachten Sie, wie das mit dem Programm Git funktioniert.
 
## Was ist Git?
 
**Git** ist ein Programm, das den Verlauf einer Sammlung von Dateien festhält. Zu jedem Zeitpunkt, den Sie festlegen, speichert Git den aktuellen Stand und merkt sich, was sich seit dem letzten Stand geändert hat.
 
- Ein **Repository** ist ein Ordner, dessen Verlauf Git verwaltet (so etwas wie ein Projektordner).
- Ein **Commit** ist ein gespeicherter Bearbeitungsstand mit einer kurzen Nachricht, einem Datum und dem Namen der Person, die ihn angelegt hat.
- Der **Verlauf** (englisch *log*) ist die Liste aller Commits.
- Eine **Differenz** (englisch *diff*) zeigt, was sich zwischen zwei Ständen geändert hat.
Git ist das Programm auf Ihrem Rechner. GitHub und GitLab sind Plattformen im Netz, auf denen man ein Repository zusätzlich ablegen und mit anderen teilen kann.
 

 Genaue Anleitungen und How-Tos findet ihr m [Git-Book](https://git-scm.com/book/de/v2/Erste-Schritte-Was-ist-Versionsverwaltung%3F)

## Der grundlegende Ablauf
 
Git arbeitet zuerst vollständig auf Ihrem eigenen Rechner. Sie brauchen dafür weder ein Konto noch eine Internetverbindung.
 
**Einmalig pro Rechner:** Name und E-Mail festlegen. Sie erscheinen bei jedem Commit.
 
```
git config --global user.name "Vorname Nachname"
git config --global user.email "ihre.adresse@uni-marburg.de"
```
 
**Einmalig pro Projekt:** Ordner zum Repository machen.
 
```
cd Sensorprojekt_Marburg
git init
```
 
**Immer wieder, nach jedem sinnvollen Arbeitsschritt:** ändern, vormerken, speichern.
 
```
git status                                      # was hat sich geändert?
git add 02_Bearbeitete_Daten/temperatur.csv     # Änderung vormerken
git commit -m "Platzhalter -999 durch leere Zellen ersetzt"   # Stand speichern
git log --oneline                               # Verlauf anzeigen
```
 
Ein Commit gehört zu **einem** Arbeitsschritt, so wie eine Zeile im Bearbeitungsprotokoll. Die Nachricht sagt kurz, **was** geändert wurde und **warum**.
 
## Was kommt ins Repository, was nicht?
 
| Ins Repository | Besser nicht ins Repository |
|---|---|
| README, Datenwörterbuch, Protokoll | große Dateien (Satellitenbilder, Rasterdaten) |
| Skripte (R, Python, QGIS-Modelle) | Excel-Dateien (`.xlsx`): Git speichert sie, zeigt aber keine Zellen-Änderungen |
| kleine CSV-Dateien | Zugangsdaten, Passwörter |
| | personenbezogene Daten |
 
Für Ihr eigenes Datenmanagement reicht deshalb ein **lokales Repository** im Projektordner: Es führt Ihr Bearbeitungsprotokoll automatisch mit und lässt Sie jederzeit zu einem früheren Stand zurückgehen.
 
> **Wichtig:** Ein Repository, das nur auf Ihrem Rechner liegt, ist **kein Backup**. Es zählt als eine Kopie. Die 3-2-1-Regel (drei Kopien, zwei Medien, eine an anderem Ort) bleibt bestehen.
 
## GitHub und GitLab: wann und wozu?
 
Git ist das Programm auf Ihrem Rechner. **GitHub** und **GitLab** sind Dienste im Netz, auf denen eine Kopie Ihres Repositorys liegt. Man nennt diese Kopie das **Remote** (englisch für „Gegenstelle“). Sie brauchen einen solchen Dienst, wenn Sie
 
- eine **zweite Kopie an einem anderen Ort** haben wollen (hilft bei der 3-2-1-Regel, für Textdateien),
- mit **anderen gemeinsam** an Skripten oder Dokumenten arbeiten,
- von **mehreren Rechnern** aus arbeiten.  

| | GitHub | GitLab der Uni Marburg (GitLab_UMR) |
|---|---|---|
| Betreiber | Firma (Microsoft), Server meist außerhalb der EU | Rechenzentrum (HRZ) der Universität |
| Anmeldung | eigenes Konto | Uni-Account |
| Geeignet für | offene Projekte, Software | Lehre, Forschung, Studium |
 
Für Kursprojekte und Forschungsdaten ist das Uni-GitLab die naheliegende Wahl, weil Daten an der eigenen Hochschule bleiben. Es gibt aber auch Lösungen auf Github für Klassenarbeiten.
 
**Der Ablauf mit Remote** (einmalig einrichten, danach nur noch `push`):
 
```
git remote add origin <Adresse des Projekts>   # Gegenstelle bekannt machen
git push -u origin main                        # Verlauf hochladen (beim ersten Mal)
 
git push                                       # später: neue Commits hochladen
git pull                                       # Änderungen anderer herunterladen
git clone <Adresse des Projekts>               # Projekt auf einem neuen Rechner holen
```
 
Der Ablauf in Worten: Sie arbeiten lokal und committen nach jedem Schritt. Am Ende eines Arbeitstags laden Sie mit `git push` den Verlauf hoch. Auf einem anderen Rechner holen Sie ihn mit `git clone` oder `git pull` wieder ab.