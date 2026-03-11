#!/usr/bin/env bash
set -euo pipefail

# Minimal local WireGuard server config bootstrap for Linux.
# This script only prepares project-local server files; it does not mutate the host network.

ROOT_DIR="$(cd "$(dirname "$0")/../.." && pwd)"
WG_BIN_DIR="${WG_BIN_DIR:-$ROOT_DIR/build/wireguard/tools/bin}"
PATH="$WG_BIN_DIR:$PATH"

WG_IF="${WG_IF:-wg0}"
WG_DIR="${WG_DIR:-$ROOT_DIR/configs/wireguard/server}"
WG_CONF="${WG_CONF:-$WG_DIR/$WG_IF.conf}"
WG_PRIVATE_KEY="${WG_PRIVATE_KEY:-$WG_DIR/private.key}"
WG_PUBLIC_KEY="${WG_PUBLIC_KEY:-$WG_DIR/public.key}"
SERVER_VPN_CIDR="${SERVER_VPN_CIDR:-10.88.0.1/24}"
SERVER_LISTEN_PORT="${SERVER_LISTEN_PORT:-51820}"
CLIENT_PUBLIC_KEY="${CLIENT_PUBLIC_KEY:-CHANGE_ME_CLIENT_PUBLIC_KEY}"
CLIENT_ALLOWED_IPS="${CLIENT_ALLOWED_IPS:-10.88.0.2/32}"
SERVER_POST_UP="${SERVER_POST_UP:-}"
SERVER_POST_DOWN="${SERVER_POST_DOWN:-}"

if ! command -v wg >/dev/null 2>&1; then
  echo "[ERROR] wg not found at PATH=$PATH"
  exit 1
fi

mkdir -p "$WG_DIR"
chmod 700 "$WG_DIR"

if [[ ! -f "$WG_PRIVATE_KEY" ]]; then
  wg genkey | tee "$WG_PRIVATE_KEY" | wg pubkey > "$WG_PUBLIC_KEY"
  chmod 600 "$WG_PRIVATE_KEY" "$WG_PUBLIC_KEY"
fi

SERVER_PRIVATE_KEY_VALUE="$(cat "$WG_PRIVATE_KEY")"
SERVER_PUBLIC_KEY_VALUE="$(cat "$WG_PUBLIC_KEY")"

{
  printf '%s\n' '[Interface]'
  printf 'PrivateKey = %s\n' "$SERVER_PRIVATE_KEY_VALUE"
  printf 'Address = %s\n' "$SERVER_VPN_CIDR"
  printf 'ListenPort = %s\n' "$SERVER_LISTEN_PORT"
  if [[ -n "$SERVER_POST_UP" ]]; then
    printf 'PostUp = %s\n' "$SERVER_POST_UP"
  fi
  if [[ -n "$SERVER_POST_DOWN" ]]; then
    printf 'PostDown = %s\n' "$SERVER_POST_DOWN"
  fi
  printf '\n%s\n' '[Peer]'
  printf 'PublicKey = %s\n' "$CLIENT_PUBLIC_KEY"
  printf 'AllowedIPs = %s\n' "$CLIENT_ALLOWED_IPS"
} > "$WG_CONF"

chmod 600 "$WG_CONF"

echo "[INFO] Generated: $WG_CONF"
echo "[INFO] Private key: $WG_PRIVATE_KEY"
echo "[INFO] Public key: $WG_PUBLIC_KEY"
echo "[INFO] Server public key: $SERVER_PUBLIC_KEY_VALUE"
echo "[INFO] Client allowed IPs: $CLIENT_ALLOWED_IPS"
echo "[INFO] Copy files to server:"
echo "       sudo install -m 600 $WG_CONF /etc/wireguard/$WG_IF.conf"
echo "       sudo systemctl restart wg-quick@$WG_IF || sudo wg-quick down $WG_IF && sudo wg-quick up $WG_IF"
