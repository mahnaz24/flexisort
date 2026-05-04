 # FlexiSort – Automatisches Datei-Organisations-Tool mit Python

## Projektübersicht

FlexiSort ist ein Python-basiertes Automatisierungstool, das Dateien in einem ausgewählten Ordner automatisch organisiert.
Das Programm scannt den Ordner, erkennt Dateitypen anhand der Endungen und verschiebt die Dateien in entsprechende Ordner wie **Bilder**, **Dokumente**, **Musik** oder **Videos**.

Dieses Projekt zeigt, wie Python verwendet werden kann, um alltägliche Aufgaben zu automatisieren und die Dateiverwaltung zu vereinfachen.

---

## Ziel des Projekts

Viele Benutzer sammeln über die Zeit eine große Anzahl von Dateien, z. B. im **Downloads-Ordner**.
Manuelles Sortieren wird schnell zeitaufwendig und unübersichtlich.

FlexiSort soll diesen Prozess beschleunigen und die Organisation von Dateien automatisch übernehmen.

---

## Hauptfunktionen (Version 1)

* Scan eines ausgewählten Ordners
* Erkennung von Dateitypen über die Dateiendung
* Automatische Erstellung von Kategorie-Ordnern
* Verschieben der Dateien in die passenden Ordner
* Ausgabe einer Zusammenfassung der verschobenen Dateien

Beispielausgabe:

```
Bilder verschoben: 12
Dokumente verschoben: 5
Videos verschoben: 3
```

---

## Verwendete Technologien

* **Python** – Programmiersprache
* **os** – Zugriff auf das Dateisystem
* **shutil** – Verschieben von Dateien zwischen Ordnern

Diese Bibliotheken ermöglichen dem Programm, Ordner und Dateien zu erkennen, zu verwalten und zu verschieben.

---

## Projektstruktur

```
flexisort/
│
├── main.py
├── scanner.py
├── organizer.py
└── README.md
```

* **main.py** – Startet das Programm
* **scanner.py** – Verantwortlich für das Scannen des Ordners und das Erkennen von Dateien
* **organizer.py** – Kategorisiert Dateien und verschiebt sie in die passenden Ordner

---

## Zukünftige Verbesserungen

* Benutzerdefinierte Sortierregeln
* Konfigurationsdatei für eigene Kategorien
* Grafische Benutzeroberfläche (GUI)
* Duplikat-Erkennung
* Automatische, zeitgesteuerte Organisation

Diese Verbesserungen könnten FlexiSort zu einem fortgeschrittenen Automatisierungstool machen.

---

## Fazit

FlexiSort ist ein einfaches, aber effektives Tool, das zeigt, wie Python praktische Automatisierung im Alltag unterstützen kann.
Es spart Zeit, reduziert manuelle Arbeit und ist als Ausgangspunkt für weiterführende Entwicklungen geeignet.
