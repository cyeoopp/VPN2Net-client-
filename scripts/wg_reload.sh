#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
WG_IF="${WG_IF:-wg0}"
TARGET_DIR="${TARGET_DIR:-$ROOT_DIR/configs/wireguard/client}"
TARGET_CONF="${TARGET_CONF:-$TARGET_DIR/$WG_IF.conf}"

SOURCE_CONF="${1:-${SOURCE_CONF:-}}"
if [[ -z "$SOURCE_CONF" ]]; then
  for candidate in \
    "/usr/local/etc/wireguard/$WG_IF.conf" \
    "/opt/homebrew/etc/wireguard/$WG_IF.conf" \
    "$ROOT_DIR/configs/generated/client.conf"
  do
    if [[ -f "$candidate" ]]; then
      SOURCE_CONF="$candidate"
      break
    fi
  done
fi

if [[ -z "$SOURCE_CONF" || ! -f "$SOURCE_CONF" ]]; then
  echo "[ERROR] source config not found"
  echo "[INFO] checked:"
  echo "  - /usr/local/etc/wireguard/$WG_IF.conf"
  echo "  - /opt/homebrew/etc/wireguard/$WG_IF.conf"
  echo "  - $ROOT_DIR/configs/generated/client.conf"
  echo "[INFO] usage: ./scripts/wg_reload.sh /path/to/$WG_IF.conf"
  exit 1
fi

mkdir -p "$TARGET_DIR"
chmod 700 "$TARGET_DIR"
cp "$SOURCE_CONF" "$TARGET_CONF"
chmod 600 "$TARGET_CONF"

echo "[ok] imported config"
echo "[INFO] source: $SOURCE_CONF"
echo "[INFO] target: $TARGET_CONF"
echo "[next] sudo WG_QUICK_USERSPACE_IMPLEMENTATION=$ROOT_DIR/build/wireguard/bin/wireguard-go \\"
echo "       $ROOT_DIR/build/wireguard/tools/bin/wg-quick up $TARGET_CONF"
