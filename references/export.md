# Export

## Werkzeuge

`scripts/export.sh` nutzt Pandoc. PDF braucht zusätzlich LuaLaTeX (TeX Live) oder XeLaTeX; Mermaid-Diagramme brauchen `mmdc` (mermaid-cli) – fehlt es, bleiben Mermaid-Blöcke als Code stehen und das Skript weist darauf hin.

```bash
scripts/export.sh dokument.md docx   # Word, Inhaltsverzeichnis
scripts/export.sh dokument.md pdf    # PDF über LuaLaTeX, Seitenzahlen, Kolumnentitel
scripts/export.sh dokument.md html   # eigenständige HTML-Datei
```

Überschriften nummeriert das Markdown selbst (`# 1 Einleitung`), wie in den Vorlagen; nur bei unnummerierten Überschriften `NUMBER_SECTIONS=1` setzen. Eine vorhandene Ausgabedatei wird nicht ersetzt (Exit 2), außer mit `FORCE=1`. Liegt TeX nicht im `PATH`: `TEXBIN=/pfad/zum/bin`.

Optional: `REFERENCE_DOCX=vorlage.docx` setzt eine Word-Formatvorlage der Schule/des Betriebs (Schriften, Ränder, Kopf-/Fußzeile). Für PDF lassen sich Schrift, Schriftgröße und Ränder über Umgebungsvariablen setzen (`FONT`, `FONTSIZE`, `MARGIN`, `LINESTRETCH`, `DOCUMENTCLASS`, `MAXIMGHEIGHT`). Standard: Libertinus Serif, `FONTSIZE=11pt`, `LINESTRETCH=1.2`, Klasse `scrartcl` ohne Seitenumbruch je Hauptkapitel, Bildhöhe höchstens 45 % des Satzspiegels, Blocksatz, einseitig.

**Was der Export nicht leistet (dem Nutzer sagen, bevor er die PDF abgibt):**

- **Zeilenabstand:** `LINESTRETCH=1.2` ergibt gemessen etwa 16,3 pt Zeilenvorschub und ist enger als „1,5-zeilig“ in Word (im Projekt mit 20,14 bp angesetzt). Eine so gesetzte PDF fasst mehr Text je Seite, als die Vorgabe meint: Die Seitenzahl ist dann kein Beleg für den Umfang. Bis der Typst-Export (Plan Welle 3) da ist, die Abgabefassung in Word mit `REFERENCE_DOCX` setzen oder den Wert bewusst erhöhen und die Seitenzahl neu prüfen.
- **Deckblatt und Inhaltsverzeichnis:** Es entsteht ein Titelblock, kein Deckblatt mit den geforderten Angaben; das Inhaltsverzeichnis steht nicht auf einem gesonderten Blatt.
- **Reihenfolge der Teile:** Antrag und Nachweisblatt vor dem Textteil sowie Kunden- und Administratordokumentation mit eigener Seitenzählung lassen sich mit Pandoc nicht in einer Datei abbilden. Teile einzeln exportieren und zu einer PDF zusammenfügen (z. B. `pdfunite` aus poppler oder Vorschau.app), dann die Dateigröße gegen die Grenze prüfen.

Seitenumfang, Dateigröße, Deckblattangaben und Reihenfolge stehen mit Status in `ihk-anforderungen.md` §4.

## Vorher

1. `python3 scripts/check_doc.py dokument.md` – offene Platzhalter, fehlende Beschriftungen, Nummerierung.
2. Formatvorgaben aus `ihk-anforderungen.md` bzw. von der Schule anwenden – nur verifizierte. Gibt es keine (z. B. Schularbeit ohne Vorgabe), als Empfehlung kennzeichnen: 11–12 pt, anderthalbzeilig, 2,5 cm Ränder.
3. Front-Matter im Markdown:

```yaml
---
title: "Titel der Arbeit"
subtitle: "Dokumentation zur betrieblichen Projektarbeit"
author: "Name, Vorname"
date: "TT.MM.JJJJ"
lang: de-DE
---
```

## Abbildungen und Tabellen

- Abbildung: `![Abb. 3: Logischer Netzplan nach der Umstellung](bilder/netzplan.png)` – Beschriftung im Alt-Text, Verweis im Text („siehe Abb. 3“).
- Tabelle: Beschriftung direkt darüber als `Tabelle 2: Nutzwertanalyse` (Pandoc: `: Tabelle 2: Nutzwertanalyse` unter der Tabelle für echte Caption).
- Verzeichnisse für Abbildungen/Tabellen erzeugt `export.sh` beim PDF mit den Umgebungsvariablen `LOF=1` und `LOT=1`.

## Nachher

Ergebnis öffnen und prüfen: Inhaltsverzeichnis, keine fast leeren Seiten, Seitenumfang gegen die Vorgaben, Tabellen nicht abgeschnitten, Bilder lesbar, Umlaute korrekt. Bei DOCX: Inhaltsverzeichnis in Word aktualisieren (F9).
