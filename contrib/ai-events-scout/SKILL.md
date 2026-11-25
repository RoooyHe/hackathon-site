---
name: ai-events-scout
slug: ai-events-scout
displayName: AI 赛事清单·清爽表
version: 1.0.1
description: "AI 赛事抓取与清爽表生成 skill。当用户搜/看看最近的比赛、AI 比赛、黑客松、算法赛、创新创业大赛、报名截止，或需产出还能报的赛事清单时使用。按固化口径严格筛选并生成 HTML/xlsx/长图四交付物。"
category: 资讯聚合
agent_created: true
---

# AI 赛事清单 · 清爽表生成（ai-events-scout）

## 概述
本 skill 把"AI 赛事清单抓取规则"固化为可复用的标准工作流：从全网检索当前**还能报**的 AI/科技类赛事，按用户长期口径严格筛选，自动标注「线上/线下/混合」形式，并产出四份交付物（清爽表 HTML、常驻分享版 HTML、xlsx 对照表、分享长图 PNG）。目标是每次刷新都口径一致、透明可审计、可直接转发。

## 何时使用
- 用户说"看看最近的比赛 / 搜一下 AI 比赛 / 有没有合适的黑客松 / 报名截止还有哪些"等。
- 用户提供赛事聚合页（如 `黑客松.com/this-week`、`xn--ubtw9y6z8b.com`）要求筛出合适项。
- 用户要求"把这个做成 skill / 以后按这个标准搜"——即本 skill 的固化场景。
- 触发即加载本 skill + 读取 `references/rules.md` 全套口径。

## 标准工作流（每次都按此执行）
1. **确认目标身份档（前置硬约束）**：与用户确认身份档 A/B/C/D（杨博默认 A 社会人士/在职）。这是后续检索与筛选的硬约束（详见 `references/rules.md` 0.5 身份/资格维度）。
2. **确认时间基准**：取当前真实日期作为 `today` 与 `snap` 日期戳（用户消息里的 `current_time` 即真实时间，不要用旧快照日期）。
3. **生成检索清单（提炼器）**：运行 `scripts/search_plan.py --identity <档> --snap <日期>` 得到"按身份约束的检索清单"（哪些来源、用哪个搜索 skill、哪些 query），作为本次检索的执行蓝本。
4. **按来源扇出检索（搜索层融入）**：严格按清单逐项执行，覆盖全部来源（细节见 `references/search_sources.md`）：
   - 官方/平台源（天池·魔搭·DataFountain·政府/高校官网）→ WebSearch / **multi-search-engine**（site 限定 + 时间过滤）
   - 微信公众号 → **aiskill-wechat-search**（10万+公众号文章搜索与正文提取）
   - 小红书 → **xiaohongshu-notes-search**（热门笔记检索）
   - 海外语义/深度 → **web-search-exa**（Exa MCP 语义/深度检索）
   - Google 联网研究 → **gemini**（联网搜索与研究）
   - 用户给的指定来源（如 `黑客松.com/this-week`、`xn--ubtw9y6z8b.com`）逐页逐条读。
5. **逐条按口径筛**（详见 `references/rules.md`，身份档统辖）：
   - 先按 `eligibility` 与身份档冲突即剔（如 A 档遇「纯学生限定」直接剔除，写原因）；
   - 必须含「报名/作品征集截止」字段；整体赛程结束日≠报名截止 → 剔除（腾讯云教训）；
   - 命中任一即剔除：初赛已截止、仅邮箱/扫码无网页入口、学生/校内/地域限定、纯视频内容类、无明确报名字段；
   - 保留硬门槛：报名进行中 + 网页入口探活200 + 对身份档开放。
6. **链接探活**：用 `scripts/check_links.py` 对每条候选报名入口核验 HTTP 200（curl 优先 + urllib 回退），仅 200 的保留；非 200 的换源或剔除。
7. **判定形式 + 标注资格**：按 `rules.md` 给每条标 `form`（线上/线下/混合，武汉异地线下需差旅）与 `eligibility`（纯学生限定/社会组可报/所有人可报/企业·团队可报）。
8. **排序**：还能报的按剩余时间从近到远；"即将开启"单列（无则如实写"暂无"）。
9. **填数据文件**：复制 `references/events_template.json` 为 `events_data.json`，按 schema 填写（每条含 name/tags/form/eligibility/deadline/link/note/chip/verified；被剔除的填进 dropped[] 写原因）。
10. **生成四交付物**：用已验证环境运行 `scripts/events_table_gen.py`（见下）。产出：分享版 HTML（卡片式·主交付物）、清爽表 HTML（完整透明参考）、清爽版 xlsx（辅助数据表）、分享长图 PNG。
11. **本地预览交付物**：用 `present_files` 展示，**优先展示分享版 HTML** 作为清单主呈现，其余作为补充；向用户确认。
12. **发布判定**：用户说"看看/再看看"= 仅本地预览，**不**覆盖线上链接；用户显式说"发/发布"才用 `workbuddy_sites_deploy` 覆盖重发（复用既有沙箱）。

## 资源使用
- **`scripts/events_table_gen.py`**：从 `events_data.json` 生成四交付物。运行环境（本机已验证带 openpyxl 3.1.5 + Pillow 12.3.0）：
  ```
  C:/Users/User/.workbuddy/binaries/python/envs/default/Scripts/python.exe scripts/events_table_gen.py --data events_data.json --out <输出目录> --snap <YYYY-MM-DD>
  ```
  缺依赖时脚本会报错并提示用该 venv。无 `--data` 默认读脚本同目录 `events_data.json`；无 `--out` 默认当前目录。
- **`scripts/check_links.py`**：批量核验报名入口 HTTP 200（curl 优先 + urllib 回退）。用法 `python check_links.py url1 url2 ...` 或 `--file urls.txt`；全部 200 退出码 0，否则 1。
- **`scripts/search_plan.py`**：检索清单**提炼器**（不实际搜索）。按 `identity` + `snap` 生成"按身份约束的检索清单"（来源→用哪个搜索 skill→具体 query）。用法 `python search_plan.py --identity A --snap 2026-10-18 [--out plan.md]`。
- **`references/rules.md`**：筛选与产出全套口径（身份/资格维度、硬性剔除、保留门槛、形式维度、产出形态、发布约定）。执行前必读。
- **`references/search_sources.md`**：搜索来源矩阵——5 个搜索 skill/工具（aiskill-wechat-search / xiaohongshu-notes-search / web-search-exa / gemini / multi-search-engine）各自覆盖的来源与检索要点，以及来源覆盖自审表。
- **`references/events_template.json`**：数据 schema 模板，复制后填写。

## 数据文件 schema（events_data.json）
```json
{
  "snap": "2026-10-18",          // 快照日期戳（文件名与页眉用）
  "title_date": "2026-10-18",    // 页眉“刷新版”日期
  "today": "2026-10-18",         // 计算剩余天数基准日
  "events": [
    {"name":"赛事名","tags":"标签","form":"线上|线下|混合",
     "eligibility":"所有人可报|社会组可报|纯学生限定|企业·团队可报",
     "deadline":"2026-10-20（报名截止）","link":"https://...",
     "note":"一句话备注","chip":"报名将截止(可选)","verified":"OK(200)"}
  ],
  "dropped": [{"name":"被剔除赛事","reason":"初赛报名已截止→剔除"}]
}
```

## 产出与口径铁律
- 文案严格用用户原话与官方口径，**不自创润色**。
- 「形式」维度每次必带（🟢线上/🟠线下/🔵混合）。
- 已剔除项及原因必写入交付物"已剔除"区，保证透明可审计。
- 每次刷新都做全网重搜 + 日期戳快照 + 链接存活校验，过期项移出"还能报"。
- **交付物定位**（按用户 2026-10-18 反馈）：主交付物 = **分享版 HTML**（卡片式、精致可转发，是清单对外呈现的核心）；清爽表 HTML = 完整透明参考版（含筛选口径 + 已剔除原因）；**清爽版 xlsx 降为辅助数据表**（不单独作为头条，因过于简陋）；长图 PNG = 朋友圈/群分享配图。呈现给用户时**优先展示分享版 HTML**。
