# 本地准备 WireGuard 服务端配置（Linux）

目标：在项目目录内生成服务端专用 WireGuard 密钥和 `wg0.conf`，再手动同步到 Linux 服务端。

## 1. 目录约定

服务端文件固定放在：

```bash
./configs/wireguard/server/wg0.conf
./configs/wireguard/server/private.key
./configs/wireguard/server/public.key
```

客户端文件固定放在：

```bash
./configs/wireguard/client/wg0.conf
./configs/wireguard/client/private.key
./configs/wireguard/client/public.key
```

## 2. 生成服务端配置

示例：

```bash
CLIENT_PUBLIC_KEY=<client_public_key> \
CLIENT_ALLOWED_IPS=10.88.0.2/32 \
SERVER_VPN_CIDR=10.88.0.1/24 \
SERVER_LISTEN_PORT=51820 \
./scripts/wireguard/server-setup-linux.sh
```

如果服务端需要转发/NAT，可补充：

```bash
SERVER_POST_UP='iptables -t nat -A POSTROUTING -o eth0 -j MASQUERADE'
SERVER_POST_DOWN='iptables -t nat -D POSTROUTING -o eth0 -j MASQUERADE'
```

## 3. 同步到 Linux 服务端

将项目内生成的配置同步到服务端：

```bash
scp ./configs/wireguard/server/wg0.conf ubuntu@<server_ip>:/tmp/wg0.conf
```

服务端安装到标准路径：

```bash
sudo install -d -m 700 /etc/wireguard
sudo install -m 600 /tmp/wg0.conf /etc/wireguard/wg0.conf
```

如果服务端仍使用独立的密钥文件，也可将项目内密钥一起同步：

```bash
scp ./configs/wireguard/server/private.key ubuntu@<server_ip>:/tmp/wg0.key
sudo install -m 600 /tmp/wg0.key /etc/wireguard/wg0.key
```

## 4. 启动与验证

```bash
sudo wg-quick down wg0 || true
sudo wg-quick up wg0
sudo wg show
ip addr show wg0
```

## 5. 边界说明

- 本脚本只生成项目内服务端配置，不直接操作远端 Linux 网络。
- 现阶段服务端与客户端目录已拆开，避免密钥和 `wg0.conf` 串用。
- 是否做默认路由导出，取决于你是否配置 `PostUp`/`PostDown` 的 NAT 规则。
