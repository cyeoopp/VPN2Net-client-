# WireGuard 源码开发环境（本地、非系统安装）

目标：在本仓库内准备可运行、可修改、可调试的 WireGuard 用户态源码工作区。  
范围：`wireguard-go` + `wireguard-tools`，不涉及内核态改造。

## 1. 目录约定

- 上游源码：`third_party/wireguard/`
- 本地构建产物：`build/wireguard/`
- 不做全局 `sudo install`

产物路径：
- `build/wireguard/bin/wireguard-go`
- `build/wireguard/tools/bin/wg`
- `build/wireguard/tools/bin/wg-quick`

## 2. 依赖

macOS（Homebrew）：

```bash
brew install go wireguard-tools
```

说明：
- `go` 用于编译 `wireguard-go`
- 已安装的系统 `wireguard-tools` 仅作为环境依赖，不影响本项目内产物路径

## 3. 拉取官方源码

```bash
mkdir -p third_party/wireguard

git clone https://git.zx2c4.com/wireguard-go third_party/wireguard/wireguard-go
git clone https://git.zx2c4.com/wireguard-tools third_party/wireguard/wireguard-tools
```

## 4. 本地编译（不污染系统）

### 4.1 编译 wireguard-go

```bash
mkdir -p build/wireguard/.gocache build/wireguard/.gomodcache build/wireguard/bin

cd third_party/wireguard/wireguard-go
GOCACHE=$PWD/../../../build/wireguard/.gocache \
GOMODCACHE=$PWD/../../../build/wireguard/.gomodcache \
GOPROXY=https://goproxy.cn,direct \
make clean && \
GOCACHE=$PWD/../../../build/wireguard/.gocache \
GOMODCACHE=$PWD/../../../build/wireguard/.gomodcache \
GOPROXY=https://goproxy.cn,direct \
make
cp wireguard-go ../../../build/wireguard/bin/wireguard-go
```

### 4.2 编译 wireguard-tools（含 wg-quick）

```bash
mkdir -p build/wireguard/tools

cd third_party/wireguard/wireguard-tools
make -C src clean
make -C src
make -C src \
  PREFIX=$PWD/../../../build/wireguard/tools \
  SYSCONFDIR=$PWD/../../../build/wireguard/tools/etc \
  install
```

## 5. 最小测试启动流程（用户态）

> 说明：此流程验证“工具链可运行”，不是完整生产 VPN 出口配置。

1. 准备 PATH（优先项目内二进制）：

```bash
export PATH="/Users/chenyizhuo/python/lab/VPN/build/wireguard/tools/bin:/Users/chenyizhuo/python/lab/VPN/build/wireguard/bin:$PATH"
```

2. 校验版本：

```bash
wg --version
wg-quick --help | head -n 1
wireguard-go -h || true
```

3. 生成测试密钥：

```bash
wg genkey | tee /tmp/wg-test-private.key | wg pubkey > /tmp/wg-test-public.key
```

4. 使用已有 runbook 生成配置并尝试启动：

- 参考：`docs/runbooks/wireguard-local-macos.md`
- 脚本：`scripts/wireguard/local-setup-macos.sh`

5. 启动/关闭接口：

```bash
sudo wg-quick up wg0
wg show
sudo wg-quick down wg0
```

## 6. 常见问题

1. Go 依赖下载超时：
- 现象：`proxy.golang.org` 超时
- 处理：设置 `GOPROXY=https://goproxy.cn,direct`

2. 安装写入 `/etc/wireguard` 失败：
- 现象：权限错误
- 处理：为 `wireguard-tools` 指定 `SYSCONFDIR` 到项目目录

3. 沙箱/权限影响缓存路径：
- 处理：显式设置 `GOCACHE` 与 `GOMODCACHE` 到 `build/wireguard/`
