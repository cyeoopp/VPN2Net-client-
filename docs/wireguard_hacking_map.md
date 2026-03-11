# WireGuard Hacking Map（用户态）

目标：快速定位最值得改的入口，支持后续控制面集成。  
范围：`wireguard-go` + `wireguard-tools`；不涉及内核态。

## 1. 先看这些文件

### 1.1 wireguard-go（优先级从高到低）

1. `third_party/wireguard/wireguard-go/main.go`
- 程序入口、设备创建、UAPI listener 启动、日志级别入口。

2. `third_party/wireguard/wireguard-go/device/uapi.go`
- 配置协议核心：`IpcSetOperation` / `IpcGetOperation`。
- 控制面最直接的对接点（把 API 请求翻译为 UAPI set/get）。

3. `third_party/wireguard/wireguard-go/device/peer.go`
- `NewPeer`、peer 生命周期、启动/停止逻辑。

4. `third_party/wireguard/wireguard-go/device/device.go`
- 设备状态、`RemovePeer`、bind 更新、整体资源管理。

5. `third_party/wireguard/wireguard-go/device/logger.go`
- `Verbosef`/`Errorf` 定义；统一接入结构化日志最合适的切入点。

6. `third_party/wireguard/wireguard-go/ipc/*`
- UAPI socket/管道层；做控制面桥接与调试时需要理解。

### 1.2 wireguard-tools（优先级从高到低）

1. `third_party/wireguard/wireguard-tools/src/wg.c`
- CLI 子命令分发入口（`show/set/setconf/syncconf`）。

2. `third_party/wireguard/wireguard-tools/src/setconf.c`
- 配置文件解析并下发到内核/用户态接口，`syncconf` 差异同步逻辑在这里。

3. `third_party/wireguard/wireguard-tools/src/config.c`
- 配置文本解析结构化入口。

4. `third_party/wireguard/wireguard-tools/src/ipc.c`
- `ipc_get_device` / `ipc_set_device`，与 WireGuard 设备通信桥。

5. `third_party/wireguard/wireguard-tools/src/show.c` + `showconf.c`
- 运行态观测入口，调试和导出当前配置时最常用。

6. `third_party/wireguard/wireguard-tools/src/wg-quick/darwin.bash`
- macOS 下接口启动、路由、DNS 和 `wireguard-go` 调用流程。

## 2. 按关注点定位

### 2.1 配置加载

- `wireguard-tools/src/config.c`：配置解析
- `wireguard-tools/src/setconf.c`：配置应用（add/set/sync）
- `wireguard-go/device/uapi.go`：最终配置写入设备

建议改法：
- 保持上层控制面生成标准 `wg setconf` 兼容配置；减少对底层协议直接耦合。

### 2.2 Peer 管理

- `wireguard-go/device/peer.go`：创建/启动/停止 peer
- `wireguard-go/device/device.go`：`RemovePeer` 等操作
- `wireguard-go/device/uapi.go`：处理 `public_key`、`remove`、`replace_allowed_ips`

建议改法：
- 控制面只做“声明式 peer 状态”，通过 UAPI 统一下发，避免多入口修改 peer。

### 2.3 日志与调试

- `wireguard-go/device/logger.go`：日志 API
- `wireguard-go/main.go`：日志级别初始化
- `wireguard-go/device/send.go` / `receive.go`：握手、收发关键日志
- `wireguard-tools/src/show.c`：运行态观测

建议改法：
- 在 `logger.go` 做轻量包装（增加 request_id/peer_id 上下文），不要在热点路径做重 IO。

### 2.4 与未来控制面衔接

优先方案（推荐）：
1. 控制面（FastAPI）维护设备状态与期望配置。
2. 控制面生成 `setconf` 格式文本。
3. 调用项目内 `build/wireguard/tools/bin/wg setconf|syncconf`。
4. 对于查询类操作，调用 `wg show` / `wg showconf`。

直接嵌入方案（谨慎）：
- 直接对接 `wireguard-go` UAPI socket（`device/uapi.go` 协议），适合后续高阶优化。

### 2.5 最小测试启动流程

1. 产物校验：
- `build/wireguard/bin/wireguard-go`
- `build/wireguard/tools/bin/wg`
- `build/wireguard/tools/bin/wg-quick`

2. 配置生成：
- 使用 `scripts/wireguard/local-setup-macos.sh`

3. 启动与观测：
- `sudo wg-quick up wg0`
- `wg show`
- `sudo wg-quick down wg0`

## 3. 适合做自定义控制逻辑的点

1. `wireguard-tools/src/setconf.c`
- 做“配置 diff + 幂等下发 + 错误分类”的最佳位置。

2. `wireguard-go/device/uapi.go`
- 做 UAPI 输入校验增强、审计日志、限流。

3. `wireguard-go/device/logger.go`
- 做结构化日志或上报桥接（不改核心协议）。

4. `wireguard-tools/src/wg-quick/darwin.bash`
- 做 macOS 本地网络细节策略（路由、DNS、策略路由）。

5. 控制面外层（推荐新增项目代码，而非重改上游）
- 在你自己的 Python/FastAPI 层实现：模板生成、审批、回滚、重试、审计。
