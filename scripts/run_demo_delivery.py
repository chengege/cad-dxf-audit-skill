"""Week-1 verifiable delivery demo for 图核 / DraftGuard.

Synthetic mounting plate DXF (4 holes + centered rectangular window).
Change horizontal hole pitch 120 -> 130, then run:
  1. .cad-checkpoints create + rollback verification
  2. audit_legacy_dxf
  3. compare_untouched (zero collateral edits)

Read-only with respect to existing source files. Outputs to examples/demo-delivery/.

Usage: PYTHONPATH="runtime/cad-2d-skill/src" .venv/Scripts/python.exe scripts/run_demo_delivery.py
"""

from __future__ import annotations

import hashlib
import json
import shutil
from pathlib import Path

import ezdxf

from cad_skill_core.inspection.legacy_audit import audit_legacy_dxf
from cad_skill_core.revision.checkpoints import create_dxf_checkpoint, rollback_dxf_checkpoint
from cad_skill_core.revision.common import compare_untouched, sha256_file, snapshot_layout

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "examples" / "demo-delivery"
STORE = OUT / ".cad-checkpoints"
PITCH_BEFORE = 120.0
PITCH_AFTER = 130.0
HOLE_R = 8.0
LEFT_X = 40.0
LOWER_Y = 25.0
UPPER_Y = 75.0


def sha256_bytes(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build_plate(path: Path, pitch: float) -> dict[str, object]:
    doc = ezdxf.new("R2010", setup=True)
    doc.header["$INSUNITS"] = 4  # mm
    doc.layers.add("OUTLINE", color=7)
    doc.layers.add("HOLES", color=1)
    doc.layers.add("WINDOW", color=3)
    msp = doc.modelspace()

    plate = msp.add_lwpolyline(
        [(0, 0), (200, 0), (200, 100), (0, 100)],
        close=True, dxfattribs={"layer": "OUTLINE"},
    )
    win = msp.add_lwpolyline(
        [(80, 35), (120, 35), (120, 65), (80, 65)],
        close=True, dxfattribs={"layer": "WINDOW"},
    )
    right_x = LEFT_X + pitch
    holes = {}
    for name, x, y in [
        ("hole_L_lower", LEFT_X, LOWER_Y),
        ("hole_L_upper", LEFT_X, UPPER_Y),
        ("hole_R_lower", right_x, LOWER_Y),
        ("hole_R_upper", right_x, UPPER_Y),
    ]:
        holes[name] = msp.add_circle((x, y), HOLE_R, dxfattribs={"layer": "HOLES"})

    path.parent.mkdir(parents=True, exist_ok=True)
    doc.saveas(path)
    return {
        "plate_handle": plate.dxf.handle,
        "window_handle": win.dxf.handle,
        "holes": {k: v.dxf.handle for k, v in holes.items()},
    }


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    src = OUT / "input_plate.dxf"
    revised = OUT / "revised_plate.dxf"
    rollback_probe = OUT / "rollback_probe.dxf"

    handles = build_plate(src, PITCH_BEFORE)
    src_sha = sha256_file(src)

    # Chain 3: checkpoint before edit
    cp = create_dxf_checkpoint(
        src, STORE, label="before pitch 120->130", operation="demo_revision"
    )
    cp_id = cp["checkpoint_id"]

    # One scoped edit: move the two right-hand holes from x=160 to x=170
    allowed = {handles["holes"]["hole_R_lower"], handles["holes"]["hole_R_upper"]}
    before_snap = snapshot_layout(ezdxf.readfile(src).modelspace())
    doc = ezdxf.readfile(src)
    doc.entitydb.get(handles["holes"]["hole_R_lower"]).dxf.center = (LEFT_X + PITCH_AFTER, LOWER_Y)
    doc.entitydb.get(handles["holes"]["hole_R_upper"]).dxf.center = (LEFT_X + PITCH_AFTER, UPPER_Y)
    doc.saveas(revised)
    after_snap = snapshot_layout(ezdxf.readfile(revised).modelspace())

    # Chain 2: compare_untouched
    unexpected = compare_untouched(before_snap, after_snap, allowed, tolerance=1e-6)

    # Chain 1: audit_legacy_dxf on the revised file
    audit = audit_legacy_dxf(revised)
    audit_dict = audit.to_dict()

    # Chain 3 rollback verification on a throwaway copy (does not touch src/revised)
    shutil.copyfile(revised, rollback_probe)
    rb = rollback_dxf_checkpoint(STORE, cp_id, target_dxf_path=rollback_probe)
    rollback_sha = sha256_file(rollback_probe)
    rollback_ok = rollback_sha == src_sha

    report = {
        "brand": "图核 / DraftGuard (cad-dxf-audit-skill)",
        "slogan": "改一处，核全图",
        "change": {
            "feature": "横向孔距 horizontal hole pitch",
            "before_mm": PITCH_BEFORE,
            "after_mm": PITCH_AFTER,
            "allowed_handles": sorted(allowed),
            "untouched_features": 4,
        },
        "files": {
            "input": str(src.relative_to(ROOT)).replace("\\", "/"),
            "revised": str(revised.relative_to(ROOT)).replace("\\", "/"),
            "input_sha256": src_sha,
            "revised_sha256": sha256_file(revised),
        },
        "checkpoint": {
            "checkpoint_id": cp_id,
            "rollback_target": str(rollback_probe.relative_to(ROOT)).replace("\\", "/"),
            "rollback_sha256": rollback_sha,
            "rollback_matches_input": rollback_ok,
            "operation": rb.get("operation"),
        },
        "compare_untouched": {
            "unexpected_changes": unexpected,
            "passed": len(unexpected) == 0,
        },
        "audit_legacy_dxf": {
            "status": audit_dict["status"],
            "grade": audit_dict["grade"],
            "health_score": audit_dict["health_score"],
            "entity_count": audit_dict["entity_count"],
            "summary": audit_dict["summary"],
            "issue_count": len(audit_dict["issues"]),
            "issues": audit_dict["issues"],
        },
    }
    (OUT / "delivery_report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (OUT / "audit_report.json").write_text(
        json.dumps(audit_dict, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (OUT / "rollback_probe.dxf").unlink(missing_ok=True)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
