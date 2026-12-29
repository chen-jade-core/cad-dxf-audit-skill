"""Render polished marketing visuals for 图核 / DraftGuard.

Outputs:
  - examples/demo-delivery/before-after.png
  - examples/defect-sample/defect-highlight.png
  - examples/marketing/xianyu-hero.png

Usage: PYTHONPATH="runtime/cad-2d-skill/src" .venv/Scripts/python.exe scripts/render_marketing_visuals.py
"""

from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

for candidate in (r"C:\Windows\Fonts\msyh.ttc", r"C:\Windows\Fonts\simhei.ttf"):
    if Path(candidate).is_file():
        font_manager.fontManager.addfont(candidate)
        plt.rcParams["font.sans-serif"] = [font_manager.FontProperties(fname=candidate).get_name(), "DejaVu Sans"]
        plt.rcParams["axes.unicode_minus"] = False
        break

ROOT = Path(__file__).resolve().parents[1]

NAVY = "#0f172a"
INK = "#1e293b"
MUTED = "#64748b"
BLUE = "#2563eb"
BLUE_SOFT = "#dbeafe"
GREEN = "#16a34a"
RED = "#dc2626"
AMBER = "#d97706"
AMBER_SOFT = "#fef3c7"
BG = "#f3f6fb"
CARD = "#ffffff"
BORDER = "#dce4f0"

FONT_BOLD = "bold"


def header(fig, title: str, subtitle: str) -> None:
    fig.patches.append(Rectangle((0, 0.895), 1, 0.105, transform=fig.transFigure,
                                 facecolor=NAVY, edgecolor="none", zorder=1))
    fig.patches.append(Rectangle((0, 0.888), 1, 0.007, transform=fig.transFigure,
                                 facecolor=BLUE, edgecolor="none", zorder=2))
    fig.text(0.038, 0.947, title, color="#ffffff", fontsize=14.5, weight=FONT_BOLD,
             va="center", ha="left", zorder=3)
    fig.text(0.962, 0.947, subtitle, color="#cbd5e1", fontsize=10.5,
             va="center", ha="right", zorder=3)


def footer(fig, text: str) -> None:
    fig.patches.append(Rectangle((0.038, 0.085), 0.924, 0.0015, transform=fig.transFigure,
                                 facecolor=BORDER, edgecolor="none", zorder=1))
    fig.text(0.5, 0.045, text, color=MUTED, fontsize=8.6, ha="center", va="center")


def card(fig, x0: float, y0: float, w: float, h: float) -> None:
    fig.patches.append(FancyBboxPatch((x0, y0), w, h,
                                      boxstyle="round,pad=0.004,rounding_size=0.012",
                                      transform=fig.transFigure, facecolor=CARD,
                                      edgecolor=BORDER, linewidth=1.1, zorder=1))


def pill(fig, x: float, y: float, text: str, fg: str, bg: str, fontsize: float = 8.6) -> None:
    w = 0.012 + len(text) * fontsize * 0.00105
    fig.patches.append(FancyBboxPatch((x, y), w, 0.032,
                                      boxstyle="round,pad=0.002,rounding_size=0.010",
                                      transform=fig.transFigure, facecolor=bg,
                                      edgecolor="none", zorder=2))
    fig.text(x + w / 2, y + 0.016, text, color=fg, fontsize=fontsize, weight=FONT_BOLD,
             ha="center", va="center", zorder=3)
    return w


def panel_title(fig, x: float, title: str, badge: str | None = None,
                badge_fg: str = BLUE, badge_bg: str = BLUE_SOFT) -> None:
    fig.text(x, 0.845, title, color=INK, fontsize=11, weight=FONT_BOLD,
             ha="left", va="center", zorder=3)
    if badge:
        pill(fig, x + 0.37, 0.829, badge, badge_fg, badge_bg, 8.0)


def setup_plate_ax(ax) -> None:
    ax.set_zorder(5)
    ax.patch.set_visible(False)
    ax.set_xlim(-16, 216)
    ax.set_ylim(-19, 112)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 200, 100, fill=False, lw=2.2, color=INK, zorder=2))


def draw_holes(ax, right_x: float, highlight: bool = False) -> None:
    for y in (25, 75):
        ax.add_patch(Circle((40, y), 8, fill=False, lw=2.1, color=RED, zorder=3))
        ax.add_patch(Circle((right_x, y), 8, fill=False, lw=2.1,
                            color=BLUE if highlight else RED, zorder=3))
        if highlight:
            ax.add_patch(Circle((right_x, y), 11.5, fill=False, lw=1.3, ls="--",
                                color=BLUE, alpha=0.85, zorder=2))


def draw_dim(ax, right_x: float, label: str, color: str = BLUE, y: float = 12) -> None:
    ax.annotate("", xy=(40, y), xytext=(right_x, y),
                arrowprops=dict(arrowstyle="<->", color=color, lw=1.8), zorder=4)
    ax.plot([40, 40], [y - 3, 25 - 8], color=color, lw=0.8, alpha=0.55, ls=":")
    ax.plot([right_x, right_x], [y - 3, 25 - 8], color=color, lw=0.8, alpha=0.55, ls=":")
    ax.text((40 + right_x) / 2, y + 3, label, ha="center", va="bottom",
            fontsize=9.6, color=color, weight=FONT_BOLD, zorder=5)


def render_positive(path: Path) -> None:
    fig = plt.figure(figsize=(12.6, 6.5), dpi=180, facecolor=BG)
    header(fig, "DXF 局部修订 · 零误伤验证", "图核 / DraftGuard ｜ 改一处，核全图")
    card(fig, 0.032, 0.135, 0.452, 0.730)
    card(fig, 0.516, 0.135, 0.452, 0.730)

    panel_title(fig, 0.055, "BEFORE · 原始合成安装板", "6 个图元", MUTED, "#e2e8f0")
    panel_title(fig, 0.539, "AFTER · 仅移动右列两孔", "句柄 91 / 92", BLUE, BLUE_SOFT)

    ax1 = fig.add_axes([0.055, 0.175, 0.406, 0.635])
    ax2 = fig.add_axes([0.539, 0.175, 0.406, 0.635])
    for ax in (ax1, ax2):
        setup_plate_ax(ax)
        ax.add_patch(Rectangle((80, 35), 40, 30, fill=False, lw=2.2, color=GREEN, zorder=2))
    draw_holes(ax1, 160.0)
    draw_dim(ax1, 160.0, "横向孔距 120 mm")
    ax1.text(100, 88, "只读快照 · SHA-256 留痕", ha="center", fontsize=9.2, color=MUTED)

    draw_holes(ax2, 170.0, highlight=True)
    draw_dim(ax2, 170.0, "横向孔距 130 mm  (+10)", color=BLUE)
    ax2.text(100, 88, "其余 4 个特征完全未动", ha="center", fontsize=9.2, color=GREEN, weight=FONT_BOLD)

    fig.text(0.258, 0.105, "audit_legacy_dxf：healthy / S / 100 分  ·  重复线 0 · 微间隙 0 · 假尺寸 0",
             ha="center", va="center", fontsize=8.9, color=INK, weight=FONT_BOLD)
    fig.text(0.742, 0.105, "compare_untouched：unexpected_changes=[]  ·  checkpoint 回滚哈希一致",
             ha="center", va="center", fontsize=8.9, color=BLUE, weight=FONT_BOLD)
    footer(fig, "合成数据 · 可复现脚本 scripts/run_demo_delivery.py  ·  github.com/chen-jade-core/cad-dxf-audit-skill  ·  仅支持 DXF")

    fig.savefig(path, facecolor=BG)
    plt.close(fig)


def render_defect(path: Path) -> None:
    fig = plt.figure(figsize=(12.6, 6.5), dpi=180, facecolor=BG)
    header(fig, "外发前 DXF 缺陷拦截", "图核 / DraftGuard ｜ 改一处，核全图")
    card(fig, 0.032, 0.135, 0.452, 0.730)
    card(fig, 0.516, 0.135, 0.452, 0.730)

    panel_title(fig, 0.055, "审计前 · 3 处隐蔽缺陷", "D / 48.5 分", RED, "#fee2e2")
    panel_title(fig, 0.539, "确定性清洗后", "B / 78.0 分", AMBER, AMBER_SOFT)

    ax1 = fig.add_axes([0.055, 0.175, 0.406, 0.635])
    ax2 = fig.add_axes([0.539, 0.175, 0.406, 0.635])
    setup_plate_ax(ax1)
    setup_plate_ax(ax2)

    # Left: defective
    ax1.add_patch(Rectangle((80, 35), 40, 30, fill=False, lw=2.2, color=AMBER, zorder=2))
    ax1.plot([0, 200], [-0.9, -0.9], color=AMBER, lw=3.6, alpha=0.9, zorder=4)
    draw_holes(ax1, 160.0)
    draw_dim(ax1, 160.0, "显示 130  /  几何实测 120 mm", color=RED)
    # Badge 1: duplicate line
    ax1.text(150, -10.5, "① 重线 200 mm", fontsize=8.8, color=AMBER, weight=FONT_BOLD, ha="center")
    ax1.annotate("", xy=(175, -1.2), xytext=(175, -7.5),
                 arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.2))
    # Badge 3: micro gap (label placed below window, arrow short, no crossing)
    ax1.scatter([80], [34.8], s=95, facecolors="none", edgecolors=AMBER, linewidths=2.2, zorder=6)
    ax1.text(128, 27.5, "③ 微间隙 0.4 mm", fontsize=8.2, color=AMBER, weight=FONT_BOLD, ha="center")
    ax1.annotate("", xy=(81.5, 34.7), xytext=(112, 29.5),
                 arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.2))
    # Badge 2: tampered dimension
    ax1.text(100, 88, "② 假尺寸：文字 130 ≠ 几何 120", fontsize=9.2,
             color=RED, weight=FONT_BOLD, ha="center")

    # Right: after deterministic cleanup
    ax2.add_patch(Rectangle((80, 35), 40, 30, fill=False, lw=2.2, color=GREEN, zorder=2))
    draw_holes(ax2, 160.0)
    draw_dim(ax2, 160.0, "显示 130  /  几何实测 120 mm", color=RED)
    ax2.text(100, 88, "② 假尺寸留人工确认（涉及设计意图）", fontsize=9.0,
             color=RED, weight=FONT_BOLD, ha="center")
    ax2.text(100, -9.5, "① 重线已去重   ③ 微间隙已吸附", fontsize=8.8,
             color=GREEN, weight=FONT_BOLD, ha="center")

    fig.text(0.258, 0.105, "audit_legacy_dxf：3 类缺陷全部检出并定位句柄（2 errors + 1 warning）",
             ha="center", va="center", fontsize=8.9, color=RED, weight=FONT_BOLD)
    fig.text(0.742, 0.105, "clean_legacy_dxf：自动修 2 项 / 人工确认 1 项，不篡改设计意图",
             ha="center", va="center", fontsize=8.9, color=INK, weight=FONT_BOLD)
    footer(fig, "合成数据 · 可复现脚本 scripts/run_defect_sample.py  ·  github.com/chen-jade-core/cad-dxf-audit-skill  ·  仅支持 DXF")

    fig.savefig(path, facecolor=BG)
    plt.close(fig)


def draw_mini_plate(ax, *, right_x: float, defect: bool) -> None:
    ax.set_zorder(5)
    ax.patch.set_visible(False)
    ax.set_xlim(-12, 212)
    ax.set_ylim(-16, 108)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 200, 100, fill=False, lw=2.2, color=INK))
    ax.add_patch(Rectangle((80, 35), 40, 30, fill=False, lw=2.1,
                           color=AMBER if defect else GREEN))
    for y in (25, 75):
        ax.add_patch(Circle((40, y), 8, fill=False, lw=2.0, color=RED))
        ax.add_patch(Circle((right_x, y), 8, fill=False, lw=2.0,
                            color=BLUE if right_x == 170 else RED))
    if defect:
        ax.plot([0, 200], [-0.9, -0.9], color=AMBER, lw=3.4)
        ax.scatter([80], [34.8], s=75, facecolors="none", edgecolors=AMBER, linewidths=2)
        ax.annotate("", xy=(40, 12), xytext=(160, 12),
                    arrowprops=dict(arrowstyle="<->", color=RED, lw=1.7))
        ax.text(100, 15, "显示 130 / 实测 120", ha="center", va="bottom",
                fontsize=8.5, color=RED, weight=FONT_BOLD)
    else:
        ax.annotate("", xy=(40, 14), xytext=(170, 14),
                    arrowprops=dict(arrowstyle="<->", color=BLUE, lw=1.7))
        ax.text(105, 17, "孔距 120 → 130 mm", ha="center", va="bottom",
                fontsize=8.8, color=BLUE, weight=FONT_BOLD)


def render_xianyu_hero(path: Path) -> None:
    fig = plt.figure(figsize=(8.4, 10.2), dpi=170, facecolor=BG)
    fig.patches.append(Rectangle((0, 0.855), 1, 0.145, transform=fig.transFigure,
                                 facecolor=NAVY, edgecolor="none"))
    fig.patches.append(Rectangle((0, 0.848), 1, 0.007, transform=fig.transFigure,
                                 facecolor=BLUE, edgecolor="none"))
    fig.text(0.06, 0.945, "DXF 外发前体检 · 局部修订", color="#ffffff",
             fontsize=18, weight=FONT_BOLD, va="center")
    fig.text(0.06, 0.892, "改对一处，确认其余特征零改动", color="#93c5fd",
             fontsize=12.5, weight=FONT_BOLD, va="center")
    fig.text(0.94, 0.945, "图核 / DraftGuard", color="#cbd5e1",
             fontsize=9.5, ha="right", va="center")

    # Card 1: positive
    card(fig, 0.05, 0.475, 0.90, 0.345)
    pill(fig, 0.075, 0.775, "正例 · 防误伤", BLUE, BLUE_SOFT, 9.0)
    fig.text(0.30, 0.791, "孔距 120 → 130 mm，其余 4 个特征零改动",
             color=INK, fontsize=10.2, weight=FONT_BOLD, va="center")
    ax1 = fig.add_axes([0.11, 0.500, 0.78, 0.245])
    draw_mini_plate(ax1, right_x=170.0, defect=False)
    fig.text(0.5, 0.485, "audit S / 100   ·   unexpected_changes=[]   ·   回滚 SHA-256 一致",
             color=BLUE, fontsize=8.6, weight=FONT_BOLD, ha="center", va="center")

    # Card 2: defect
    card(fig, 0.05, 0.115, 0.90, 0.340)
    pill(fig, 0.075, 0.415, "反例 · 抓缺陷", RED, "#fee2e2", 9.0)
    fig.text(0.30, 0.431, "重复线 / 假尺寸 / 0.4 mm 微间隙，全部检出",
             color=INK, fontsize=10.2, weight=FONT_BOLD, va="center")
    ax2 = fig.add_axes([0.11, 0.145, 0.78, 0.235])
    draw_mini_plate(ax2, right_x=160.0, defect=True)
    fig.text(0.5, 0.128, "审计前 D / 48.5 分   →   确定性清洗后 B / 78.0 分（假尺寸留人工确认）",
             color=RED, fontsize=8.6, weight=FONT_BOLD, ha="center", va="center")

    fig.text(0.5, 0.065, "仅做 DXF（不处理 DWG/STEP）· 先看样再定 · 附审计报告与回滚记录",
             color=INK, fontsize=9.3, weight=FONT_BOLD, ha="center")
    fig.text(0.5, 0.032, "合成样例可复现：github.com/chen-jade-core/cad-dxf-audit-skill",
             color=MUTED, fontsize=8.2, ha="center")

    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, facecolor=BG)
    plt.close(fig)


def main() -> None:
    render_positive(ROOT / "examples" / "demo-delivery" / "before-after.png")
    render_defect(ROOT / "examples" / "defect-sample" / "defect-highlight.png")
    render_xianyu_hero(ROOT / "examples" / "marketing" / "xianyu-hero.png")
    print("rendered 3 visuals")


if __name__ == "__main__":
    main()
