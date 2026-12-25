# SCOPE — 图核 / DraftGuard 能力与边界

**版本**：v1.0 · **口号**：改一处，核全图 · **基础资产**：XiaoGuai23/cad-operations-skill（MIT License，Copyright (c) 2026 Rick）

## 支持（当前交付包只承诺这 3 条能力链）

| 能力链 | 入口 | 说明 |
| --- | --- | --- |
| 外发前旧版 DXF 审计 | `audit_legacy_dxf` / `cad_audit_legacy_drawing` | 检测重复线、CAM 微间隙、篡改尺寸标注、炸开假尺寸、退化图元、文字与线条碰撞；可选确定性清理 |
| 局部精确修订 + 范围外零改动校验 | `compare_untouched` / `cad_apply_revision_ir` / `cad_vector_diff` | 仅改动授权句柄或 `modify_where` 筛选范围，输出改前改后差异核验，确认其余特征零改动 |
| 修订前快照与原子回滚 | `.cad-checkpoints` / `cad_skill_core.revision.checkpoints` / `cad-skill checkpoint` | 不可变工作副本快照、操作日志与一键回滚 |

**文件格式**：仅 `.dxf`。输入为合成或脱敏 DXF，输出为修订 DXF + 审计报告 + 差异核验结果。

## 不支持（明确排除，客户安装后不会看到这些入口）

- **格式**：不处理 DWG、STEP、STP、STL、GLB、CATPart、PDF 红线销项、`.ctb` 出图。
- **行业模板**：不提供桥梁 22 张 A3 图册、公路路面、变电站 SLD、天正暖通重构、污水厂水力高程等入口。
- **从零制图**：不做 2D/3D 参数化零件生成、装配联动、BOM 与标题栏、3D 放样/抽壳/布尔。
- **工程计算**：不做桥梁结构验算、IEC 60909 短路计算、水力模拟与 CFD。
- **产品化能力**：不做注册、登录、计费、额度、支付回调、加密打包、服务端托管、按量计费。

## 交付与合规边界

- 保留上游 `LICENSE` 原文（Copyright (c) 2026 Rick）与 `THIRD_PARTY_NOTICES.md`；不宣称原创或官方版。
- 只读原图、保留文件哈希，在独立目录处理工作副本；不使用真实客户图纸做推广素材。
- 审计与差异报告仅反映所列文件的机器检查结果，不替代注册工程师审图与签章。
- 本阶段为白标明文 Skill 包，通过 GitHub 仓库 URL 安装；源码裁剪留到出现付费客户后依据 `KEEP.md` 执行。
