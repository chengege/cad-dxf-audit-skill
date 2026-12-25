---
name: cad-dxf-audit
description: CAD DXF 审计与局部修订 Skill（图核 / DraftGuard，改一处，核全图）。用于外发前旧版 DXF 审计（重复线、微间隙、篡改尺寸标注）与局部精确修订，并通过 compare_untouched 与 .cad-checkpoints 确认范围外特征零改动。当前仅支持 DXF，不处理 DWG/STEP。
---

# 图核 / DraftGuard — CAD DXF 审计与局部修订 Skill

> 改一处，核全图 · 基于 XiaoGuai23/cad-operations-skill（MIT License，Copyright (c) 2026 Rick）修改，详见 THIRD_PARTY_NOTICES.md。
> 当前仅支持 DXF，不处理 DWG/STEP。完整边界见 [SCOPE.md](SCOPE.md)，依赖归类见 [KEEP.md](KEEP.md)。

## 交付包工具列表（仅 3 条能力链）

本 Skill 只暴露以下三条已验证能力链，不提供其他制图模板或行业套件。

| 能力链 | 核心函数 / 存储 | MCP 入口 | 交付物 |
| --- | --- | --- | --- |
| 1. 旧版 DXF 审计 | `cad_skill_core.inspection.legacy_audit.audit_legacy_dxf` / `clean_legacy_dxf` | `cad_audit_legacy_drawing` | 重复线、CAM 微间隙、篡改尺寸标注、炸开假尺寸、文字与线条碰撞审计报告；可选确定性清理 |
| 2. 范围外零改动校验 | `cad_skill_core.revision.common.compare_untouched` | `cad_apply_revision_ir`（内置 `compare_untouched` 护栏）、`cad_vector_diff`、`cad_preview_and_diff` | 修改前后句柄级差异，确认除目标特征外其余特征零改动 |
| 3. 修订前快照与回滚 | `.cad-checkpoints` / `cad_skill_core.revision.checkpoints` | `cad_apply_revision_ir`（`auto_checkpoint` / `rollback_checkpoint_id`）、资源 `cad://checkpoints`；CLI `cad-skill checkpoint` | 不可变工作副本快照、操作日志与原子回滚 |

## 标准工作流（改一处，核全图）

1. 只读原始 DXF，记录哈希；在工作副本上操作，不覆盖原件。
2. 修订前创建 `.cad-checkpoints` 快照。
3. 仅修改授权目标句柄或 `modify_where` 筛选范围。
4. 运行 `audit_legacy_dxf` 检查重复线、微间隙与尺寸真实性。
5. 运行 `compare_untouched` 确认范围外特征零改动；若不满足，用检查点原子回滚。
6. 交付修订 DXF + 审计报告 + 差异核验结果。

## 明确不支持

- 不处理 DWG / STEP / 3D 实体、桥梁、暖通天正、变电站 SLD、污水厂水力高程等宽场景。
- 不做从零制图、注册、计费或服务端托管。
- 边界详情见 [SCOPE.md](SCOPE.md)。
