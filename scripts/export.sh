#!/usr/bin/env bash
# Export einer Markdown-Arbeit nach DOCX, PDF oder HTML mit Pandoc.
# Aufruf: export.sh <datei.md> <docx|pdf|html> [ausgabedatei]
# Optionen per Umgebungsvariable:
#   REFERENCE_DOCX=vorlage.docx   Word-Formatvorlage (Schule/Betrieb)
#   FONT="TeX Gyre Heros"  FONTSIZE=11pt  MARGIN=2.5cm  LINESTRETCH=1.2   (PDF)
#     LINESTRETCH 1.2 in LaTeX entspricht etwa Word „1,5-zeilig“; 1.5 wäre fast doppelt.
#   DOCUMENTCLASS=scrartcl        (Standard; scrreprt erzwingt Seitenumbruch je Kapitel)
#   MAXIMGHEIGHT=0.45             maximale Bildhöhe als Anteil der Satzspiegelhöhe (PDF)
#   PDF_ENGINE=lualatex|xelatex   (Standard: lualatex)
#   LOF=1 LOT=1                   Abbildungs-/Tabellenverzeichnis im PDF
#   NUMBER_SECTIONS=1             Pandoc nummeriert die Überschriften (nur wenn das Markdown
#                                 selbst keine Nummern trägt; die Vorlagen tragen sie)
#   TEXBIN=/pfad/zu/texlive/bin   Verzeichnis mit lualatex/xelatex, falls nicht im PATH
#   FORCE=1                       vorhandene Ausgabedatei ersetzen
set -euo pipefail

# Schalter gelten nur bei 1/true/yes/ja/on; FORCE=0 ist „aus“.
an() { [[ "${1:-}" =~ ^(1|true|yes|ja|on)$ ]]; }

in="${1:?Eingabedatei fehlt}"
fmt="${2:?Format fehlt (docx|pdf|html)}"
out="${3:-${in%.*}.$fmt}"

[[ -f "$in" ]] || { echo "Eingabedatei nicht gefunden: $in" >&2; exit 2; }
[[ "$in" -ef "$out" ]] && { echo "Ziel und Quelle sind dieselbe Datei ($in) – nichts geschrieben." >&2; exit 2; }
[[ -e "$out" ]] && ! an "${FORCE:-}" && { echo "$out existiert bereits – nichts geschrieben. Mit FORCE=1 ersetzen oder dritte Angabe als Zieldatei nutzen." >&2; exit 2; }
[[ -n "${TEXBIN:-}" ]] && PATH="$TEXBIN:$PATH"
command -v pandoc >/dev/null || { echo "pandoc nicht gefunden – bitte installieren (z. B. brew install pandoc)." >&2; exit 2; }

common=(--from=markdown+pipe_tables+grid_tables+yaml_metadata_block+implicit_figures
        --toc --toc-depth=3 --metadata=lang:de-DE
        --resource-path="$(dirname "$in")")
# Die Vorlagen und check_doc.py arbeiten mit Nummern im Markdown („# 1 Einleitung“).
# Pandoc nummeriert deshalb nur auf ausdrücklichen Wunsch, sonst stünde „1 1 Einleitung“ im Ergebnis.
an "${NUMBER_SECTIONS:-}" && common+=(--number-sections)

if grep -q '^```mermaid' "$in"; then
  if command -v mermaid-filter >/dev/null; then
    common+=(--filter=mermaid-filter)
  else
    echo "Hinweis: Mermaid-Blöcke gefunden, aber mermaid-filter fehlt (npm install -g mermaid-filter) – Diagramme bleiben als Code. Alternativ vorher als Bild rendern und einbinden." >&2
  fi
fi

case "$fmt" in
  docx)
    args=("${common[@]}")
    [[ -n "${REFERENCE_DOCX:-}" ]] && args+=(--reference-doc="$REFERENCE_DOCX")
    pandoc "$in" "${args[@]}" -o "$out"
    echo "DOCX erstellt: $out (Inhaltsverzeichnis in Word mit F9 aktualisieren)"
    ;;
  pdf)
    engine="${PDF_ENGINE:-lualatex}"
    command -v "$engine" >/dev/null || { echo "$engine nicht gefunden – TeX Live installieren, TEXBIN=/pfad/zum/bin setzen oder PDF über DOCX erzeugen." >&2; exit 2; }
    maxh="${MAXIMGHEIGHT:-0.45}"
    [[ "$maxh" =~ ^(0?\.[0-9]+|1(\.0+)?)$ ]] || { echo "MAXIMGHEIGHT muss zwischen 0 und 1 liegen (z. B. 0.45)." >&2; exit 2; }
    hdr="$(mktemp -t export-header.XXXXXX)"
    trap 'rm -f "$hdr"' EXIT
    # Pandoc-Vorlage begrenzt Bilder sonst nur auf die volle Seitenhöhe → „Float too large“.
    # Pandoc ≥ 3 skaliert über \pandocbounded, Pandoc 2.x über \maxheight – beide überschreiben.
    printf '%s\n' '\makeatletter' \
      "\\def\\maxheight{\\ifdim\\Gin@nat@height>${maxh}\\textheight ${maxh}\\textheight\\else\\Gin@nat@height\\fi}" \
      '\@ifundefined{pandocbounded}{}{%' \
      '\renewcommand*\pandocbounded[1]{%' \
      '  \sbox\pandoc@box{#1}%' \
      "  \\Gscale@div\\@tempa{${maxh}\\textheight}{\\dimexpr\\ht\\pandoc@box+\\dp\\pandoc@box\\relax}%" \
      '  \Gscale@div\@tempb{\linewidth}{\wd\pandoc@box}%' \
      '  \ifdim\@tempb\p@<\@tempa\p@\let\@tempa\@tempb\fi' \
      '  \ifdim\@tempa\p@<\p@\scalebox{\@tempa}{\usebox\pandoc@box}\else\usebox{\pandoc@box}\fi}}' \
      '\makeatother' > "$hdr"
    args=("${common[@]}" --pdf-engine="$engine" --include-in-header="$hdr"
          -V documentclass="${DOCUMENTCLASS:-scrartcl}" -V classoption=oneside
          -V geometry:margin="${MARGIN:-2.5cm}" -V fontsize="${FONTSIZE:-11pt}"
          -V linestretch="${LINESTRETCH:-1.2}" -V pagestyle=headings
          -V colorlinks=true -V linkcolor=black -V toccolor=black -V urlcolor=blue)
    # Libertinus Serif (TeX Live) enthält auch ≤, ≠, →; Latin Modern nicht
    args+=(-V mainfont="${FONT:-Libertinus Serif}")
    an "${LOF:-}" && args+=(-V lof=true)
    an "${LOT:-}" && args+=(-V lot=true)
    pandoc "$in" "${args[@]}" -o "$out"
    echo "PDF erstellt: $out"
    ;;
  html)
    pandoc "$in" "${common[@]}" --standalone --embed-resources \
      --metadata=title-prefix:"" -o "$out" 2>/dev/null \
    || pandoc "$in" "${common[@]}" --standalone -o "$out"
    echo "HTML erstellt: $out"
    ;;
  *) echo "Unbekanntes Format: $fmt (docx|pdf|html)" >&2; exit 2 ;;
esac
