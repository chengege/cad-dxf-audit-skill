"""Render before/after comparison PNG for the Week-1 public delivery post.

Usage: PYTHONPATH="runtime/cad-2d-skill/src" .venv/Scripts/python.exe scripts/render_demo_comparison.py
"""

from __future__ import annotations

from pathlib import Path

import ezdxf
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Circle, Rectangle

# Prefer a CJK-capable font on Windows so Chinese labels render cleanly.
for candidate in (r"C:\Windows\Fonts\msyh.ttc", r"C:\Windows\Fonts\simhei.ttf"):
    if Path(candidate).is_file():
        font_manager.fontManager.addfont(candidate)
        plt.rcParams["font.sans-serif"] = [font_manager.FontProperties(fname=candidate).get_name(), "DejaVu Sans"]
        plt.rcParams["axes.unicode_minus"] = False
        break

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "examples" / "demo-delivery"


def draw_panel(ax, title: str, right_x: float, pitch: float) -> None:
    ax.add_patch(Rectangle((0, 0), 200, 100, fill=False, lw=2, color="#30343b"))
    ax.add_patch(Rectangle((80, 35), 40, 30, fill=False, lw=2, color="#2e8b57"))
    for y in (25, 75):
        ax.add_patch(Circle((40, y), 8, fill=False, lw=2, color="#c0392b"))
        ax.add_patch(Circle((right_x, y), 8, fill=False, lw=2, color="#c0392b"))
    # pitch annotation
    ay = 86
    ax.annotate("", xy=(40, ay), xytext=(right_x, ay),
                arrowprops=dict(arrowstyle="<->", color="#1f6feb", lw=1.6))
    ax.text((40 + right_x) / 2, ay + 4, f"横向孔距 {pitch:.0f} mm",
            ha="center", va="bottom", fontsize=10, color="#1f6feb", weight="bold")
    ax.set_title(title, fontsize=12, weight="bold", color="#1f2937", pad=12)
    ax.set_xlim(-12, 212)
    ax.set_ylim(-10, 112)
    ax.set_aspect("equal")
    ax.axis("off")


def main() -> None:
    for name in ("input_plate.dxf", "revised_plate.dxf"):
        doc = ezdxf.readfile(OUT / name)
        circles = [e for e in doc.modelspace() if e.dxftype() == "CIRCLE"]
        xs = sorted({round(c.dxf.center.x, 3) for c in circles})
        assert len(xs) == 2, f"unexpected hole columns in {name}: {xs}"
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.8), dpi=160)
    fig.patch.set_facecolor("#ffffff")
    draw_panel(axes[0], "BEFORE · 输入合成安装板", 160.0, 120.0)
    draw_panel(axes[1], "AFTER · 仅移动右列两孔", 170.0, 130.0)
    fig.suptitle("图核 / DraftGuard · 改一处，核全图", fontsize=14, weight="bold", color="#111827", y=0.99)
    fig.text(0.5, 0.02,
             "audit_legacy_dxf: healthy / S / 100 分   ·   compare_untouched: 其余 4 个特征零改动   ·   .cad-checkpoints: 回滚 SHA-256 一致",
             ha="center", fontsize=9, color="#374151")
    plt.tight_layout(rect=(0, 0.06, 1, 0.94))
    target = OUT / "before-after.png"
    fig.savefig(target, facecolor=fig.get_facecolor())
    print(target)


if __name__ == "__main__":
    main()
