# FlexiSort – Smart File Organizer with Python

## Projektübersicht

FlexiSort ist eine Python-basierte Desktop-Anwendung zur automatischen Organisation von Dateien.

Der Benutzer kann einen Ordner auswählen, woraufhin das Programm die enthaltenen Dateien analysiert, anhand ihrer Dateiendungen kategorisiert und automatisch in passende Ordner verschiebt.

Zur Verbesserung der Benutzerfreundlichkeit wurde zusätzlich eine grafische Benutzeroberfläche mit Tkinter entwickelt.

---

## Ziel des Projekts

Im Alltag sammeln sich häufig viele verschiedene Dateien in einem Ordner an, beispielsweise im Downloads-Ordner.

Die manuelle Organisation dieser Dateien ist zeitaufwendig und oft unübersichtlich.

Ziel dieses Projekts ist es, diesen Prozess zu automatisieren und eine einfache Möglichkeit zur Dateiverwaltung bereitzustellen.

---

## Hauptfunktionen

* Auswahl eines Ordners über eine grafische Benutzeroberfläche
* Automatisches Scannen aller Dateien im ausgewählten Ordner
* Erkennung von Dateitypen anhand der Dateiendung
* Automatische Kategorisierung von Dateien
* Erstellung passender Kategorie-Ordner
* Verschieben der Dateien in die entsprechenden Ordner
* Anzeige der Ergebnisse direkt in der Anwendung

Unterstützte Kategorien:

* Images
* Documents
* Audio
* Videos
* Others

---

## Verwendete Technologien

* Python
* Tkinter
* os
* pathlib
* shutil

Zusätzlich wurde objektorientierte Programmierung (OOP) verwendet, um die Anwendung übersichtlich und erweiterbar zu gestalten.

---

## Projektstruktur


flexisort/
│
├── main.py
├── gui.py
├── scanner.py
├── organizer.py
├── mover.py
├── logo.png
└── README.md


### Beschreibung der Module

**main.py**

Startpunkt der Anwendung.

**gui.py**

Enthält die grafische Benutzeroberfläche sowie die Interaktion mit dem Benutzer.

**scanner.py**

Scannt den ausgewählten Ordner und erstellt eine Liste aller Dateien.

**organizer.py**

Ermittelt Dateiendungen und ordnet Dateien den passenden Kategorien zu.

**mover.py**

Verantwortlich für das Erstellen der Zielordner und das Verschieben der Dateien.

---

## Objektorientierte Programmierung

Für die Anwendung wurden eigene Klassen eingesetzt.

### FileMover

Die Klasse `FileMover` kapselt die gesamte Logik zum Verschieben von Dateien.

### FlexiSortApp

Die Klasse `FlexiSortApp` verwaltet die grafische Benutzeroberfläche und verbindet alle Module miteinander.

---

## Zukünftige Erweiterungen

Für zukünftige Versionen sind folgende Erweiterungen geplant:

* Preview-Funktion vor dem Organisieren der Dateien
* Modernisierung und Erweiterung der Benutzeroberfläche
* Benutzerdefinierte Kategorien und Ordnernamen
* Intelligente Dateikategorisierung mit KI-Unterstützung

---

## Fazit

FlexiSort kombiniert Dateiverwaltung, Automatisierung und eine grafische Benutzeroberfläche in einer Anwendung.

Das Projekt zeigt den Einsatz von Python, modularer Softwareentwicklung und objektorientierter Programmierung zur Lösung eines praktischen Problems.
