# -*- coding: utf-8 -*-
"""
检索清单提炼器（ai-events-scout skill 配套 · 搜索层）
================================================
不实际发起搜索，而是按「身份约束 + 快照日期」生成一份**可直接执行的检索清单**：
每份清单标明 来源类型 → 用哪个搜索 skill/工具 → 具体 query（已嵌入身份约束）。
保证搜索范围完整、可复现，避免"漏源导致漏赛"。

用法：
  python search_plan.py --identity A --snap 2026-10-18
  python search_plan.py --identity A --snap 2026-10-18 --out plan.md
身份档 identity：
  A 社会人士/在职/个人开发者（杨博默认）  B 在校学生  C 所有人(最广)  D 企业/团队
"""
import argparse
import datetime

# 身份档：keep=保留的资格类型，drop=剔除的资格类型
IDENTITY = {
    "A": {"label": "社会人士 / 在职 / 个人开发者（杨博默认）",
          "keep": ["所有人可报", "社会组可报", "企业/团队可报"],
          "drop": ["纯学生限定"],
          "note": "剔除纯学生限定赛事；保留社会组/社会通道、所有人可报、企业/团队可报。"},
    "B": {"label": "在校学生",
          "keep": ["所有人可报", "纯学生限定"],
          "drop": ["仅社会/企业限定"],
          "note": "保留学生赛与所有人可报；剔除仅限社会人士/企业、在校生不可报的赛事。"},
    "C": {"label": "所有人（最广口径）",
          "keep": ["所有人可报", "社会组可报", "纯学生限定", "企业/团队可报"],
          "drop": [],
          "note": "最广口径：仅按地域/纯视频/无入口等通用规则剔除，保留含学生与社会各类。"},
    "D": {"label": "企业 / 团队",
          "keep": ["所有人可报", "企业/团队可报"],
          "drop": ["纯学生限定", "仅个人"],
          "note": "保留企业/团队赛道与所有人可报；剔除纯学生限定与仅个人可报的赛事。"},
}

# 基础检索主题（身份无关）
BASE_TOPICS = [
    "AI 黑客松 报名 截止",
    "人工智能 大赛 报名 征集",
    "AIGC 大赛 征集",
    "智能体 挑战赛 报名",
    "创新创业大赛 AI 报名",
    "算法赛 机器学习 报名",
]

# 来源配置：(来源类型, 使用的 skill/工具, 来源专属检索说明)
SOURCES = [
    ("官方/平台源（天池·魔搭·DataFountain·政府/高校官网）",
     "WebSearch / multi-search-engine（site 限定 + 时间过滤）",
     "用 site:tianchi.aliyun.com / site:modelscope.cn / site:datafountain.cn 及 *.gov.cn 锁定官方报名入口；加时间窗过滤近期。"),
    ("微信公众号",
     "aiskill-wechat-search（10万+公众号文章搜索与正文提取）",
     "Query 加"报名/截止"检索官宣长尾；高互动官宣文再溯源官网做探活。"),
    ("小红书",
     "xiaohongshu-notes-search（小红书热门笔记检索）",
     "Query 形如"AI黑客松 报名"，补抓民间/年轻向赛事与真实参赛反馈。"),
    ("海外（语义/深度）",
     "web-search-exa（Exa MCP 语义检索）",
     "Query 形如 "AI hackathon open registration"；按语义召回 Devpost/GitHub 类海外赛。"),
    ("Google 联网研究",
     "gemini（联网搜索与研究）",
     "Query 形如 "machine learning competition November 2026"；验证英文官方入口。"),
    ("多引擎广域",
     "multi-search-engine（16 引擎含时间过滤）",
     "中文 7 引擎 + 全球 9 引擎铺网；用高级语法 site:/时间窗收窄。"),
]


def build(identity, snap):
    cfg = IDENTITY.get(identity, IDENTITY["A"])
    try:
        d = datetime.date(*map(int, snap.split("-")))
    except Exception:
        d = datetime.date.today()
    horizon = (d + datetime.timedelta(days=45)).strftime("%Y-%m-%d")

    lines = []
    lines.append(f"# AI 赛事检索清单（提炼器输出）")
    lines.append("")
    lines.append(f"- **快照日期**：{snap}（检索时间窗：{snap} ~ {horizon}）")
    lines.append(f"- **目标身份档**：{identity} · {cfg['label']}")
    lines.append(f"- **身份约束**：{cfg['note']}")
    lines.append(f"- **保留资格类型**：{', '.join(cfg['keep']) or '（无排除，最广口径）'}")
    lines.append(f"- **剔除资格类型**：{', '.join(cfg['drop']) or '（无）'}")
    lines.append("")
    lines.append("> 逐项执行下列来源检索，合并去重后再进入筛选流程（见 rules.md）。")
    lines.append("")

    for src_type, tool, tip in SOURCES:
        lines.append(f"## 来源：{src_type}")
        lines.append(f"- 使用：**{tool}**")
        lines.append(f"- 说明：{tip}")
        lines.append("- 检索 Query（身份约束已内置：{cfg['label']}）：".replace("{cfg['label']}", cfg["label"]))
        for t in BASE_TOPICS:
            lines.append(f"  - [ ] {t} ｜ 身份档{identity}：保留{','.join(cfg['keep'])}，剔除{','.join(cfg['drop']) or '无'}")
        lines.append("")

    lines.append("## 来源覆盖自审（提交前勾选）")
    for src_type, _, _ in SOURCES:
        lines.append(f"- [ ] {src_type}")
    lines.append("")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description="AI 赛事检索清单提炼器")
    ap.add_argument("--identity", default="A", help="身份档 A/B/C/D（默认 A 社会人士/在职）")
    ap.add_argument("--snap", default=datetime.date.today().strftime("%Y-%m-%d"), help="快照日期 YYYY-MM-DD")
    ap.add_argument("--out", default=None, help="将清单写入该文件（否则仅打印）")
    args = ap.parse_args()

    if args.identity not in IDENTITY:
        ap.error(f"未知身份档 {args.identity}，可选：{','.join(IDENTITY)}")
    text = build(args.identity, args.snap)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"检索清单已写入：{args.out}")
    else:
        print(text)


if __name__ == "__main__":
    main()
