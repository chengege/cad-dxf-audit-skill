"""Static dependency analysis for 图核 / DraftGuard (cad-dxf-audit-skill).

Produces KEEP.md with three buckets: KEEP / PENDING / REMOVABLE.
Read-only: never deletes or modifies source files.

Usage: python scripts/scope_dependency_analysis.py
"""

from __future__ import annotations

import ast
from collections import defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "runtime" / "cad-2d-skill" / "src"
PKG = "cad_skill_core"

# The 3 capability chains promised by SCOPE.md
SEEDS = [
    f"{PKG}.inspection.legacy_audit",          # audit_legacy_dxf / clean_legacy_dxf
    f"{PKG}.revision.common",                  # compare_untouched
    f"{PKG}.revision.checkpoints",             # .cad-checkpoints
    f"{PKG}.inspection.revision_scope",        # compare_untouched based scope check
]

# Shared hubs that contain both scoped and out-of-scope code:
# function-level pruning required, so they are PENDING, not KEEP/REMOVABLE.
HUB_MODULES = {
    f"{PKG}.cli",
    f"{PKG}.mcp.registry",
    f"{PKG}.mcp.sandbox",
    f"{PKG}.mcp.http_app",
    f"{PKG}.mcp.showcase_ui",
    f"{PKG}.inspection.__init__",
    f"{PKG}.inspection.unified_acceptance",
    f"{PKG}.cad_drivers.delivery_evidence",
}

DOMAIN_DIRS = {
    "civil", "hvac", "electrical", "environmental", "modeling3d",
    "benchmark", "autocad", "process",
}


def discover_modules() -> dict[str, Path]:
    modules: dict[str, Path] = {}
    for path in sorted(SRC.rglob("*.py")):
        rel = path.relative_to(SRC).with_suffix("")
        parts = list(rel.parts)
        if parts[-1] == "__init__":
            parts = parts[:-1]
        if parts and parts[0] == PKG:
            modules[".".join(parts)] = path
    return modules


def resolve_target(current: str, node: ast.Import | ast.ImportFrom, known: set[str]) -> set[str]:
    targets: set[str] = set()
    if isinstance(node, ast.Import):
        for alias in node.names:
            name = alias.name
            if name in known:
                targets.add(name)
    else:
        base = node.module or ""
        if node.level:
            pkg_parts = current.split(".")
            # current is a module; its package is all but last part
            up = node.level - 1
            parent = pkg_parts[: len(pkg_parts) - 1 - up] if up else pkg_parts[:-1]
            base = ".".join([*parent, *([base] if base else [])])
        if base in known:
            targets.add(base)
        for alias in node.names:
            candidate = f"{base}.{alias.name}" if base else alias.name
            if candidate in known:
                targets.add(candidate)
    return targets


def build_graph(modules: dict[str, Path]) -> tuple[dict[str, set[str]], dict[str, set[str]]]:
    known = set(modules)
    deps: dict[str, set[str]] = defaultdict(set)
    dynamic: dict[str, set[str]] = defaultdict(set)
    for mod, path in modules.items():
        try:
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        except (SyntaxError, UnicodeDecodeError):
            continue
        for node in ast.walk(tree):
            if isinstance(node, (ast.Import, ast.ImportFrom)):
                deps[mod].update(resolve_target(mod, node, known))
            elif isinstance(node, ast.Call):
                fn = node.func
                if isinstance(fn, ast.Attribute) and fn.attr == "import_module" and node.args:
                    arg = node.args[0]
                    if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                        if arg.value in known:
                            dynamic[mod].add(arg.value)
    return deps, dynamic


def classify(modules: dict[str, Path], deps: dict[str, set[str]], dynamic: dict[str, set[str]]):
    forward: dict[str, set[str]] = defaultdict(set)
    for mod, targets in deps.items():
        for target in targets:
            forward[target].add(mod)

    # KEEP: transitive forward dependency closure of the 3 chains
    keep: set[str] = set()
    queue = deque(SEEDS)
    while queue:
        mod = queue.popleft()
        if mod in keep or mod not in modules:
            continue
        keep.add(mod)
        queue.extend(deps.get(mod, set()))

    pending: set[str] = set()
    # Shared hub modules require function-level pruning before removal
    pending.update(m for m in HUB_MODULES if m in modules and m not in keep)
    # Dynamic import targets referenced by KEEP modules
    for mod in keep:
        pending.update(m for m in dynamic.get(mod, set()) if m not in keep)
    # __init__.py of any package containing KEEP modules
    for mod in list(keep):
        parts = mod.split(".")
        for i in range(1, len(parts)):
            init = ".".join(parts[:i] + ["__init__"])
            if init in modules and init not in keep:
                pending.add(init)

    removable = set(modules) - keep - pending
    return keep, pending, removable, forward


def artifact_buckets() -> tuple[list[str], list[str], list[str]]:
    keep_art = [
        "LICENSE", "THIRD_PARTY_NOTICES.md", "README.md", "README_ZH.md",
        "UPSTREAM_README.md", "UPSTREAM_README_ZH.md", "BASELINE.md",
        "SKILL.md", "SCOPE.md", "KEEP.md", "pyproject.toml", "setup.py",
        "examples/demo-delivery/",
        "requirements.txt", "MANIFEST.in", ".gitattributes", ".gitignore",
        "agents/openai.yaml", "tests/smoke_test.py",
    ]
    pending_art = [
        "companion-skills/cad-revision-and-acceptance/",
        "references/revision-tools.md",
        "references/revision-tools-api.md",
        "references/drawing-comparison-and-edits.md",
        "references/unified-acceptance-and-delivery.md",
        "references/mcp-server-guide.md",
        "examples/revision-tools/",
        "examples/public-regressions/",
        "scripts/sync_agent_skills.py",
    ]
    removable_art = [
        "companion-skills/cad-2d-planner/",
        "companion-skills/cad-2d-geometry/",
        "companion-skills/cad-gb-standard/",
        "companion-skills/cad-font-annotation/",
        "companion-skills/cad-civil-bridge-road/",
        "companion-skills/cad-hvac-heating/",
        "companion-skills/cad-electrical-sld/",
        "companion-skills/cad-environmental-water/",
        "cases/hvac-comprehensive-building/",
        "docs/cad-quality-implementation-20261217.md",
        "docs/introduction-redesign-plan.md",
        "docs/superpowers/",
        "docs/index.html",
        "references/civil-bridge-engineering.md",
        "references/pavement-structure-cad.md",
        "references/hvac-heating-cad.md",
        "references/electrical-main-sld.md",
        "references/catia-v5-and-step.md",
        "references/solidworks-mcp.md",
        "references/autocad-freecad.md",
        "references/local-cad-environment.md",
        "references/font-verification-schema.md",
        "references/command-examples.md",
        "references/drawing-set.md",
        "references/edit-operations.md",
        "references/mechanical-revision-design.md",
        "references/circular-and-dimension-link.md",
        "references/comment-ledger.md",
        "references/learning-and-preferences.md",
        "references/preview-tools.md",
        "references/public-benchmark-evidence.md",
        "references/reference-comparison.md",
        "references/review-and-environment.md",
        "examples/bridge_3x30m_spec.json",
        "examples/electrical_sld_spec.json",
        "examples/pavement_structure_spec.json",
        "examples/wwtp_hydraulic_spec.json",
        "examples/wwtp_yard_spec.json",
        "examples/circular-dimensions/",
        "examples/comment-ledger/",
        "examples/drawing-quality.json",
        "examples/project-editability.json",
        "examples/project_brief.md",
        "scripts/audit_sld.py",
        "scripts/build_flange_redline.py",
        "scripts/build_showcase_media.py",
        "scripts/generate_pavement_cad.py",
        "scripts/generate_pavement_cad_ezdxf.py",
        "scripts/generate_wwtp_elevation.py",
        "scripts/make_main_sld.py",
        "scripts/run_bridge_suite.py",
        ".github/repo-metadata.json",
    ]
    return keep_art, pending_art, removable_art


def md_table(items: list[str], root: str = "") -> str:
    if not items:
        return "_（无）_\n"
    return "\n".join(f"- `{root}{item}`" for item in sorted(items)) + "\n"


def main() -> None:
    modules = discover_modules()
    deps, dynamic = build_graph(modules)
    keep, pending, removable, _ = classify(modules, deps, dynamic)
    keep_art, pending_art, removable_art = artifact_buckets()

    lines = [
        "# KEEP.md — 依赖分析与源码裁剪依据",
        "",
        "**图核 / DraftGuard (`cad-dxf-audit-skill`)** · 由 `scripts/scope_dependency_analysis.py` 自动生成。",
        "",
        "> 本文件只是**分类标记**，不是删除清单。本阶段不做任何源码删除；源码裁剪留到出现付费客户后，依据本表逐项确认并跑回归测试。",
        "",
        "## 分析方法",
        "",
        "- 以 `SCOPE.md` 的 3 条能力链为种子，对 `runtime/cad-2d-skill/src` 下全部 Python 模块做 AST 静态导入分析（含相对导入、包内导入与 `import_module` 字面量）。",
        "- **保留（KEEP）**：种子模块及其正向依赖闭包。",
        "- **待定（PENDING）**：共享枢纽模块（CLI/MCP 注册表/沙箱/统一验收等，含范围内与范围外混写代码，需函数级拆分）、KEEP 模块的动态导入目标、以及含 KEEP 模块的包 `__init__.py`。",
        "- **可移除（REMOVABLE）**：不在上述两类中、且属于宽场景或无关能力的实现与文档。",
        "",
        "_注：静态闭包是保守上界，可能包含仅在 DWG/桌面 CAD 分支触发、DXF-only 路径不会调用的辅助模块；最终裁剪必须结合回归测试确认，不在本阶段删除。_",
        "",
        "## 种子模块（3 条能力链）",
        "",
    ]
    lines.append(md_table(SEEDS))
    lines += [
        "## 统计",
        "",
        "| 类别 | Python 模块数 | 文档/资源条目数 |",
        "| --- | ---: | ---: |",
        f"| 保留 KEEP | {len(keep)} | {len(keep_art)} |",
        f"| 待定 PENDING | {len(pending)} | {len(pending_art)} |",
        f"| 可移除 REMOVABLE | {len(removable)} | {len(removable_art)} |",
        f"| **合计** | **{len(modules)}** | — |",
        "",
        "## 一、保留（KEEP）",
        "",
        "### Python 模块",
        "",
        md_table(sorted(keep), "runtime/cad-2d-skill/src/"),
        "### 文档与资源",
        "",
        md_table(keep_art),
        "## 二、待定（PENDING）",
        "",
        "_shared hub：需函数级裁剪，不能直接整文件删除。_",
        "",
        "### Python 模块",
        "",
        md_table(sorted(pending), "runtime/cad-2d-skill/src/"),
        "### 文档与资源",
        "",
        md_table(pending_art),
        "## 三、可移除（REMOVABLE）",
        "",
        "_仅作为后续裁剪候选；本阶段未删除任何文件。_",
        "",
        "### Python 模块",
        "",
        md_table(sorted(removable), "runtime/cad-2d-skill/src/"),
        "### 文档与资源",
        "",
        md_table(removable_art),
        "## 后续裁剪前提",
        "",
        "1. 出现 3–5 个付费客户或明确复制/绕过交付信号（见行动清单 2.3）；",
        "2. 以本表为基础逐项复核 PENDING 模块的函数级依赖；",
        "3. 删除后跑完整回归测试与 `tests/smoke_test.py`，确认 3 条能力链全部通过；",
        "4. 保留 `LICENSE` 与 `THIRD_PARTY_NOTICES.md` 不动。",
        "",
    ]
    (ROOT / "KEEP.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"modules={len(modules)} keep={len(keep)} pending={len(pending)} removable={len(removable)}")
    print(f"artifacts keep={len(keep_art)} pending={len(pending_art)} removable={len(removable_art)}")
    print(f"wrote {ROOT / 'KEEP.md'}")


if __name__ == "__main__":
    main()
