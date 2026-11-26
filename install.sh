#!/usr/bin/env bash
set -euo pipefail

# Installer universal untuk Instagram Skill Indonesia (igs-*)
# Mendukung: Claude Code, OpenAI Codex, Gemini CLI / Antigravity, Kimi, dan
# standar universal Open Agent Skills (~/.agents/skills).

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_SRC="$REPO_DIR/skills"
VOICE_SRC="$REPO_DIR/templates/voice.md"
DATA_DIR="${IGS_HOME:-$HOME/.instagram-id}"

usage() {
  cat <<'EOF'
Installer Universal Instagram Skill Indonesia (igs-*)

Penggunaan:
  ./install.sh [opsi]

Opsi target platform (bisa digabung):
  --claude    Pasang ke ~/.claude/skills/          (Claude Code)
  --codex     Pasang ke ~/.codex/skills/           (OpenAI Codex CLI)
  --gemini    Pasang ke ~/.gemini/skills/          (Gemini CLI / Antigravity)
  --kimi      Pasang ke ~/.kimi/skills/            (Kimi CLI)
  --agents    Pasang ke ~/.agents/skills/          (Universal: Codex, Kimi, OpenCode, dll.)
  --all       Pasang ke SEMUA platform di atas sekaligus
  --local     Pasang ke folder proyek saat ini (./.agents/skills/)
  --symlink   Gunakan symlink (bukan copy) agar otomatis ikut update saat git pull
  -h, --help  Tampilkan bantuan ini

Contoh:
  ./install.sh --all
  ./install.sh --codex --gemini
  ./install.sh --kimi --symlink
EOF
}

USE_SYMLINK=0
TARGETS=()

if [ $# -eq 0 ]; then
  usage
  exit 0
fi

while [ $# -gt 0 ]; do
  case "$1" in
    --claude)  TARGETS+=("$HOME/.claude/skills") ;;
    --codex)   TARGETS+=("$HOME/.codex/skills") ;;
    --gemini)  TARGETS+=("$HOME/.gemini/skills") ;;
    --kimi)    TARGETS+=("$HOME/.kimi/skills") ;;
    --agents)  TARGETS+=("$HOME/.agents/skills") ;;
    --local)   TARGETS+=("$PWD/.agents/skills") ;;
    --all)
      TARGETS+=(
        "$HOME/.claude/skills"
        "$HOME/.codex/skills"
        "$HOME/.gemini/skills"
        "$HOME/.kimi/skills"
        "$HOME/.agents/skills"
      )
      ;;
    --symlink) USE_SYMLINK=1 ;;
    -h|--help) usage; exit 0 ;;
    *)
      echo "Opsi tidak dikenal: $1" >&2
      usage
      exit 1
      ;;
  esac
  shift
done

if [ ${#TARGETS[@]} -eq 0 ]; then
  echo "Pilih minimal satu target platform (contoh: --all, --codex, --gemini, --kimi, --claude)." >&2
  exit 1
fi

install_to() {
  local dest="$1"
  mkdir -p "$dest"
  local count=0
  for skill_dir in "$SKILLS_SRC"/igs-*; do
    [ -d "$skill_dir" ] || continue
    local name
    name="$(basename "$skill_dir")"
    local target="$dest/$name"
    rm -rf "$target"
    if [ "$USE_SYMLINK" -eq 1 ]; then
      ln -s "$skill_dir" "$target"
    else
      cp -r "$skill_dir" "$target"
    fi
    count=$((count + 1))
  done
  local mode="copy"
  [ "$USE_SYMLINK" -eq 1 ] && mode="symlink"
  echo "[OK] $count skill igs-* terpasang ke $dest ($mode)"
}

# Deduplikasi target
SEEN=""
for t in "${TARGETS[@]}"; do
  case ":$SEEN:" in
    *":$t:"*) continue ;;
  esac
  SEEN="$SEEN:$t"
  install_to "$t"
done

# Siapkan folder data universal (~/.instagram-id) tanpa menimpa file yang sudah ada
mkdir -p "$DATA_DIR/clients"
if [ ! -f "$DATA_DIR/voice.md" ]; then
  cp "$VOICE_SRC" "$DATA_DIR/voice.md"
  echo "[OK] Template voice.md disalin ke $DATA_DIR/voice.md"
else
  echo "[INFO] $DATA_DIR/voice.md sudah ada (tidak ditimpa)"
fi

echo ""
echo "Selesai! Langkah berikutnya:"
echo "  1. Isi profil suaramu di $DATA_DIR/voice.md"
echo "  2. Mulai pakai command /igs-reel, /igs-caption, /igs-human, dll. di AI pilihanmu."
echo "  3. Baca TUTORIAL.md untuk panduan lengkap."
