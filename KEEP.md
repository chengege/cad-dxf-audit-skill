# KEEP.md — 依赖分析与源码裁剪依据

**图核 / DraftGuard (`cad-dxf-audit-skill`)** · 由 `scripts/scope_dependency_analysis.py` 自动生成。

> 本文件只是**分类标记**，不是删除清单。本阶段不做任何源码删除；源码裁剪留到出现付费客户后，依据本表逐项确认并跑回归测试。

## 分析方法

- 以 `SCOPE.md` 的 3 条能力链为种子，对 `runtime/cad-2d-skill/src` 下全部 Python 模块做 AST 静态导入分析（含相对导入、包内导入与 `import_module` 字面量）。
- **保留（KEEP）**：种子模块及其正向依赖闭包。
- **待定（PENDING）**：共享枢纽模块（CLI/MCP 注册表/沙箱/统一验收等，含范围内与范围外混写代码，需函数级拆分）、KEEP 模块的动态导入目标、以及含 KEEP 模块的包 `__init__.py`。
- **可移除（REMOVABLE）**：不在上述两类中、且属于宽场景或无关能力的实现与文档。

_注：静态闭包是保守上界，可能包含仅在 DWG/桌面 CAD 分支触发、DXF-only 路径不会调用的辅助模块；最终裁剪必须结合回归测试确认，不在本阶段删除。_

## 种子模块（3 条能力链）

- `cad_skill_core.inspection.legacy_audit`
- `cad_skill_core.inspection.revision_scope`
- `cad_skill_core.revision.checkpoints`
- `cad_skill_core.revision.common`

## 统计

| 类别 | Python 模块数 | 文档/资源条目数 |
| --- | ---: | ---: |
| 保留 KEEP | 30 | 19 |
| 待定 PENDING | 7 | 9 |
| 可移除 REMOVABLE | 214 | 52 |
| **合计** | **251** | — |

## 一、保留（KEEP）

### Python 模块

- `runtime/cad-2d-skill/src/cad_skill_core.autocad`
- `runtime/cad-2d-skill/src/cad_skill_core.autocad.discovery`
- `runtime/cad-2d-skill/src/cad_skill_core.autocad.executor`
- `runtime/cad-2d-skill/src/cad_skill_core.autocad.models`
- `runtime/cad-2d-skill/src/cad_skill_core.autocad.system_tools`
- `runtime/cad-2d-skill/src/cad_skill_core.cad_drivers._libredwg_plot`
- `runtime/cad-2d-skill/src/cad_skill_core.cad_drivers.autocad_driver`
- `runtime/cad-2d-skill/src/cad_skill_core.cad_drivers.libredwg`
- `runtime/cad-2d-skill/src/cad_skill_core.cad_drivers.models`
- `runtime/cad-2d-skill/src/cad_skill_core.cad_drivers.native_ops`
- `runtime/cad-2d-skill/src/cad_skill_core.cad_drivers.registry`
- `runtime/cad-2d-skill/src/cad_skill_core.cad_drivers.roundtrip`
- `runtime/cad-2d-skill/src/cad_skill_core.cad_drivers.vendors`
- `runtime/cad-2d-skill/src/cad_skill_core.cad_releases`
- `runtime/cad-2d-skill/src/cad_skill_core.drawing_time`
- `runtime/cad-2d-skill/src/cad_skill_core.dxf_metadata`
- `runtime/cad-2d-skill/src/cad_skill_core.dxf_safety`
- `runtime/cad-2d-skill/src/cad_skill_core.inspection.drawing_structure`
- `runtime/cad-2d-skill/src/cad_skill_core.inspection.legacy_audit`
- `runtime/cad-2d-skill/src/cad_skill_core.inspection.revision_scope`
- `runtime/cad-2d-skill/src/cad_skill_core.path_guard`
- `runtime/cad-2d-skill/src/cad_skill_core.rendering.plot_style_table`
- `runtime/cad-2d-skill/src/cad_skill_core.rendering.vector_comparison`
- `runtime/cad-2d-skill/src/cad_skill_core.rendering.vector_registration`
- `runtime/cad-2d-skill/src/cad_skill_core.rendering.vector_scene`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.checkpoints`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.common`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.dwg_ecosystem`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.post_verify`
- `runtime/cad-2d-skill/src/cad_skill_core.web_assets`

### 文档与资源

- `.gitattributes`
- `.gitignore`
- `BASELINE.md`
- `KEEP.md`
- `LICENSE`
- `MANIFEST.in`
- `README.md`
- `README_ZH.md`
- `SCOPE.md`
- `SKILL.md`
- `THIRD_PARTY_NOTICES.md`
- `UPSTREAM_README.md`
- `UPSTREAM_README_ZH.md`
- `agents/openai.yaml`
- `examples/demo-delivery/`
- `pyproject.toml`
- `requirements.txt`
- `setup.py`
- `tests/smoke_test.py`

## 二、待定（PENDING）

_shared hub：需函数级裁剪，不能直接整文件删除。_

### Python 模块

- `runtime/cad-2d-skill/src/cad_skill_core.cad_drivers.delivery_evidence`
- `runtime/cad-2d-skill/src/cad_skill_core.cli`
- `runtime/cad-2d-skill/src/cad_skill_core.inspection.unified_acceptance`
- `runtime/cad-2d-skill/src/cad_skill_core.mcp.http_app`
- `runtime/cad-2d-skill/src/cad_skill_core.mcp.registry`
- `runtime/cad-2d-skill/src/cad_skill_core.mcp.sandbox`
- `runtime/cad-2d-skill/src/cad_skill_core.mcp.showcase_ui`

### 文档与资源

- `companion-skills/cad-revision-and-acceptance/`
- `examples/public-regressions/`
- `examples/revision-tools/`
- `references/drawing-comparison-and-edits.md`
- `references/mcp-server-guide.md`
- `references/revision-tools-api.md`
- `references/revision-tools.md`
- `references/unified-acceptance-and-delivery.md`
- `scripts/sync_agent_skills.py`

## 三、可移除（REMOVABLE）

_仅作为后续裁剪候选；本阶段未删除任何文件。_

### Python 模块

- `runtime/cad-2d-skill/src/cad_skill_core`
- `runtime/cad-2d-skill/src/cad_skill_core.__main__`
- `runtime/cad-2d-skill/src/cad_skill_core.benchmark`
- `runtime/cad-2d-skill/src/cad_skill_core.benchmark.cad1k_eval`
- `runtime/cad-2d-skill/src/cad_skill_core.benchmark.cad1k_harness`
- `runtime/cad-2d-skill/src/cad_skill_core.benchmark.learning_eval`
- `runtime/cad-2d-skill/src/cad_skill_core.benchmark.public_evidence`
- `runtime/cad-2d-skill/src/cad_skill_core.benchmark.regression_flywheel`
- `runtime/cad-2d-skill/src/cad_skill_core.benchmark.skill_routing_eval`
- `runtime/cad-2d-skill/src/cad_skill_core.cad_drivers`
- `runtime/cad-2d-skill/src/cad_skill_core.cad_drivers._delivery_reuse`
- `runtime/cad-2d-skill/src/cad_skill_core.cad_drivers.com_retry`
- `runtime/cad-2d-skill/src/cad_skill_core.cad_drivers.live_draw`
- `runtime/cad-2d-skill/src/cad_skill_core.cad_drivers.live_session`
- `runtime/cad-2d-skill/src/cad_skill_core.cad_drivers.vector_pdf_delivery`
- `runtime/cad-2d-skill/src/cad_skill_core.civil`
- `runtime/cad-2d-skill/src/cad_skill_core.civil.bridge_advanced`
- `runtime/cad-2d-skill/src/cad_skill_core.civil.bridge_calc`
- `runtime/cad-2d-skill/src/cad_skill_core.civil.bridge_calc_book`
- `runtime/cad-2d-skill/src/cad_skill_core.civil.bridge_change_impact`
- `runtime/cad-2d-skill/src/cad_skill_core.civil.bridge_checks`
- `runtime/cad-2d-skill/src/cad_skill_core.civil.bridge_drawings`
- `runtime/cad-2d-skill/src/cad_skill_core.civil.bridge_fem_solver`
- `runtime/cad-2d-skill/src/cad_skill_core.civil.bridge_figures`
- `runtime/cad-2d-skill/src/cad_skill_core.civil.bridge_tendon_and_support`
- `runtime/cad-2d-skill/src/cad_skill_core.civil.bridge_thesis_docx`
- `runtime/cad-2d-skill/src/cad_skill_core.civil.bridge_verify`
- `runtime/cad-2d-skill/src/cad_skill_core.civil.pavement`
- `runtime/cad-2d-skill/src/cad_skill_core.civil.sheet_packer`
- `runtime/cad-2d-skill/src/cad_skill_core.civil.subgrade_and_retaining`
- `runtime/cad-2d-skill/src/cad_skill_core.civil.symbols`
- `runtime/cad-2d-skill/src/cad_skill_core.documents`
- `runtime/cad-2d-skill/src/cad_skill_core.documents.extract`
- `runtime/cad-2d-skill/src/cad_skill_core.documents.models`
- `runtime/cad-2d-skill/src/cad_skill_core.documents.semantic_parser`
- `runtime/cad-2d-skill/src/cad_skill_core.documents.spec_compiler`
- `runtime/cad-2d-skill/src/cad_skill_core.drawing_time_cli`
- `runtime/cad-2d-skill/src/cad_skill_core.drawing_time_io`
- `runtime/cad-2d-skill/src/cad_skill_core.electrical`
- `runtime/cad-2d-skill/src/cad_skill_core.electrical.diagram_engine`
- `runtime/cad-2d-skill/src/cad_skill_core.electrical.short_circuit_and_secondary`
- `runtime/cad-2d-skill/src/cad_skill_core.electrical.sld`
- `runtime/cad-2d-skill/src/cad_skill_core.environment`
- `runtime/cad-2d-skill/src/cad_skill_core.environmental`
- `runtime/cad-2d-skill/src/cad_skill_core.environmental.workflows`
- `runtime/cad-2d-skill/src/cad_skill_core.environmental.wwtp_drawings`
- `runtime/cad-2d-skill/src/cad_skill_core.environmental.wwtp_yard_and_storm`
- `runtime/cad-2d-skill/src/cad_skill_core.fonts`
- `runtime/cad-2d-skill/src/cad_skill_core.fonts.dxf_text`
- `runtime/cad-2d-skill/src/cad_skill_core.fonts.inventory`
- `runtime/cad-2d-skill/src/cad_skill_core.fonts.metrics`
- `runtime/cad-2d-skill/src/cad_skill_core.fonts.models`
- `runtime/cad-2d-skill/src/cad_skill_core.fonts.pdf_unifont`
- `runtime/cad-2d-skill/src/cad_skill_core.fonts.policy`
- `runtime/cad-2d-skill/src/cad_skill_core.fonts.resolve`
- `runtime/cad-2d-skill/src/cad_skill_core.fonts.style_map`
- `runtime/cad-2d-skill/src/cad_skill_core.geometry`
- `runtime/cad-2d-skill/src/cad_skill_core.geometry.contours`
- `runtime/cad-2d-skill/src/cad_skill_core.geometry.dxf_writer`
- `runtime/cad-2d-skill/src/cad_skill_core.geometry.entities`
- `runtime/cad-2d-skill/src/cad_skill_core.geometry.feature_graph`
- `runtime/cad-2d-skill/src/cad_skill_core.geometry.parametric`
- `runtime/cad-2d-skill/src/cad_skill_core.geometry.shaft_binding`
- `runtime/cad-2d-skill/src/cad_skill_core.hvac`
- `runtime/cad-2d-skill/src/cad_skill_core.hvac.auditor`
- `runtime/cad-2d-skill/src/cad_skill_core.hvac.drafter`
- `runtime/cad-2d-skill/src/cad_skill_core.hvac.models`
- `runtime/cad-2d-skill/src/cad_skill_core.hvac.symbols`
- `runtime/cad-2d-skill/src/cad_skill_core.hvac.tianzheng_graph`
- `runtime/cad-2d-skill/src/cad_skill_core.hvac.tianzheng_proxy`
- `runtime/cad-2d-skill/src/cad_skill_core.inspection`
- `runtime/cad-2d-skill/src/cad_skill_core.inspection.brep_dfm`
- `runtime/cad-2d-skill/src/cad_skill_core.inspection.checks`
- `runtime/cad-2d-skill/src/cad_skill_core.inspection.dimension_evidence`
- `runtime/cad-2d-skill/src/cad_skill_core.inspection.drawing_quality`
- `runtime/cad-2d-skill/src/cad_skill_core.inspection.duplicate_contours`
- `runtime/cad-2d-skill/src/cad_skill_core.inspection.models`
- `runtime/cad-2d-skill/src/cad_skill_core.inspection.project_editability`
- `runtime/cad-2d-skill/src/cad_skill_core.inspection.repair`
- `runtime/cad-2d-skill/src/cad_skill_core.inspection.rubric_scorer`
- `runtime/cad-2d-skill/src/cad_skill_core.inspection.sheet_labels`
- `runtime/cad-2d-skill/src/cad_skill_core.inspection.tolerance_and_dfm`
- `runtime/cad-2d-skill/src/cad_skill_core.inspection.visual_gate`
- `runtime/cad-2d-skill/src/cad_skill_core.inspection.xref_preview`
- `runtime/cad-2d-skill/src/cad_skill_core.layout`
- `runtime/cad-2d-skill/src/cad_skill_core.layout.annotations`
- `runtime/cad-2d-skill/src/cad_skill_core.layout.constraint_solver`
- `runtime/cad-2d-skill/src/cad_skill_core.layout.material_binding`
- `runtime/cad-2d-skill/src/cad_skill_core.layout.models`
- `runtime/cad-2d-skill/src/cad_skill_core.layout.plan`
- `runtime/cad-2d-skill/src/cad_skill_core.mcp`
- `runtime/cad-2d-skill/src/cad_skill_core.mcp.cad_scene`
- `runtime/cad-2d-skill/src/cad_skill_core.mcp.industry_adapters`
- `runtime/cad-2d-skill/src/cad_skill_core.mcp.inventory_query`
- `runtime/cad-2d-skill/src/cad_skill_core.mcp.mcp_app_ui`
- `runtime/cad-2d-skill/src/cad_skill_core.mcp.protocol`
- `runtime/cad-2d-skill/src/cad_skill_core.mcp.schema_parity`
- `runtime/cad-2d-skill/src/cad_skill_core.mcp.security`
- `runtime/cad-2d-skill/src/cad_skill_core.mcp.stdio_server`
- `runtime/cad-2d-skill/src/cad_skill_core.mcp.studio_ui`
- `runtime/cad-2d-skill/src/cad_skill_core.mcp.task_queue`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d._projection_output`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.adapters`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.assembly_mates`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.brep_kernel`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_assembly`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_auxiliary`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_ball_trims`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_boundaries`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_cgr`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_cgr_edges`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_cgr_screen`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_cgr_surfaces`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_cylinder_mesh`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_fill_cgm`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_fill_export`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_fill_rectangle`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_fill_sketch`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_identity_display`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_input`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_intersections`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_mixed`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_offsets`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_options`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_pair`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_part_probe`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_periodic`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_placement`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_product`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_recovery`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_review`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_revolution`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_rolling_ball`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_ruled`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_spherical`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_step_writer`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_stl`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_surface`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_topology`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_trim_accuracy`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.catia_trim_mesh`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.compiler3d`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.exporters`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.fixture_change_engine`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.hlr_projector`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.mesh_kernel`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.models`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.pipeline3d`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.projected_assembly`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.projected_circles`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.projected_dimensions`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.projected_extrema`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.projected_shaft`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.projected_visibility`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.projection`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.step_brep`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.step_hlr`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.step_integrity`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.step_xcaf`
- `runtime/cad-2d-skill/src/cad_skill_core.modeling3d.verify`
- `runtime/cad-2d-skill/src/cad_skill_core.native_regression`
- `runtime/cad-2d-skill/src/cad_skill_core.pipeline`
- `runtime/cad-2d-skill/src/cad_skill_core.process`
- `runtime/cad-2d-skill/src/cad_skill_core.process.checks`
- `runtime/cad-2d-skill/src/cad_skill_core.process.journal`
- `runtime/cad-2d-skill/src/cad_skill_core.process.netlist`
- `runtime/cad-2d-skill/src/cad_skill_core.process.progress`
- `runtime/cad-2d-skill/src/cad_skill_core.process.snapshots`
- `runtime/cad-2d-skill/src/cad_skill_core.rendering`
- `runtime/cad-2d-skill/src/cad_skill_core.rendering.deterministic_hatch`
- `runtime/cad-2d-skill/src/cad_skill_core.rendering.glyph_paths`
- `runtime/cad-2d-skill/src/cad_skill_core.rendering.pdf_font_cache`
- `runtime/cad-2d-skill/src/cad_skill_core.rendering.preview`
- `runtime/cad-2d-skill/src/cad_skill_core.revision`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.annotations`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.constraints`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.diff_review_pdf`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.drawing_set`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.edits`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.grip_edit`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.intent_compiler`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.ir_engine`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.ledger`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.legacy_scope`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.local_review`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.nl_revise`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.operations`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.preview`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.redline_pdf`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.reference`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.review_curves`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.scope_learning`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.segments`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.transaction`
- `runtime/cad-2d-skill/src/cad_skill_core.revision.workflow`
- `runtime/cad-2d-skill/src/cad_skill_core.schema`
- `runtime/cad-2d-skill/src/cad_skill_core.schema.io`
- `runtime/cad-2d-skill/src/cad_skill_core.schema.models`
- `runtime/cad-2d-skill/src/cad_skill_core.standards`
- `runtime/cad-2d-skill/src/cad_skill_core.standards._sheet_measurements`
- `runtime/cad-2d-skill/src/cad_skill_core.standards.enterprise_pack`
- `runtime/cad-2d-skill/src/cad_skill_core.standards.preference_memory`
- `runtime/cad-2d-skill/src/cad_skill_core.standards.profile`
- `runtime/cad-2d-skill/src/cad_skill_core.standards.sample_learner`
- `runtime/cad-2d-skill/src/cad_skill_core.standards.template_learner`
- `runtime/cad-2d-skill/src/cad_skill_core.task`
- `runtime/cad-2d-skill/src/cad_skill_core.web_assets.docs_bundle.examples.circular-dimensions.make_demo`
- `runtime/cad-2d-skill/src/cad_skill_core.web_assets.docs_bundle.examples.comment-ledger.make_demo`
- `runtime/cad-2d-skill/src/cad_skill_core.web_assets.docs_bundle.examples.public-regressions.build_and_verify_cases`
- `runtime/cad-2d-skill/src/cad_skill_core.web_assets.docs_bundle.examples.revision-tools.make_example`
- `runtime/cad-2d-skill/src/cad_skill_core.web_assets.scripts_bundle.audit_sld`
- `runtime/cad-2d-skill/src/cad_skill_core.web_assets.scripts_bundle.generate_pavement_cad_ezdxf`
- `runtime/cad-2d-skill/src/cad_skill_core.web_assets.scripts_bundle.make_main_sld`

### 文档与资源

- `.github/repo-metadata.json`
- `cases/hvac-comprehensive-building/`
- `companion-skills/cad-2d-geometry/`
- `companion-skills/cad-2d-planner/`
- `companion-skills/cad-civil-bridge-road/`
- `companion-skills/cad-electrical-sld/`
- `companion-skills/cad-environmental-water/`
- `companion-skills/cad-font-annotation/`
- `companion-skills/cad-gb-standard/`
- `companion-skills/cad-hvac-heating/`
- `docs/cad-quality-implementation-20261217.md`
- `docs/index.html`
- `docs/introduction-redesign-plan.md`
- `docs/superpowers/`
- `examples/bridge_3x30m_spec.json`
- `examples/circular-dimensions/`
- `examples/comment-ledger/`
- `examples/drawing-quality.json`
- `examples/electrical_sld_spec.json`
- `examples/pavement_structure_spec.json`
- `examples/project-editability.json`
- `examples/project_brief.md`
- `examples/wwtp_hydraulic_spec.json`
- `examples/wwtp_yard_spec.json`
- `references/autocad-freecad.md`
- `references/catia-v5-and-step.md`
- `references/circular-and-dimension-link.md`
- `references/civil-bridge-engineering.md`
- `references/command-examples.md`
- `references/comment-ledger.md`
- `references/drawing-set.md`
- `references/edit-operations.md`
- `references/electrical-main-sld.md`
- `references/font-verification-schema.md`
- `references/hvac-heating-cad.md`
- `references/learning-and-preferences.md`
- `references/local-cad-environment.md`
- `references/mechanical-revision-design.md`
- `references/pavement-structure-cad.md`
- `references/preview-tools.md`
- `references/public-benchmark-evidence.md`
- `references/reference-comparison.md`
- `references/review-and-environment.md`
- `references/solidworks-mcp.md`
- `scripts/audit_sld.py`
- `scripts/build_flange_redline.py`
- `scripts/build_showcase_media.py`
- `scripts/generate_pavement_cad.py`
- `scripts/generate_pavement_cad_ezdxf.py`
- `scripts/generate_wwtp_elevation.py`
- `scripts/make_main_sld.py`
- `scripts/run_bridge_suite.py`

## 后续裁剪前提

1. 出现 3–5 个付费客户或明确复制/绕过交付信号（见行动清单 2.3）；
2. 以本表为基础逐项复核 PENDING 模块的函数级依赖；
3. 删除后跑完整回归测试与 `tests/smoke_test.py`，确认 3 条能力链全部通过；
4. 保留 `LICENSE` 与 `THIRD_PARTY_NOTICES.md` 不动。
