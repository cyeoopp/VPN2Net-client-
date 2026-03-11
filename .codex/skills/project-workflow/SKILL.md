---
name: project-workflow
description: 固化“先分析任务、再最小改动、最后输出变更摘要和 commit 建议”的轻量流程。仅在需要统一执行节奏与交付格式时使用；核心规则仍以仓库 AGENTS.md 为准。
---

# Project Workflow

1. 先读取仓库根目录 `AGENTS.md`，将其作为最高优先级规则。
2. 在动手前先输出简短分析：任务目标、影响范围、边界条件。
3. 执行最小改动：只改当前任务必需内容，不引入无关重构。
4. 交付时输出固定摘要：
- 变更目的
- 主要改动
- 风险与回滚
5. 结合 `docs/commit-template.txt` 给出 commit 建议。

若本 skill 与 `AGENTS.md` 有冲突，一律遵循 `AGENTS.md`。
