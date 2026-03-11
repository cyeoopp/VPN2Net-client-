# 仓库目录说明

本文说明仓库根目录下主要文件夹/文件的用途，方便快速判断“该去哪里改”。

## 根目录总览

- `apps/`
  - 业务主代码。
  - `apps/control-server/`：服务端 FastAPI 控制面。
  - `apps/client-agent/`：客户端 Python Agent（CLI）。

- `packages/`
  - 服务端与客户端共享代码。
  - `packages/shared/`：共享模型、常量、错误定义，减少两端重复。

- `configs/`
  - 配置文件生命周期目录。
  - `templates/`：模板。
  - `generated/`：生成产物（例如客户端配置）。
  - `examples/`：示例配置。

- `scripts/`
  - 开发/运行辅助脚本（默认安全）。
  - 例如：启动服务端、启动客户端、健康检查、dry-run 的 wg reload。

- `docs/`
  - 项目文档与流程文档。
  - 包含架构说明、API 文档、路线图、Sprint 记录、runbook。

- `third_party/`
  - 第三方上游源码工作区。
  - 当前主要是 `wireguard` 相关源码，用于阅读/编译/二次开发参考。

- `build/`
  - 本地构建产物目录。
  - 当前用于存放本地编译的 wireguard 二进制，不作为业务源码。

## 根目录关键文件

- `AGENTS.md`
  - 本仓库 Codex 工作规范，优先级最高。

- `README.md`
  - 项目总说明、运行方式、当前能力边界。

- `.env.example`
  - 环境变量示例，复制为 `.env` 后按需修改。

- `requirements.txt`
  - Python 依赖清单。

- `Makefile`
  - 常用开发命令入口（安装、运行、测试）。

## 修改建议

- 改 API 行为：优先改 `apps/control-server/app/api` 与 `services`。
- 改客户端流程：优先改 `apps/client-agent/agent/services`。
- 改与 WireGuard 的交互：优先改 `apps/client-agent/agent/adapters/wireguard`。
- 改两端公共字段：优先改 `packages/shared`。
- 不建议直接改：`third_party/`（除非明确要做上游源码级改造）。
