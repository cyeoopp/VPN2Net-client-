# 本地部署 WireGuard（macOS）

目标：在本机完成 WireGuard 客户端接入，连接 Sprint 1 的 VPS 出口节点。

## 1. 依赖

```bash
make sure these repo-local binaries already exist:
- `build/wireguard/bin/wireguard-go`
- `build/wireguard/tools/bin/wg`
- `build/wireguard/tools/bin/wg-quick`
```

校验：

```bash
./build/wireguard/tools/bin/wg --version
./build/wireguard/tools/bin/wg-quick --help | head -n 1
./build/wireguard/bin/wireguard-go -h || true
```

## 2. 生成本地配置

```bash
SERVER_ENDPOINT=<vps_ip>:51820 \
SERVER_PUBKEY=<server_public_key> \
CLIENT_VPN_IP=10.66.66.2/24 \
./scripts/wireguard/local-setup-macos.sh
```

执行后会输出客户端公钥，需要添加到服务端 peer。

生成后的本地文件默认位于：

```bash
./configs/wireguard/client/wg0.conf
./configs/wireguard/client/private.key
./configs/wireguard/client/public.key
```

如果已有旧配置文件，先导入到项目内配置目录：

```bash
./scripts/wg_reload.sh /path/to/wg0.conf
```

## 3. 启动与验证

启动：

```bash
sudo WG_QUICK_USERSPACE_IMPLEMENTATION=$PWD/build/wireguard/bin/wireguard-go \
  ./build/wireguard/tools/bin/wg-quick up ./configs/wireguard/client/wg0.conf
```

状态检查：

```bash
./build/wireguard/tools/bin/wg show
ifconfig wg0
```

出口验证：

```bash
curl -4 ifconfig.me
```

预期：返回 VPS 公网 IP。

## 4. 停止与回滚

停止：

```bash
sudo ./build/wireguard/tools/bin/wg-quick down ./configs/wireguard/client/wg0.conf
```

移除本地配置（可选）：

```bash
rm -f ./configs/wireguard/client/wg0.conf
rm -f ./configs/wireguard/client/private.key
rm -f ./configs/wireguard/client/public.key
```

## 5. 常见故障

1. `Handshake did not complete`：检查 VPS 安全组 UDP/51820、防火墙、Endpoint IP。
2. 有隧道无出网：检查服务端 `net.ipv4.ip_forward=1` 与 NAT 规则。
3. DNS 失败：更换 `DNS` 为 `8.8.8.8` 或 `1.1.1.1`。
