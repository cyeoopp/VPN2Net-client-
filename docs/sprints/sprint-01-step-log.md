# Sprint 01 Step Log

记录规则：每执行一个动作就追加一条，包含时间、动作、结果、产出、风险。

## 环境前置
- 时间：2026-03-08 20:45:32 +0800
- 动作：检查工作目录 Git 状态
- 结果：失败（`fatal: not a git repository`）
- 影响：当前目录未初始化 Git，后续无法直接给出 `git` 级别变更追踪
- 处理：使用文件级日志继续完整记录步骤

## 执行记录

### Step 1
- 时间：2026-03-08 20:42 (approx)
- 动作：读取 Sprint 文档与管理方案，确认 Sprint 1 范围
- 结果：完成
- 产出：确认范围仅限 WireGuard/NAT/IP 转发/文档，不含 API/数据库
- 风险：无

### Step 2
- 时间：2026-03-08 20:43 (approx)
- 动作：检查本机环境与 WireGuard 安装状态（macOS / `wg` / `wg-quick`）
- 结果：完成
- 产出：确认系统为 macOS 15.7.2；`wg` 与 `wg-quick` 未安装
- 风险：阻塞本地隧道启动

### Step 3
- 时间：2026-03-08 20:44 (approx)
- 动作：尝试安装 `wireguard-tools`（Homebrew）
- 结果：未执行成功（权限请求被拒绝）
- 产出：无安装产物
- 风险：P0（本地部署阻塞）
- 处理：改为先落地脚本与 runbook，等待安装授权后执行

### Step 4
- 时间：2026-03-08 20:45 (approx)
- 动作：创建本地部署脚本与操作文档
- 结果：完成
- 产出：
  - `scripts/wireguard/local-setup-macos.sh`
  - `docs/runbooks/wireguard-local-macos.md`
- 风险：脚本依赖 `wireguard-tools`，未安装前无法运行

## 当前状态
- Sprint 1 子任务“本地部署 WireGuard”进度：已完成准备（脚本+文档），待安装依赖后执行启动验证
- 下一步：安装 `wireguard-tools` -> 运行脚本生成配置 -> `wg-quick up wg0` 验证

### Step 5
- 时间：2026-03-08 20:50 (approx)
- 动作：确认 `VPN2Net-client` 为 GitHub 仓库名，准备在本地创建仓库目录
- 结果：进行中
- 产出：目标仓库 URL = `https://github.com/cyeoopp/VPN2Net-client.git`
- 风险：若网络或权限受限，克隆可能失败

### Step 6
- 时间：2026-03-08 20:51 (approx)
- 动作：执行 `git clone https://github.com/cyeoopp/VPN2Net-client.git`
- 结果：失败（Repository not found）
- 产出：未创建目标仓库目录
- 风险：P0（无法在正确仓库继续 Sprint 1）
- 处理：等待用户提供可访问的正确仓库地址（可能是仓库名/owner 拼写差异或私有仓库权限问题）

### Step 7
- 时间：2026-03-08 20:55 (approx)
- 动作：用户确认 GitHub 侧为空仓库，改为本地初始化仓库
- 结果：执行中
- 产出：切换为 `git init` 路径，不再依赖 `clone`
- 风险：远端地址未确认前无法 push

### Step 8
- 时间：2026-03-08 20:55 (approx)
- 动作：设置默认分支为 `main` 并检查工作区
- 结果：完成
- 产出：本地仓库可提交；当前存在未跟踪文档与脚本文件
- 风险：无

### Step 8
- 时间：2026-03-08 20:56 (approx)
- 动作：执行 `git branch -M main && git status --short`
- 结果：首次失败（`.git/HEAD.lock` 权限错误）
- 产出：定位为权限问题
- 风险：P1（影响仓库初始化连续性）

### Step 9
- 时间：2026-03-08 20:56 (approx)
- 动作：提权重试 `git branch -M main && git status --short`
- 结果：成功
- 产出：
  - 当前分支：`main`
  - 未跟踪文件：`.codex/`, `AGENTS.md`, `docs/`, `scripts/`
- 风险：已解除

### Step 10
- 时间：2026-03-08 20:58 (approx)
- 动作：提权执行 `brew install wireguard-tools`
- 结果：成功
- 产出：安装完成 `wireguard-tools 1.0.20260223`（含 `wireguard-go`）
- 风险：已解除本地部署工具阻塞

### Step 11
- 时间：2026-03-08 20:58 (approx)
- 动作：验证 WireGuard 工具链可用（`which wg` / `wg --version` / `which wg-quick`）
- 结果：完成
- 产出：
  - `wg` 路径：`/opt/homebrew/bin/wg`
  - `wg` 版本：`wireguard-tools v1.0.20260223`
  - `wg-quick` 路径：`/opt/homebrew/bin/wg-quick`
- 备注：`wg-quick --version` 在该实现下返回 usage 文本，属正常行为

### Step 12
- 时间：2026-03-08 20:59 (approx)
- 动作：评估下一执行条件（生成可用客户端配置并启动 `wg0`）
- 结果：阻塞
- 产出：确认必须输入服务端参数后才能继续
- 阻塞信息：
  - `SERVER_ENDPOINT`（示例：`1.2.3.4:51820`）
  - `SERVER_PUBKEY`（服务端 WireGuard 公钥）
- 风险：P0（无服务端参数无法建立隧道）

### Step 13
- 时间：2026-03-08 21:05 (approx)
- 动作：接收“源码工作区”任务并扫描仓库结构，确定源码落点
- 结果：完成
- 产出：目录规划
  - `third_party/wireguard/`：上游源码
  - `build/wireguard/`：本地构建与运行产物
  - `docs/`：开发与 hacking 文档
- 风险：需网络拉取上游代码，可能受访问策略影响

### Step 14
- 时间：2026-03-08 21:05 (approx)
- 动作：创建源码/构建目录骨架
- 结果：完成
- 产出：`third_party/wireguard/`、`build/wireguard/bin`、`build/wireguard/out`
- 风险：无

### Step 15
- 时间：2026-03-08 22:30 (approx)
- 动作：克隆官方源码
- 结果：成功
- 产出：
  - `third_party/wireguard/wireguard-go`
  - `third_party/wireguard/wireguard-tools`
- 风险：无

### Step 16
- 时间：2026-03-08 22:35 (approx)
- 动作：首次编译 `wireguard-go` 与 `wireguard-tools`
- 结果：部分失败
- 产出：识别两类问题
  - `wireguard-go` 缺少 Go 编译器
  - `wireguard-tools` 需使用 `src/Makefile`，且默认会尝试写 `/etc/wireguard`
- 风险：P1（构建流程未稳定）

### Step 17
- 时间：2026-03-08 22:36 (approx)
- 动作：安装 Go 编译器（Homebrew）
- 结果：成功
- 产出：`go 1.26.1`
- 风险：无

### Step 18
- 时间：2026-03-08 22:37 (approx)
- 动作：本地编译安装 `wireguard-tools`
- 结果：成功
- 产出：
  - `build/wireguard/tools/bin/wg`
  - `build/wireguard/tools/bin/wg-quick`
  - man 文档与本地 `etc/wireguard` 目录
- 关键参数：`PREFIX=.../build/wireguard/tools`、`SYSCONFDIR=.../build/wireguard/tools/etc`
- 风险：无

### Step 19
- 时间：2026-03-08 22:38 (approx)
- 动作：本地编译 `wireguard-go`（限定缓存目录到项目内）
- 结果：成功
- 产出：`build/wireguard/bin/wireguard-go`
- 关键参数：`GOCACHE`、`GOMODCACHE`、`GOPROXY=https://goproxy.cn,direct`
- 风险：网络环境对 Go 依赖下载仍敏感（可复现风险）

### Step 20
- 时间：2026-03-08 22:45 (approx)
- 动作：编写源码工作区文档与 hacking 地图
- 结果：完成
- 产出：
  - `docs/wireguard_dev_setup.md`
  - `docs/wireguard_hacking_map.md`
- 风险：文档基于当前上游版本，后续上游变更需同步

### Step 21
- 时间：2026-03-08 22:47 (approx)
- 动作：执行最小可运行校验（`wg genkey | wg pubkey`）
- 结果：成功
- 产出：确认项目内构建的 `wg` 二进制可正常运行
- 风险：无

### Step 22
- 时间：2026-03-08 23:05 (approx)
- 动作：扫描仓库并初始化 FastAPI 分层骨架（app/configs/scripts/tests/docs）
- 结果：完成
- 产出：最小可运行后端结构与占位实现
- 风险：业务逻辑均为 stub，尚未接入真实 WG

### Step 23
- 时间：2026-03-08 23:06 (approx)
- 动作：最小自检（导入 app.main）
- 结果：成功
- 产出：应用标题输出 `VPN2Net Backend`
- 风险：无

### Step 24
- 时间：2026-03-08 23:08 (approx)
- 动作：尝试安装/验证 pytest 依赖并执行单测
- 结果：失败（网络/SSL 访问 PyPI 异常，pytest 未安装）
- 产出：确认当前环境可跑 FastAPI，但无法完成 pytest 执行验证
- 风险：P1（测试验证阻塞）

### Step 25
- 时间：2026-03-08 23:10 (approx)
- 动作：清理导入自检产生的 `__pycache__` 临时文件
- 结果：完成
- 产出：仓库保持为源码级骨架，无多余缓存文件
- 风险：无

### Step 26
- 时间：2026-03-08 23:34 (approx)
- 动作：按“单仓库 + 控制端FastAPI + 客户端Agent”目标落地新结构
- 结果：完成
- 产出：`apps/control-server`、`apps/client-agent`、`packages/shared`、新脚本与文档
- 风险：旧 `app/` 骨架仍保留，后续需明确弃用策略

### Step 27
- 时间：2026-03-08 23:37 (approx)
- 动作：最小自检服务端与客户端入口
- 结果：成功
- 产出：
  - 客户端 CLI 帮助可用
  - 服务端 `health/register/list/generate-config` 四个接口可返回
- 风险：无

### Step 28
- 时间：2026-03-08 23:38 (approx)
- 动作：客户端注册逻辑改为复用 `packages/shared` 注册模型
- 结果：完成
- 产出：减少服务端/客户端字段定义重复
- 风险：无

### Step 29
- 时间：2026-03-08 23:40 (approx)
- 动作：清理 `apps/` 与 `packages/` 下 `__pycache__` 临时文件并复验 agent 入口
- 结果：完成
- 产出：源码树干净；`python -m agent.main --help` 可用
- 风险：无

### Step 30
- 时间：2026-03-08 23:45 (approx)
- 动作：确认用户同意后执行重复骨架清理（移除旧 `app/` 与旧根级 `tests/`）
- 结果：进行中
- 产出：目标保留 `apps/control-server` 与 `apps/client-agent` 为唯一主路径
- 风险：若旧目录存在未迁移内容会丢失（已先做文件清点）

### Step 31
- 时间：2026-03-08 23:46 (approx)
- 动作：删除重复旧骨架目录 `app/` 与旧根级 `tests/`
- 结果：成功
- 产出：服务端唯一主路径为 `apps/control-server/app`，客户端为 `apps/client-agent/agent`
- 风险：无（已按确认执行）

### Step 32
- 时间：2026-03-08 23:46 (approx)
- 动作：清理 `__pycache__` 临时目录
- 结果：成功
- 产出：仓库保持为源码与文档文件
- 风险：无

### Step 33
- 时间：2026-03-09 00:05 (approx)
- 动作：新增仓库根目录用途说明文档
- 结果：完成
- 产出：`docs/repo-structure.md`
- 风险：无
