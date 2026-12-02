# Changelog

## 1.2.0 – 2026-11-12
- Prüfskripte: gemeinsamer Lader `scripts/_textload.py`; `check_antrag.py` und `check_doc.py` lesen jetzt `.md`, `.txt`, `.docx`, `.odt`, `.rtf`, `.html` und `.pdf` (mit Textebene). Klare Fehler mit Exit 2 (Datei fehlt, kein UTF-8, Format nicht unterstützt, Konverter fehlt, PDF ohne Textebene, beschädigte Datei), Konvertierungswarnung bei DOCX/PDF.
- Exit-Code-Vertrag dokumentiert und je Befundkategorie getestet (rechnen, rahmen, inhalt, praesentation, text, leeres_feld, Stufe E). Exit 0 heißt nie „bestanden“; `check_antrag.py --strict`; Befunde tragen `kategorie`; JSON enthält `exit_code`, `profil`, `quelle`.
- Profil begrenzt: `SKILL.md` „Geltungsbereich“, `ihk-anforderungen.md` und `antragspruefung-leipzig.md` stellen klar, dass 40 h und Leipziger Maßstäbe nur für FISI/IHK Leipzig gelten und „unter 40 h“ kein Fehler ist.
- `antragspruefung-leipzig.md`: Entscheidungshilfe P-A/P-H (Gegenstand, Gliederung, Gesamtaufwand), Tabelle zulässiger/unzulässiger Baustein-Schärfe.
- `integritaet.md`: Kennzeichnungsvorlage mit Platzhaltern für Werkzeug, Modell, Datum, Einsatzstelle und Art der Unterstützung statt fest eingetragenem Werkzeug.
- `SKILL.md` entschlackt: kürzere Beschreibung, sechs statt zehn Workflow-Schritte, Tabelle „Skripte – wann welches“. `/fisi-review` lädt `techcheck.md` für die Fachlichkeit (PEAP-/MSCHAPv2-Befund aus S4).
- Tests: 30 Skript-Tests (Formate, Exit-Codes, gute Anträge dürfen nichts Schwerwiegendes auslösen); Evals 10–12 (`/fisi-sources`, `/fisi-write`, `/fisi-export`), Trigger-Set, Baseline ohne Skill; S6-Kriterium neu formuliert. Siehe `tests/TESTBERICHT.md` Abschnitt 7.

## 1.1.0 – 2026-11-12
Anlass: Prüfer-Checkliste mit Textbausteinen der IHK zu Leipzig (Version 2.0) und zwei Beispielanträge.
- Neu: `references/antragspruefung-leipzig.md` – Beanstandungskatalog je Antragsfeld mit Stufen P-A (Ablehnung) und P-H (Hinweis), Entscheidungslogik, Antwort zur Pufferfrage, verallgemeinerte Lehren aus den Beispielanträgen, Ausgabeformat für `/fisi-ihk` beim Antrag.
- Neu: Status **P** (Prüferpraxis Leipzig) in `ihk-anforderungen.md`; Quelle L-CL, Rohtext in `research/L-CL-checkliste-textbausteine-v2.0.md`.
- Geändert: Dokumentationsanteil – die Begrenzung auf 20 % entfällt laut Prüfungsausschuss (04.10.2021, L-CL); nur der DIHK-Richtwert bleibt als E. Vorher NV.
- Neu in `ihk-anforderungen.md`: Gesamtaufwand über Rahmen = Ablehnung (P-A), Summenfehler = Hinweis, mobile Geräte und Internet/WLAN in der Prüfung, erschlossene Feldliste (NV), Genehmigung mit Auflage nach wiederholt fehlerhaftem Antrag (Zählweise NV).
- Neu: `scripts/check_antrag.py` – Teilaufgaben-, Phasen- und Gesamtsummen, Rahmen, Puffer, mehrere Gesamtsummen („ODER“), leere Felder, Themenabdeckung (Abgrenzung, Schnittstellen, Alternativen, Wirtschaftlichkeit, Testdoku, Admin-/Kundendoku, intern/extern, Mengengerüst), Präsentationsmittel, doppelte Wörter, Zweifel im Text.
- Überarbeitet: `templates/ihk-projektantrag.md` (Leipziger Feldreihenfolge, Abgrenzung, Schnittstellen, Alternativen, Wirtschaftlichkeit, Puffer, Anlagen), Antrags-Checkliste in `checklisten.md` mit P-Stufen, Modi `/fisi-ihk` und `/fisi-plan`, `dokumentarten.md` B.2.
- Ergänzt aus dem Merkblatt-Ausdruck MB 04-111 (`research/L-111-merkblatt-ausdruck.pdf`): Punkteverteilung je Unterkriterium (Doku 60, Präsentation 30) in `ihk-anforderungen.md` §7; Projektbegriff (abgegrenzter Teilauftrag, kundenspezifische Wünsche, wirtschaftliche Gesichtspunkte); Zielgruppe/Rolle des Ausschusses vor der Präsentation angeben; keine erneute Verlaufsbeschreibung; Inhalt des Fachgesprächs; Zeitnachweis mit der Doku. Folgeänderungen in `checklisten.md`, `templates/praesentation.md`, `fachgespraech.md`; neue Abschnitte „Bezug zum Bewertungsraster“ (`antragspruefung-leipzig.md`) und „Gewichtung nach Leipziger Raster“ (`qualitaetspruefung.md`).
- Antragsformat verbindlich: Beim Antrag gilt nur das Format aus `antragspruefung-leipzig.md` (Stufen P-A, P-H, E); keine 12-Kriterien-Rubrik, keine Prozent-Gesamtorientierung, keine Schweregrade. Textbausteine übernehmen die Stufe aus L-CL ohne Verschärfung; was nicht im Katalog steht, ist E ohne Baustein. `check_antrag.py`: leeres Feld und mehrere Gesamtsummen jetzt E. `checklisten.md`: „Zweifel/ODER“ von P-H auf E korrigiert (Widerspruch aus Testlauf S8).
- Neu: `examples/beispiel-4-projektantrag-logging.md` (fiktiver Antrag), Testfixture `tests/fixtures/antrag-listenformat-fehler.md`, Evals 8 und 9, fünf Tests für `check_antrag.py`.

## 1.0.1 – 2026-10-29

- `export.sh` (PDF): Standardklasse `scrartcl` statt `scrreprt` (kein Seitenumbruch je Hauptkapitel), `LINESTRETCH` 1.2 statt 1.5 (entspricht etwa Word „1,5-zeilig“), Bildhöhe über `MAXIMGHEIGHT` (Standard 0.45) begrenzt – für Pandoc ≥ 3 (`\pandocbounded`) und 2.x (`\maxheight`). Neu überschreibbar: `DOCUMENTCLASS`, `MAXIMGHEIGHT`. Anlass: Seitenzahlen lagen gegenüber den IHK-Umfangsgrenzen etwa doppelt so hoch, hohe Diagramme lösten „Float too large“ aus.
- `references/export.md` an die neuen Standards angepasst.

## 1.0.0 – 2026-10-23

- Erste Version: SKILL.md, 12 Referenzen, 18 Vorlagen, 3 fiktive Lernbeispiele, 3 Skripte, 9 Modus-Commands.
- IHK-Leipzig-Recherche (Stand 23.10.2026): L-149 (08/2026), L-111, L-KI (03/2026), L-TK, L-NW, FIAusbV §§ 19–25.
- Skill von `fisi-facharbeit` in `abschlussarbeit` umbenannt.
