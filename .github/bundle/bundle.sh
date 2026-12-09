#!/usr/bin/env bash
# Baut das Komplettpaket für Endnutzer: Skill + Oberfläche + Startdateien + LIESMICH.
# Ergebnis: ../fisi-abschlussarbeit-<Version>.zip (neben dem Repo)
# Aufruf:   .github/bundle/bundle.sh [zieldatei.zip]
# Umgebung: GUI_DIR=<Ordner der Oberfläche> (Standard: <repo>/../gui)
#           FORCE=1 ersetzt eine vorhandene Zieldatei
# Exit 2 = Umgebungsfehler (Werkzeug fehlt, Oberfläche fehlt, Ziel existiert).
set -euo pipefail

here="$(cd "$(dirname "$0")" && pwd)"
root="$(cd "$here/../.." && pwd)"
gui="${GUI_DIR:-$(dirname "$root")/gui}"
version="$(sed -n 's/^## \([0-9][0-9.]*\).*/\1/p' "$root/CHANGELOG.md" | head -1)"
top="fisi-abschlussarbeit-${version:-dev}"
out="${1:-$(dirname "$root")/$top.zip}"
case "$out" in /*) ;; *) out="$PWD/$out" ;; esac   # relatives Ziel gilt ab dem Aufrufverzeichnis

fehler() { echo "$*" >&2; exit 2; }

for tool in rsync zip unzip; do
  command -v "$tool" >/dev/null || fehler "$tool nicht gefunden."
done
[[ -f "$gui/fisi-gui.py" ]] || fehler "Oberfläche nicht gefunden: $gui (fisi-gui.py fehlt). Pfad mit GUI_DIR=<Ordner> angeben."
[[ -f "$root/SKILL.md" ]] || fehler "Skill nicht gefunden: $root (SKILL.md fehlt)."
for f in LIESMICH.md start-mac.command start-linux.sh start-windows.bat; do
  [[ -f "$here/$f" ]] || fehler "Datei fehlt: $here/$f"
done
[[ -d "$(dirname "$out")" ]] || fehler "Zielordner fehlt: $(dirname "$out")"
if [[ -e "$out" ]] && [[ ! "${FORCE:-}" =~ ^(1|true|yes|ja|on)$ ]]; then
  fehler "$out existiert bereits. Mit FORCE=1 ersetzen."
fi

stage="$(mktemp -d)"
trap 'rm -rf "$stage"' EXIT
mkdir -p "$stage/$top"

# Skill: gleiche Ausschlüsse wie scripts/dist.sh, Stand des Arbeitsverzeichnisses
rsync -a \
  --exclude '/.git' --exclude '/.github' --exclude '/.claude' --exclude '/.gitignore' \
  --exclude '/tests/runs' --exclude '__pycache__' --exclude '*.pyc' --exclude '.DS_Store' \
  "$root/" "$stage/$top/abschlussarbeit/"

# Oberfläche: ohne Tests, Caches und Git-Dateien
rsync -a \
  --exclude '/.git' --exclude '/tests' --exclude '.gitignore' \
  --exclude '__pycache__' --exclude '*.pyc' --exclude '.DS_Store' \
  "$gui/" "$stage/$top/gui/"

cp "$here/LIESMICH.md" "$here/start-mac.command" "$here/start-linux.sh" "$here/start-windows.bat" "$stage/$top/"
chmod 755 "$stage/$top/start-mac.command" "$stage/$top/start-linux.sh" "$stage/$top/gui/fisi-gui.py"
chmod 644 "$stage/$top/LIESMICH.md" "$stage/$top/start-windows.bat"

rm -f "$out"
(cd "$stage" && zip -qr "$out" "$top")   # zip speichert die Unix-Rechte (Ausführbit) mit
echo "Paket: $out ($(du -h "$out" | cut -f1), $(unzip -l "$out" | tail -1 | awk '{print $2}') Dateien)"
