"""Week-2 defect sample (negative case) for 图核 / DraftGuard.

Build a synthetic mounting-plate DXF with three deliberately injected legacy
defects, then run:
  1. audit_legacy_dxf (before) -> detect TAMPERED_DIMENSION_TEXT,
     DUPLICATE_OVERLAPPING_ENTITY, OPEN_CONTOUR_GAP
  2. clean_legacy_dxf -> deterministic cleanup of auto-fixable issues
  3. audit_legacy_dxf (after) -> verify remaining issues require human confirmation

Usage: PYTHONPATH="runtime/cad-2d-skill/src" .venv/Scripts/python.exe scripts/run_defect_sample.py
"""

from __future__ import annotations

import json
from pathlib import Path

import ezdxf

from cad_skill_core.inspection.legacy_audit import audit_legacy_dxf, clean_legacy_dxf

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "examples" / "defect-sample"

LEFT_X = 40.0
PITCH = 120.0
RIGHT_X = LEFT_X + PITCH
LOWER_Y = 25.0
UPPER_Y = 75.0
HOLE_R = 8.0
FAKE_DIM_TEXT = "130"
GAP_MM = 0.4


def build_defective_plate(path: Path) -> dict[str, object]:
    doc = ezdxf.new("R2010", setup=True)
    doc.header["$INSUNITS"] = 4  # mm
    doc.layers.add("OUTLINE", color=7)
    doc.layers.add("HOLES", color=1)
    doc.layers.add("WINDOW", color=3)
    doc.layers.add("DIMS", color=5)
    msp = doc.modelspace()

    plate = msp.add_lwpolyline(
        [(0, 0), (200, 0), (200, 100), (0, 100)],
        close=True, dxfattribs={"layer": "OUTLINE"},
    )

    # Defect 1: two exactly overlapping LINE entities on the bottom edge (duplicate line).
    dup_first = msp.add_line((0, 0), (200, 0), dxfattribs={"layer": "OUTLINE"})
    dup_second = msp.add_line((0, 0), (200, 0), dxfattribs={"layer": "OUTLINE"})

    # Defect 2: unclosed window contour with a 0.4 mm micro-gap (CAM/laser blocking).
    win = msp.add_lwpolyline(
        [(80, 35), (120, 35), (120, 65), (80, 65), (80, 35 - GAP_MM)],
        close=False, dxfattribs={"layer": "WINDOW"},
    )

    for x, y in [
        (LEFT_X, LOWER_Y), (LEFT_X, UPPER_Y),
        (RIGHT_X, LOWER_Y), (RIGHT_X, UPPER_Y),
    ]:
        msp.add_circle((x, y), HOLE_R, dxfattribs={"layer": "HOLES"})

    # Defect 3: dimension geometry measures 120 mm but text was manually overridden to 130.
    dim = msp.add_linear_dim(
        base=(100, 12),
        p1=(LEFT_X, LOWER_Y),
        p2=(RIGHT_X, LOWER_Y),
        text=FAKE_DIM_TEXT,
        dxfattribs={"layer": "DIMS"},
    )
    dim.render()

    path.parent.mkdir(parents=True, exist_ok=True)
    doc.saveas(path)
    return {
        "plate_handle": plate.dxf.handle,
        "duplicate_handles": [dup_first.dxf.handle, dup_second.dxf.handle],
        "micro_gap_window_handle": win.dxf.handle,
        "tampered_dim_handle": dim.dimension.dxf.handle,
    }


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    src = OUT / "defective_plate.dxf"
    cleaned = OUT / "cleaned_plate.dxf"

    handles = build_defective_plate(src)
    before = audit_legacy_dxf(src).to_dict()
    cleanup = clean_legacy_dxf(src, cleaned, close_micro_gaps_tol=0.8)
    after = audit_legacy_dxf(cleaned).to_dict()

    def codes(report: dict) -> dict[str, int]:
        out: dict[str, int] = {}
        for issue in report.get("issues", []):
            code = issue.get("code", "UNKNOWN")
            out[code] = out.get(code, 0) + 1
        return out

    before_codes = codes(before)
    after_codes = codes(after)
    report = {
        "brand": "图核 / DraftGuard (cad-dxf-audit-skill)",
        "slogan": "改一处，核全图",
        "case": "反例：外发前带隐蔽缺陷的合成安装板 DXF",
        "injected_defects": [
            {"type": "重复线", "code": "DUPLICATE_OVERLAPPING_ENTITY", "handles": handles["duplicate_handles"]},
            {"type": "假尺寸（显示 130 / 几何 120 mm）", "code": "TAMPERED_DIMENSION_TEXT", "handle": handles["tampered_dim_handle"]},
            {"type": "CAM 微间隙 0.4 mm", "code": "OPEN_CONTOUR_GAP", "handle": handles["micro_gap_window_handle"]},
        ],
        "files": {
            "defective": str(src.relative_to(ROOT)).replace("\\", "/"),
            "cleaned": str(cleaned.relative_to(ROOT)).replace("\\", "/"),
        },
        "before_audit": {
            "status": before["status"],
            "grade": before["grade"],
            "health_score": before["health_score"],
            "entity_count": before["entity_count"],
            "summary": before["summary"],
            "issue_codes": before_codes,
            "issues": before["issues"],
        },
        "deterministic_cleanup": {
            "removed_duplicate_handles": cleanup.get("removed_duplicate_handles", []),
            "snapped_gap_handles": cleanup.get("snapped_gap_handles", []),
            "removed_degenerate_handles": cleanup.get("removed_degenerate_handles", []),
        },
        "after_audit": {
            "status": after["status"],
            "grade": after["grade"],
            "health_score": after["health_score"],
            "issue_codes": after_codes,
            "issues": after["issues"],
        },
        "interpretation": "重复线与微间隙由 clean_legacy_dxf 确定性修复；篡改尺寸涉及设计意图，不自动改写，需人工确认。",
    }
    (OUT / "audit_report.json").write_text(
        json.dumps(before, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (OUT / "defect_report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
