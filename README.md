# cad-dxf-audit-skill｜CAD DXF 审计与局部修订 Skill

CAD DXF 审计与局部修订 Skill——改对一处，确认其余特征零改动。

**图核 / DraftGuard** ｜ 口号：**改一处，核全图**。当前仅支持 DXF，不处理 DWG/STEP。

> Based on XiaoGuai23/cad-operations-skill (MIT License).
> Original copyright: Copyright (c) 2026 Rick.
> See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

---

## 交付包能力清单（仅 3 项）

| 能力链 | 入口 | 做什么 |
| --- | --- | --- |
| 外发前旧版 DXF 审计 | `audit_legacy_dxf` / `cad_audit_legacy_drawing` | 检测重复线、CAM 微间隙、篡改尺寸标注、炸开假尺寸、文字与线条碰撞；可选确定性清理 |
| 局部修订 + 范围外零改动校验 | `compare_untouched` / `cad_apply_revision_ir` / `cad_vector_diff` | 只动授权句柄或 `modify_where` 筛选范围，输出改前改后差异，确认其余特征零改动 |
| 修订前快照与原子回滚 | `.cad-checkpoints` / `cad-skill checkpoint` | 不可变工作副本快照、操作日志与一键回滚 |

完整支持/不支持边界见 [SCOPE.md](SCOPE.md)；依赖归类见 [KEEP.md](KEEP.md)；基线测试见 [BASELINE.md](BASELINE.md)。

## Example delivery（可验证的交付）

![before/after 对比](examples/demo-delivery/before-after.png)

合成安装板 DXF（四孔 + 居中开窗，共 6 个图元）：**横向孔距 120 → 130 mm**，仅移动右列两个孔。

| 能力链 | 实测结果 |
| --- | --- |
| `audit_legacy_dxf` | `healthy` / `S` / 100 分；重复线 0、微间隙 0、篡改尺寸 0、碰撞 0 |
| `compare_untouched` | 允许变更句柄仅 2 个目标孔；`unexpected_changes: []`，其余 4 个特征零改动 |
| `.cad-checkpoints` | 回滚后 SHA-256 与输入文件完全一致（`d6be914a…e57ef`） |

输入、输出、审计报告与复现脚本均在 [examples/demo-delivery](examples/demo-delivery/README.md)。

### 反例：外发前隐蔽缺陷拦截

![缺陷高亮对比](examples/defect-sample/defect-highlight.png)

同一张合成安装板注入 3 类缺陷（重复线 200 mm、假尺寸「显示 130 / 几何 120 mm」、CAM 微间隙 0.4 mm）：审计前 `D / 48.5 分`，三类全部检出；确定性清洗移除重线并吸附微间隙后升至 `B / 78.0 分`，仅剩涉及设计意图的假尺寸留给人工确认。详见 [examples/defect-sample](examples/defect-sample/README.md)。

有「改一处、怕动错别处」或「外发前审计」的 DXF 图纸，可以通过 GitHub Issue / Discussions 或私信联系；请先说明图纸类型、单位与脱敏情况，确认授权边界后再约定响应时间。

## 安装

```bash
npx skills add chen-jade-core/cad-dxf-audit-skill
```

或按原仓库方式使用 `uvx`：

```bash
uvx --from git+https://github.com/chen-jade-core/cad-dxf-audit-skill cad-skill doctor --json
```

Skill 入口见 [SKILL.md](SKILL.md)，仅暴露上述 3 条能力链。

## 合规与来源

- 保留上游 [LICENSE](LICENSE) 全文（Copyright (c) 2026 Rick）与 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)；不宣称原创或官方版。
- 只读原图并保留文件哈希，在独立目录处理工作副本；不使用真实客户图纸做推广素材。
- 上游完整说明文档归档于 [UPSTREAM_README.md](UPSTREAM_README.md) 与 [UPSTREAM_README_ZH.md](UPSTREAM_README_ZH.md)，仅作来源与依赖追溯，不代表本交付包能力范围。
