#!/usr/bin/env bash
set -euo pipefail

# Minimal local WireGuard bootstrap for macOS (client mode)
# Uses the repo-local wireguard-go + wireguard-tools build outputs.
# 脚本内容说明：本脚本的输入为服务器的公网IP地址、服务器的WireGuard公钥、客户端VPN IP地址（CIDR格式）和DNS服务器IP地址。脚本会生成一个WireGuard配置文件，并提示用户如何使用wg-quick命令将其激活。

ROOT_DIR="$(cd "$(dirname "$0")/../.." && pwd)"
WG_BIN_DIR="${WG_BIN_DIR:-$ROOT_DIR/build/wireguard/tools/bin}"
WG_GO_BIN="${WG_GO_BIN:-$ROOT_DIR/build/wireguard/bin/wireguard-go}"
PATH="$WG_BIN_DIR:$PATH"

WG_IF="${WG_IF:-wg0}"
WG_DIR="${WG_DIR:-$ROOT_DIR/configs/wireguard/client}"
WG_CONF="${WG_CONF:-$WG_DIR/$WG_IF.conf}"
WG_PRIVATE_KEY="${WG_PRIVATE_KEY:-$WG_DIR/private.key}"
WG_PUBLIC_KEY="${WG_PUBLIC_KEY:-$WG_DIR/public.key}"
SERVER_ENDPOINT="${SERVER_ENDPOINT:-CHANGE_ME:51820}"
SERVER_PUBKEY="${SERVER_PUBKEY:-CHANGE_ME_SERVER_PUBLIC_KEY}"
CLIENT_VPN_IP="${CLIENT_VPN_IP:-10.66.66.2/24}"
DNS_IP="${DNS_IP:-1.1.1.1}"
ALLOWED_IPS="${ALLOWED_IPS:-0.0.0.0/0, ::/0}"

if ! command -v wg >/dev/null 2>&1; then
  echo "[ERROR] wg not found at PATH=$PATH"
  exit 1
fi

if ! command -v wg-quick >/dev/null 2>&1; then
  echo "[ERROR] wg-quick not found at PATH=$PATH"
  exit 1
fi

if [[ ! -x "$WG_GO_BIN" ]]; then
  echo "[ERROR] wireguard-go not found: $WG_GO_BIN"
  exit 1
fi

if [[ "$SERVER_ENDPOINT" == "CHANGE_ME:51820" || "$SERVER_PUBKEY" == "CHANGE_ME_SERVER_PUBLIC_KEY" ]]; then
  echo "[ERROR] Please set SERVER_ENDPOINT and SERVER_PUBKEY before running."
  echo "Example: SERVER_ENDPOINT=1.2.3.4:51820 SERVER_PUBKEY=xxx ALLOWED_IPS=10.66.66.0/24 ./scripts/wireguard/local-setup-macos.sh"
  exit 1
fi

mkdir -p "$WG_DIR"
chmod 700 "$WG_DIR"

if [[ ! -f "$WG_PRIVATE_KEY" ]]; then
  wg genkey | tee "$WG_PRIVATE_KEY" | wg pubkey > "$WG_PUBLIC_KEY"
  chmod 600 "$WG_PRIVATE_KEY" "$WG_PUBLIC_KEY"
fi

CLIENT_PRIVKEY="$(cat "$WG_PRIVATE_KEY")"
CLIENT_PUBKEY="$(cat "$WG_PUBLIC_KEY")"

cat > "$WG_CONF" <<CFG
[Interface]
PrivateKey = $CLIENT_PRIVKEY
Address = $CLIENT_VPN_IP
DNS = $DNS_IP

[Peer]
PublicKey = $SERVER_PUBKEY
AllowedIPs = $ALLOWED_IPS
Endpoint = $SERVER_ENDPOINT
PersistentKeepalive = 25
CFG

chmod 600 "$WG_CONF"

echo "[INFO] Generated: $WG_CONF"
echo "[INFO] Private key: $WG_PRIVATE_KEY"
echo "[INFO] Public key: $WG_PUBLIC_KEY"
echo "[INFO] Client public key: $CLIENT_PUBKEY"
echo "[INFO] AllowedIPs: $ALLOWED_IPS"
echo "[INFO] Ask server side to allow this pubkey and assign IP: ${CLIENT_VPN_IP%/*}"
echo "[INFO] Bring interface up with: sudo WG_QUICK_USERSPACE_IMPLEMENTATION=$WG_GO_BIN wg-quick up $WG_CONF"
