# BASELINE.md — 3 条能力链基线测试记录

**日期**：2026-12-25 · **仓库**：`chengege/cad-dxf-audit-skill` @ `main` · **环境**：Python 3.13.14 + ezdxf 1.4.5（项目内 `.venv`，已 gitignore）

## 测试命令

```bash
PYTHONPATH="runtime/cad-2d-skill/src" .venv/Scripts/python.exe -m pytest -q \
  runtime/cad-2d-skill/tests/unit/test_repeat_drawing_audit.py \
  runtime/cad-2d-skill/tests/unit/revision/test_common.py \
  runtime/cad-2d-skill/tests/unit/revision/test_legacy_authorized_scope.py \
  runtime/cad-2d-skill/tests/unit/revision/test_core_correctness_and_concurrency.py
```

## 结果汇总

| 能力链 | 覆盖测试 | 结果 |
| --- | --- | --- |
| 1. `audit_legacy_dxf` 旧版 DXF 审计 | `tests/unit/test_repeat_drawing_audit.py`、`test_core_correctness_and_concurrency.py::test_p0_3_legacy_clean_preserves_narrow_rectangle_4_vertices_and_ocs_gap_buckets` | 通过 |
| 2. `compare_untouched` 范围外零改动校验 | `tests/unit/revision/test_common.py`、`tests/unit/revision/test_legacy_authorized_scope.py` | 通过 |
| 3. `.cad-checkpoints` 快照与回滚 | `tests/unit/revision/test_core_correctness_and_concurrency.py::test_p1_5_eight_thread_concurrent_checkpoints_preferences_feedback_and_domain_fixes` | 通过 |

- 合计：**61 passed**（54 + 7），0 failed，0 skipped。
- 实测耗时：54 passed in 5.81s；7 passed in 5.03s。

## 结论

当前仓库（未删除任何源码）下，3 条承诺能力链全部通过基线测试。该结果作为后续源码裁剪的回归基线：只有当依据 `KEEP.md` 完成裁剪后重跑本基线仍全通过，才允许删除对应源码。

## 备注

- 首次直接运行 `pytest` 时因缺少 `matplotlib` 等依赖在收集阶段报错，已在项目内 `.venv` 按 `requirements.txt` 安装依赖后通过；`.venv/` 已由 `.gitignore` 忽略，不影响仓库。
