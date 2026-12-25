# Example delivery — 一次 DXF 局部修订 + 审计的完整记录

**图核 / DraftGuard** · 改一处，核全图 · 合成数据，不含真实客户图纸。

## 输入与修改

- 输入：`input_plate.dxf`（合成安装板：200×100 外轮廓 + 四孔 Ø16 + 居中 40×30 开窗，共 6 个图元）
- 修改：横向孔距从 **120 mm** 改为 **130 mm**（仅移动右列两个孔，句柄 `91` / `92`）
- 输出：`revised_plate.dxf`

## 验证结果（可由 `scripts/run_demo_delivery.py` 复现）

| 能力链 | 结果 |
| --- | --- |
| `.cad-checkpoints` | 修订前快照 `cp-261225125526-4b9ef7`；回滚验证 SHA-256 与输入文件完全一致（`d6be914a…e57ef`） |
| `audit_legacy_dxf` | `status: healthy`、`grade: S`、`health_score: 100.0`、6 个图元；重复线 0、微间隙 0、篡改尺寸 0、碰撞 0 |
| `compare_untouched` | 允许变更句柄仅 2 个目标孔；`unexpected_changes: []`，其余 4 个特征零改动 |

完整机器可读结果见 `delivery_report.json` 与 `audit_report.json`。

## 可直接发布的帖子草稿

![before/after 对比](before-after.png)

```markdown
我用这个流程确认了改一个孔距之后其他特征零改动，有人需要类似审计吗？

输入：一张合成安装板 DXF（四孔 + 居中开窗，共 6 个图元）。
修改：将横向孔距从 120 改为 130，只移动右列两个孔。
验证：
- `audit_legacy_dxf` 输出：status=healthy，grade=S，无重复线、无微间隙、无篡改尺寸、无碰撞；
- `compare_untouched` 输出：除目标 2 个孔位外，其余 4 个特征零改动，unexpected_changes=[]；
- `.cad-checkpoints` 回滚验证：快照恢复后 SHA-256 与输入文件完全一致；
- 输入/输出 DXF 与审计报告为合成数据，已保留原 LICENSE / 来源说明。

完整记录与可复现脚本：https://github.com/chengege/cad-dxf-audit-skill/tree/main/examples/demo-delivery

有类似“改一处、怕动错别处”或“外发前审计”的 DXF 图纸，可以私信聊。
```

> 发布建议（行动清单 3.1）：标题用具体问题，不用产品名；发到自有仓库 README 的 Example delivery 区块、GitHub Discussions 或 MCP / Claude Code / Cursor 相关社区；发布后记录 72 小时内真实私信 / 评论数量。
