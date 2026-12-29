# 反例样例 — 外发前带隐蔽缺陷的 DXF 审计与确定性清洗

**图核 / DraftGuard** · 改一处，核全图 · 合成数据，不含真实客户图纸。

与 [正例样例](../demo-delivery/README.md)（改一处、其余零改动）配套，展示 `audit_legacy_dxf` 对外发前隐蔽缺陷的拦截能力，以及「可自动修 vs 需人工确认」的分界。

![缺陷高亮对比](defect-highlight.png)

## 注入的 3 类缺陷

| # | 缺陷类型 | 检测码 | 具体设置 |
| --- | --- | --- | --- |
| ① | 重复线 | `DUPLICATE_OVERLAPPING_ENTITY` | 底边两条 200 mm LINE 完全重合 |
| ② | 假尺寸 | `TAMPERED_DIMENSION_TEXT` | 标注显示「130」，几何实测 120 mm（偏差 10 mm） |
| ③ | CAM 微间隙 | `OPEN_CONTOUR_GAP` | 中间开窗轮廓首尾断开 0.4 mm，阻断激光/下料闭合边界 |

## 实测结果（可由 `scripts/run_defect_sample.py` 复现）

| 阶段 | 状态 / 等级 / 分数 | 检出项 |
| --- | --- | --- |
| 审计前 `defective_plate.dxf` | `critical` / `D` / **48.5** | 2 errors + 1 warning，三类缺陷全部命中 |
| `clean_legacy_dxf` 确定性清洗 | 移除重线 `#90`、吸附微间隙 `#91` | 只处理几何确定性问题 |
| 清洗后 `cleaned_plate.dxf` | `critical` / `B` / **78.0** | 仅剩 `TAMPERED_DIMENSION_TEXT` 1 项 |

**分界原则**：重复线、微间隙可以确定性修复；篡改尺寸涉及设计意图，不自动改写，必须由人工核对。完整机器可读结果见 `audit_report.json` 与 `defect_report.json`。

## 复现命令

```bash
PYTHONPATH="runtime/cad-2d-skill/src" .venv/Scripts/python.exe scripts/run_defect_sample.py
PYTHONPATH="runtime/cad-2d-skill/src" .venv/Scripts/python.exe scripts/render_defect_highlight.py
```

> 合规说明：本样例为合成图纸，仅用于能力演示；不含任何未脱敏客户数据，保留上游 MIT LICENSE 与来源说明。
