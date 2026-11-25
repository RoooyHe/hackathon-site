# ai-events-scout（AI 赛事清单 · 清爽表）

> 贡献者：**杨博**（Atom ID：[happyhouse](https://my.atomgit.com/happyhouse) · GitHub：[firecangshu](https://github.com/firecangshu)）· License：MIT

AI 赛事抓取与清爽表生成 skill：从全网检索**当前还能报名**的 AI/科技类赛事，按固化口径严格筛选，自动标注「线上/线下/混合」形式，并产出多份交付物（清爽表 Excel / 分享页 / SkillHub 包等）。

## 目录

```text
ai-events-scout/
├── SKILL.md                      # skill 主说明（触发场景 / 工作流 / 交付物）
├── LICENSE                       # MIT（版权人：杨博）
├── _meta.json                    # SkillHub 元数据（slug / version）
├── references/
│   ├── events_template.json      # 赛事条目字段模板
│   ├── rules.md                  # 固化筛选口径（权威）
│   └── search_sources.md         # 检索源清单与用法
└── scripts/
    ├── check_links.py            # 报名入口批量 HTTP 200 探活（curl 优先 + urllib 回退）
    ├── events_table_gen.py       # 清爽表生成（本地运行 · 不发网络请求）
    └── search_plan.py            # 检索计划生成
```

## 怎么用（30 秒）

1. 按 `references/search_sources.md` 配好检索源；
2. 跑 `scripts/search_plan.py` 生成检索计划；
3. 收集候选后用 `scripts/events_table_gen.py` 按口径生成清爽表；
4. 用 `scripts/check_links.py` 批量探活报名入口（只保留能点开的）。

## 纪律

- 只收录「还能报名」的赛事，被剔除的注明原因；
- 数据只来自公开渠道，不绕过官方报名页；
- 本地运行不采集个人信息。

---

*收录于黑客松.com 开源仓 `contrib/` 贡献区 · 2026-11-25。原始投递：2026-10-19（微信 zip + 远端 contrib 通道）。*
