# 搜索来源矩阵（ai-events-scout · 搜索层）

> 本 skill 不重建搜索引擎，而是**直接引用**已安装的 5 个搜索 skill / 工具作为搜索层。
> 搜索范围直接决定结果质量——务必按本矩阵**扇出（fan-out）覆盖全部来源**，缺一类就可能漏掉合适赛事。
> 执行检索前，先跑 `scripts/search_plan.py` 生成"身份约束 + 日期"对应的检索清单，逐项执行。

## 一、可用搜索 skill / 工具与适用来源

| 搜索能力 | skill / 工具 | 最擅长覆盖的来源 | 何时用 |
|---|---|---|---|
| 微信公众号文章 | **aiskill-wechat-search**（10万+公众号文章搜索与正文提取） | 公众号推文、机构官宣、高校/政府通知 | 找"XX大赛 报名"类公众号长尾信息、验证官网未列入口的赛事 |
| 小红书热门笔记 | **xiaohongshu-notes-search** | 小红书热点、参赛者经验帖、民间赛事汇总 | 补抓年轻群体/创作者向赛事、口碑与真实报名体验 |
| 语义 / 深度检索 | **web-search-exa**（Exa MCP） | 海外 Devpost/GitHub、技术博客、语义相关赛事、深度研究 | 找英文 AI 黑客松、按"open registration"语义召回、做竞品/相似赛比对 |
| Google 联网研究 | **gemini**（联网搜索与研究） | Google 全域、海外赛事官网、学术论文型赛 | 海外赛事官方页、Tavily 式研究、验证英文入口 |
| 多引擎广域检索 | **multi-search-engine**（16 引擎） | 中文综合（7 引擎）+ 全球（9 引擎）、site 限定、时间过滤 | 大面铺网、按 `site:xxx` 锁官网、按时间窗过滤近期赛事 |
| 通用检索（兜底） | WorkBuddy 内置 WebSearch / domain_search | 天池、魔搭、DataFountain、政府/高校官网 | 主力官方源；上述专用 skill 之外的补充与交叉验证 |

## 二、各来源检索要点

- **官方/平台源（天池 / 魔搭 / DataFountain / 官网）**：用 WebSearch / multi-engine 锁 `site:tianchi.aliyun.com`、`site:modelscope.cn`、`site:datafountain.cn`、`site:*.gov.cn`。这是"报名入口探活 200"的主要来源。
- **公众号**：调 aiskill-wechat-search，query 形如 `AI 黑客松 报名 截止`、`人工智能 大赛 征集`，重点看互动数据高的官宣文，再溯源到官方报名页做探活。
- **小红书**：调 xiaohongshu-notes-search，query 形如 `AI黑客松 报名`、`AIGC大赛`，用于发现长尾/民间赛事与真实参赛反馈。
- **海外**：调 web-search-exa / gemini，query 形如 `AI hackathon open registration November 2026`、`Devpost machine learning competition`。注意"形式"标 线上/线下（海外多为线上或需签证线下）。
- **时间窗**：所有检索都加时间约束（如"近 30 天 / 截止晚于今天"），避免召回已过期赛事。

## 三、检索清单生成（提炼器）

`scripts/search_plan.py --identity <身份档> --snap <YYYY-MM-DD>` 会输出一份**可直接执行的检索清单**：
每行标明 `来源类型 → 用哪个 skill/工具 → 具体 query（已嵌入身份约束）`。
agent 按清单逐项检索、合并去重，再进入筛选流程。

身份档（详见 rules.md「身份/资格维度」）：
- `A` 社会人士/在职/个人开发者（杨博默认）→ 剔除纯学生限定，保留社会组+所有人可报
- `B` 在校学生 → 剔除仅社会/企业限定，保留学生+所有人可报
- `C` 所有人（最广）→ 仅剔除地域/纯视频/无入口，保留含学生+社会
- `D` 企业/团队 → 保留企业/团队+所有人可报，剔除纯学生+仅个人

## 四、来源覆盖检查（提交前自审）

检索结束后对照下表，确认每类来源都跑过；任一类缺失需在交付物"已剔除/说明"区注明原因。
| 来源 | 已检索 |
|---|---|
| 天池/魔搭/DataFountain/官网 | ☐ |
| 公众号（aiskill-wechat-search） | ☐ |
| 小红书（xiaohongshu-notes-search） | ☐ |
| 海外（web-search-exa / gemini） | ☐ |
| 多引擎广域（multi-search-engine） | ☐ |
