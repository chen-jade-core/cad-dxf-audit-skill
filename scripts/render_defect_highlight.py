"""Render the defect-sample highlight PNG for public posts.

Usage: PYTHONPATH="runtime/cad-2d-skill/src" .venv/Scripts/python.exe scripts/render_defect_highlight.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Circle, Rectangle

for candidate in (r"C:\Windows\Fonts\msyh.ttc", r"C:\Windows\Fonts\simhei.ttf"):
    if Path(candidate).is_file():
        font_manager.fontManager.addfont(candidate)
        plt.rcParams["font.sans-serif"] = [font_manager.FontProperties(fname=candidate).get_name(), "DejaVu Sans"]
        plt.rcParams["axes.unicode_minus"] = False
        break

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "examples" / "defect-sample"


def draw_panel(ax, title: str, *, show_auto_fixable: bool) -> None:
    ax.add_patch(Rectangle((0, 0), 200, 100, fill=False, lw=2, color="#30343b"))
    if show_auto_fixable:
        ax.add_patch(Rectangle((80, 35), 40, 30, fill=False, lw=2, color="#e67e22"))
    else:
        ax.add_patch(Rectangle((80, 35), 40, 30, fill=False, lw=2, color="#2e8b57"))
    for y in (25, 75):
        ax.add_patch(Circle((40, y), 8, fill=False, lw=2, color="#c0392b"))
        ax.add_patch(Circle((160, y), 8, fill=False, lw=2, color="#c0392b"))

    # Dimension line (120 mm geometry, displayed 130 mm)
    ax.annotate("", xy=(40, 12), xytext=(160, 12),
                arrowprops=dict(arrowstyle="<->", color="#d93025", lw=1.8))
    ax.text(100, 15.5, "标注显示 130  /  几何实测 120 mm",
            ha="center", va="bottom", fontsize=9.5, color="#d93025", weight="bold")

    if show_auto_fixable:
        # Duplicate bottom line
        ax.plot([0, 200], [-0.6, -0.6], color="#e67e22", lw=3, alpha=0.85)
        ax.annotate("① 重复线（200 mm 完全重合）", xy=(190, -0.6), xytext=(108, -12),
                    fontsize=9, color="#b45309", ha="center",
                    arrowprops=dict(arrowstyle="->", color="#e67e22", lw=1.3))
        # Micro-gap near (80, 34.6)-(80, 35)
        ax.scatter([80], [34.8], s=90, facecolors="none", edgecolors="#e67e22", linewidths=2)
        ax.annotate("③ CAM 微间隙 0.4 mm", xy=(80, 34.8), xytext=(134, 48),
                    fontsize=9, color="#b45309", ha="left",
                    arrowprops=dict(arrowstyle="->", color="#e67e22", lw=1.3))
        ax.text(100, 86, "② 假尺寸：文字 130 ≠ 几何 120",
                ha="center", fontsize=9.5, color="#d93025", weight="bold")
    else:
        ax.text(100, 86, "仅剩 ② 假尺寸 → 涉及设计意图，不自动改写，需人工确认",
                ha="center", fontsize=9.5, color="#d93025", weight="bold")

    ax.set_title(title, fontsize=12, weight="bold", color="#1f2937", pad=12)
    ax.set_xlim(-12, 212)
    ax.set_ylim(-18, 110)
    ax.set_aspect("equal")
    ax.axis("off")


def main() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 5.0), dpi=160)
    fig.patch.set_facecolor("#ffffff")
    draw_panel(axes[0], "审计前 · 3 处隐蔽缺陷（D / 48.5 分）", show_auto_fixable=True)
    draw_panel(axes[1], "确定性清洗后 · 仅剩假尺寸（B / 78.0 分）", show_auto_fixable=False)
    fig.suptitle("图核 / DraftGuard · 改一处，核全图｜外发前缺陷拦截样例", fontsize=14, weight="bold", color="#111827", y=0.99)
    fig.text(0.5, 0.015,
             "audit_legacy_dxf: TAMPERED_DIMENSION_TEXT · DUPLICATE_OVERLAPPING_ENTITY · OPEN_CONTOUR_GAP   |   自动修 2 项 / 人工确认 1 项",
             ha="center", fontsize=8.8, color="#374151")
    plt.tight_layout(rect=(0, 0.05, 1, 0.94))
    target = OUT / "defect-highlight.png"
    fig.savefig(target, facecolor=fig.get_facecolor())
    print(target)


if __name__ == "__main__":
    main()
