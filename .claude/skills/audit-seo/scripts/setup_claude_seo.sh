#!/usr/bin/env bash
# Prépare le plugin claude-seo (AgriciDaniel, licence MIT) dans un conteneur
# Claude Code cloud, là où les commandes /plugin ne sont pas utilisables.
# Équivalent de : /plugin install claude-seo + /seo setup + /seo doctor.
#
# Usage : bash setup_claude_seo.sh
# Affiche en dernière ligne : CLAUDE_SEO_ROOT=<chemin du plugin>
#
# Variables facultatives :
#   CLAUDE_SEO_HOME  dossier de clonage (défaut : ~/.cache/claude-seo-plugin)
#   CLAUDE_SEO_REF   version à cloner (défaut : v2.7.1, version testée le 6 déc. 2026)
set -euo pipefail

HOME_DIR="${CLAUDE_SEO_HOME:-$HOME/.cache/claude-seo-plugin}"
REF="${CLAUDE_SEO_REF:-v2.7.1}"
ROOT="$HOME_DIR/claude-seo"

# 1. Cloner le plugin (code tiers : on le garde hors du dépôt du projet).
if [[ ! -x "$ROOT/scripts/claude-seo" ]]; then
  mkdir -p "$HOME_DIR"
  git clone --quiet --depth 1 --branch "$REF" https://github.com/AgriciDaniel/claude-seo.git "$ROOT"
fi
export CLAUDE_PLUGIN_ROOT="$ROOT"
LAUNCHER="$ROOT/scripts/claude-seo"

# 2. Runtime Python isolé. --skip-browser : le conteneur interdit
#    « playwright install » ; on réutilise le Chromium préinstallé.
if ! "$LAUNCHER" doctor --json 2>/dev/null | grep -q '"ready": true'; then
  "$LAUNCHER" setup --skip-browser
fi

# 3. Brancher le Chromium préinstallé (/opt/pw-browsers) sous le numéro de
#    révision attendu par la version de Playwright du runtime.
DATA_DIR="${XDG_DATA_HOME:-$HOME/.local/share}/claude-seo"
VENV_PY="$DATA_DIR/.venv/bin/python"
if [[ -d /opt/pw-browsers && -x "$VENV_PY" ]]; then
  REV="$("$VENV_PY" - <<'EOF'
import json, os, playwright
p = os.path.join(os.path.dirname(playwright.__file__), "driver/package/browsers.json")
print(next(b["revision"] for b in json.load(open(p))["browsers"] if b["name"] == "chromium"))
EOF
)"
  SRC_CHROMIUM="$(ls -d /opt/pw-browsers/chromium-[0-9]* 2>/dev/null | head -1 || true)"
  SRC_SHELL="$(ls -d /opt/pw-browsers/chromium_headless_shell-[0-9]* 2>/dev/null | head -1 || true)"
  mkdir -p "$DATA_DIR/ms-playwright"
  [[ -n "$SRC_CHROMIUM" ]] && ln -sfn "$SRC_CHROMIUM" "$DATA_DIR/ms-playwright/chromium-$REV"
  [[ -n "$SRC_SHELL" ]] && ln -sfn "$SRC_SHELL" "$DATA_DIR/ms-playwright/chromium_headless_shell-$REV"
  python3 - "$DATA_DIR/runtime-state.json" <<'EOF'
import json, sys
p = sys.argv[1]
s = json.load(open(p)); s["browser_ready"] = True
json.dump(s, open(p, "w"), indent=2)
EOF
fi

# 4. Équivalent de /seo doctor.
"$LAUNCHER" doctor --json
echo "CLAUDE_SEO_ROOT=$ROOT"
