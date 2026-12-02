#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CONFIG_DIR="${ANTIGRAVITY_CONFIG_DIR:-$HOME/.gemini/config}"
PLUGIN_DIR="$CONFIG_DIR/plugins/smart-router"
STANDALONE_RULE="$CONFIG_DIR/rules/smart-router.md"
STANDALONE_SKILL="$CONFIG_DIR/skills/smart-router"

MODE="plugin"
USE_SYMLINK=0
DRY_RUN=0
CLEAN_OTHER=0

usage() {
  cat <<'EOF'
Usage: bash scripts/install.sh [OPTIONS]

Install Antigravity Smart Router into ~/.gemini/config (override with ANTIGRAVITY_CONFIG_DIR).

Options:
  --plugin       Install as an Antigravity plugin (default: ~/.gemini/config/plugins/smart-router)
  --standalone   Install as standalone rule + skill (~/.gemini/config/rules/ + skills/)
  --symlink      Symlink from this repo instead of copying (useful for live edits)
  --clean-other  Remove the alternate install mode to avoid duplicate loading
  --uninstall    Remove both plugin and standalone installations
  --dry-run      Print planned actions without modifying files
  -h, --help     Show this help message
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --plugin) MODE="plugin"; shift ;;
    --standalone) MODE="standalone"; shift ;;
    --symlink) USE_SYMLINK=1; shift ;;
    --clean-other) CLEAN_OTHER=1; shift ;;
    --uninstall) MODE="uninstall"; shift ;;
    --dry-run) DRY_RUN=1; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1" >&2; usage >&2; exit 1 ;;
  esac
done

run() {
  if [[ "$DRY_RUN" -eq 1 ]]; then
    printf '[dry-run]'
    printf ' %q' "$@"
    printf '\n'
  else
    "$@"
  fi
}

remove_path() {
  local target="$1"
  if [[ -e "$target" || -L "$target" ]]; then
    run rm -rf "$target"
  fi
}

if [[ "$MODE" == "uninstall" ]]; then
  echo "Uninstalling Antigravity Smart Router from $CONFIG_DIR..."
  remove_path "$PLUGIN_DIR"
  remove_path "$STANDALONE_RULE"
  remove_path "$STANDALONE_SKILL"
  echo "Done."
  exit 0
fi

if [[ "$MODE" == "plugin" ]]; then
  if [[ "$CLEAN_OTHER" -eq 1 ]]; then
    remove_path "$STANDALONE_RULE"
    remove_path "$STANDALONE_SKILL"
  elif [[ -e "$STANDALONE_RULE" || -e "$STANDALONE_SKILL" ]]; then
    echo "Warning: standalone smart-router files already exist in $CONFIG_DIR." >&2
    echo "Pass --clean-other to remove standalone files and avoid duplicate rule injection." >&2
  fi

  run mkdir -p "$CONFIG_DIR/plugins"
  remove_path "$PLUGIN_DIR"

  if [[ "$USE_SYMLINK" -eq 1 ]]; then
    run ln -s "$REPO_ROOT" "$PLUGIN_DIR"
  else
    run mkdir -p "$PLUGIN_DIR/rules" "$PLUGIN_DIR/skills"
    run cp "$REPO_ROOT/plugin.json" "$PLUGIN_DIR/plugin.json"
    run cp "$REPO_ROOT/README.md" "$PLUGIN_DIR/README.md"
    run cp "$REPO_ROOT/rules/AGENTS.md" "$PLUGIN_DIR/rules/AGENTS.md"
    run cp -R "$REPO_ROOT/skills/smart-router" "$PLUGIN_DIR/skills/smart-router"
  fi

  echo "Installed Smart Router plugin to: $PLUGIN_DIR"
  echo "Manage it in Antigravity: Customizations -> Installed -> Smart Router."
  exit 0
fi

if [[ "$MODE" == "standalone" ]]; then
  if [[ "$CLEAN_OTHER" -eq 1 ]]; then
    remove_path "$PLUGIN_DIR"
  elif [[ -e "$PLUGIN_DIR" || -L "$PLUGIN_DIR" ]]; then
    echo "Warning: plugin smart-router already exists at $PLUGIN_DIR." >&2
    echo "Pass --clean-other to remove the plugin bundle and avoid duplicate rule injection." >&2
  fi

  run mkdir -p "$CONFIG_DIR/rules" "$CONFIG_DIR/skills"
  remove_path "$STANDALONE_RULE"
  remove_path "$STANDALONE_SKILL"

  if [[ "$USE_SYMLINK" -eq 1 ]]; then
    run ln -s "$REPO_ROOT/standalone/smart-router.rule.md" "$STANDALONE_RULE"
    run ln -s "$REPO_ROOT/skills/smart-router" "$STANDALONE_SKILL"
  else
    run cp "$REPO_ROOT/standalone/smart-router.rule.md" "$STANDALONE_RULE"
    run cp -R "$REPO_ROOT/skills/smart-router" "$STANDALONE_SKILL"
  fi

  echo "Installed standalone Smart Router rule and skill into: $CONFIG_DIR"
  exit 0
fi
