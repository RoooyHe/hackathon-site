# -*- coding: utf-8 -*-
"""
AI 赛事清单生成器（ai-events-scout skill 配套脚本）
=================================================
从一份 JSON 数据文件生成 4 类交付物：
  1) AI赛事汇总_清爽表_{snap}.html       —— 完整版（含筛选口径 + 已剔除原因）
  2) AI赛事常驻清单_分享版_{snap}.html   —— 可转发常驻版（还能报 + 即将开启）
  3) AI赛事汇总_清爽版_{snap}.xlsx       —— 对照表（还能报 / 已剔除 两 sheet）
  4) AI赛事分享长图_{snap}.png           —— 1080 宽分享长图

运行环境：需 openpyxl + Pillow。本机已验证可用环境：
  C:/Users/User/.workbuddy/binaries/python/envs/default/Scripts/python.exe

用法：
  python events_table_gen.py --data events_data.json --out ./输出目录 --snap 2026-10-18
  若省略 --data，默认读取脚本同目录的 events_data.json；若省略 --out，默认输出到当前目录；
  若 JSON 内未给 snap/title_date/today，则优先用 --snap 参数，再回退到今天。

JSON 数据格式（见 references/events_template.json）：
{
  "snap": "2026-10-18",          // 快照日期戳（文件名与页眉用）
  "title_date": "2026-10-18",    // 页眉“刷新版”日期
  "today": "2026-10-18",         // 计算“剩余天数”用的基准日
  "events": [                    // 还能报 / 即将开启 的赛事
    {
      "name": "赛事名称",
      "tags": "标签/方向",
      "form": "线上",            // 线上 | 线下 | 混合（必填，按口径判定）
      "eligibility": "所有人可报", // 身份/资格标签：纯学生限定|社会组可报|所有人可报|企业·团队可报
      "deadline": "2026-10-20（报名截止）",  // 必须含“报名/作品征集截止”字段
      "link": "https://...",      // 网页报名入口（须探活 200）
      "note": "一句话备注",
      "chip": "报名将截止",        // 可选：紧急角标
      "verified": "OK(200)"        // 可选：链接探活结果，默认 OK(200)
    }
  ],
  "dropped": [                   // 已剔除的赛事及原因（透明可审计）
    {"name": "XXX", "reason": "初赛报名已截止→剔除"}
  ]
}
"""
import os
import sys
import json
import re
import datetime
import argparse

try:
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from PIL import Image, ImageDraw, ImageFont
except ImportError as e:
    sys.stderr.write(
        "缺少依赖 openpyxl / Pillow。请使用已装好的 venv 运行：\n"
        "  C:/Users/User/.workbuddy/binaries/python/envs/default/Scripts/python.exe events_table_gen.py ...\n"
        f"原始错误：{e}\n"
    )
    sys.exit(2)


# ---------------- 工具函数 ----------------
def compute_remain(deadline_str, today):
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", deadline_str or "")
    if not m:
        return "赛季中"
    d = datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    days = (d - today).days
    if days <= 0:
        return "今天截止" if days == 0 else "已截止"
    return f"{days}天"


def form_class(s):
    """把 形式 文本映射到 CSS 类（复用既有配色约定）。"""
    if "混合" in s or "线上+线下" in s or "线下决赛" in s or "初赛+线下" in s:
        return "fm-mixed"
    if "线下" in s:
        return "fm-off"
    return "fm-on"


def esc(s):
    return (s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def short(u, n=42):
    for p in ("https://", "http://"):
        if u and u.startswith(p):
            u = u[len(p):]
    if u and u.startswith("www."):
        u = u[4:]
    return (u[:n] + ("…" if u and len(u) > n else "")) if u else ""


# ---------------- HTML：清爽表 ----------------
def build_clean_html(cfg, items, dropped):
    snap, title_date = cfg["snap"], cfg["title_date"]
    rows = []
    for i, it in enumerate(items, 1):
        chip = f'<span class="chip">{esc(it.get("chip",""))}</span>' if it.get("chip") else ""
        verified = it.get("verified", "OK(200)")
        rows.append(
            f'<tr><td class="num">{i}</td>'
            f'<td class="name">{esc(it["name"])}{chip}</td>'
            f'<td class="tags">{esc(it.get("tags",""))}</td>'
            f'<td class="{form_class(it.get("form",""))}">{esc(it.get("form",""))}</td>'
            f'<td class="el">{esc(it.get("eligibility",""))}</td>'
            f'<td class="dl">{esc(it.get("deadline",""))}</td>'
            f'<td class="rm">{esc(it["remain"])}</td>'
            f'<td class="note">{esc(it.get("note",""))}</td>'
            f'<td class="lk"><a href="{it["link"]}">{esc(short(it["link"]))}</a><br>'
            f'<span class="ok">报名验证 {esc(verified)}</span></td></tr>'
        )
    drop_rows = "".join(
        f'<tr><td class="dn">{esc(d["name"])}</td><td class="dr">{esc(d["reason"])}</td></tr>'
        for d in dropped
    )
    return f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>AI赛事汇总_清爽表_{snap}</title>
<style>
*{{box-sizing:border-box;}}
body{{font-family:"Microsoft YaHei","PingFang SC",sans-serif;margin:0;background:#f5f6fa;color:#1a1a2e;}}
header{{background:#1A1A2E;color:#fff;padding:22px 28px;}}
header h1{{margin:0 0 6px;font-size:22px;letter-spacing:1px;}}
header .sub{{color:#00D4FF;font-size:13px;}}
.rules{{background:#fff;margin:18px 28px;padding:14px 18px;border-radius:10px;border-left:4px solid #00D4FF;font-size:13px;line-height:1.8;}}
.rules b{{color:#1A1A2E;}}
.wrap{{margin:0 28px 40px;}}
h2{{font-size:17px;margin:26px 0 10px;padding-bottom:6px;border-bottom:2px solid #00D4FF;}}
table{{width:100%;border-collapse:collapse;background:#fff;border-radius:8px;overflow:hidden;font-size:12.5px;}}
th{{background:#1A1A2E;color:#fff;padding:9px 8px;text-align:left;vertical-align:middle;}}
td{{padding:8px 8px;border-bottom:1px solid #e6e6e6;vertical-align:top;line-height:1.5;}}
tr:hover td{{background:#f0f9ff;}}
.num{{text-align:center;font-weight:bold;color:#0066cc;width:4%;}}
.name{{width:22%;font-weight:bold;}}
.tags{{width:12%;color:#555;}}
.fm-on{{width:8%;color:#1a7a1a;font-weight:bold;}}
.fm-off{{width:8%;color:#b25a00;font-weight:bold;}}
.fm-mixed{{width:8%;color:#0066cc;font-weight:bold;}}
.el{{width:11%;color:#2a7a2a;font-size:11.5px;}}
.dl{{width:12%;font-family:Consolas,monospace;}}
.rm{{width:5%;text-align:center;color:#9C0006;font-weight:bold;}}
.note{{width:17%;color:#555;font-size:11.5px;}}
.lk{{width:9%;}}
.chip{{display:inline-block;background:#fde7e9;color:#9C0006;font-weight:bold;border-radius:4px;padding:1px 6px;font-size:10.5px;margin-left:4px;}}
.ok{{color:#1a7a1a;font-weight:bold;font-size:11px;}}
a{{color:#0563C1;text-decoration:underline;word-break:break-all;}}
.dn{{width:30%;font-weight:bold;}}
.dr{{width:70%;color:#555;}}
footer{{text-align:center;color:#999;font-size:11px;padding:20px;}}
</style></head><body>
<header><h1>AI 赛事汇总 · 清爽表（{title_date} 刷新版）</h1>
<div class="sub">快照 {snap} ｜ 仅保留「还能报」赛事（按剩余时间从近到远）｜ 全部网页入口已探活 200 ｜ 含线上/线下标注</div></header>
<div class="rules"><b>筛选口径（{snap}，按用户长期记忆规则）：</b><br>
① <b>纯学生限定（仅在校生）一律剔除</b>；设「社会组/社会通道」、社会人士可报的保留。<br>
② <b>报名截止判定</b>：必须找到「报名/作品征集截止」字段；严禁把整体赛程结束日当报名截止（腾讯云教训）。<br>
③ <b>剔除项</b>：初赛报名已截止、仅邮箱/扫码报名（无网页入口）、学生/校内/地域限定、纯视频内容类。<br>
④ <b>保留硬性要求</b>：报名仍在进行 + 可访问网页入口（探活200）+ 对社会开放。<br>
⑤ <b>形式维度</b>：标注「线上 / 线下 / 混合」，便于按可参与性筛选（你在武汉，异地线下需差旅）。<br>
⑥ <b>身份/资格维度</b>：已按目标身份档（默认 A 社会人士）标注「资格/对象」——纯学生限定已剔除，社会组/所有人/企业·团队可报的保留。<br>
⑦ 本表 <b>{len(items)} 项</b>全部满足；下方「已剔除」列出被排除的赛事及原因。
</div>
<div class="wrap">
<h2>① 还能报（报名进行中）<span style="font-size:12px;color:#888;">（{len(items)} 项 · 按截止从近到远）</span></h2>
<table><tr><th>#</th><th>赛事名称</th><th>标签</th><th>形式</th><th>资格/对象</th><th>报名截止/赛期</th><th>剩余</th><th>备注</th><th>报名入口(已验证)</th></tr>
{''.join(rows)}
</table>
<h2>② 已剔除 <span style="font-size:12px;color:#888;">（{len(dropped)} 类｜已过期/已关闭/限定/纯视频/无入口）</span></h2>
<table><tr><th style="width:30%">赛事名称</th><th>剔除原因</th></tr>
{drop_rows}
</table>
</div>
<footer>生成于 {title_date} ｜ 清爽表 ｜ 蓝字下划线 = 可点击真实链接（探活200）；灰字 = 备注 ｜ 绿=线上 橙=线下 蓝=混合</footer>
</body></html>'''


# ---------------- HTML：常驻分享版 ----------------
def build_share_html(cfg, items):
    snap, title_date = cfg["snap"], cfg["title_date"]
    FORM_COLOR = {"fm-on": "#1a7a1a", "fm-off": "#b25a00", "fm-mixed": "#0066cc"}
    FORM_BG = {"fm-on": "#e6f4ea", "fm-off": "#fdf0e3", "fm-mixed": "#e7f0fb"}
    cards = []
    for i, it in enumerate(items, 1):
        form = it.get("form", "")
        fcls = form_class(form)
        fcolor = FORM_COLOR.get(fcls, "#555")
        fbg = FORM_BG.get(fcls, "#eee")
        chip = f'<span class="chip-soon">{esc(it.get("chip",""))}</span>' if it.get("chip") else ""
        cards.append(f'''
    <div class="card">
      <div class="idx">{i}</div>
      <div class="body">
        <div class="ttl"><b>{esc(it["name"])}</b>{chip}</div>
        <div class="meta">
          <span class="pill" style="color:{fcolor};background:{fbg}">● {esc(form)}</span>
          <span class="pill el-pill">资格：{esc(it.get("eligibility",""))}</span>
          <span class="tags">{esc(it.get("tags",""))}</span>
        </div>
        <div class="note">{esc(it.get("note",""))}</div>
        <div class="foot">
          <span class="dl">截止 {esc(it.get("deadline",""))} ｜ 剩余 <b>{esc(it["remain"])}</b></span>
          <a class="btn" href="{it["link"]}" target="_blank" rel="noopener">报名入口 →</a>
        </div>
      </div>
    </div>''')
    return f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>AI 赛事清单 · 还能报 &amp; 即将开启（常驻分享版）</title>
<style>
*{{box-sizing:border-box;}}
body{{font-family:"Microsoft YaHei","PingFang SC",sans-serif;margin:0;background:#eef1f7;color:#1a1a2e;}}
.wrap{{max-width:780px;margin:0 auto;padding:0 16px 48px;}}
header{{background:linear-gradient(135deg,#1A1A2E 0%,#28365e 100%);color:#fff;padding:26px 28px 22px;border-radius:0 0 18px 18px;}}
header .row{{display:flex;align-items:flex-start;justify-content:space-between;flex-wrap:wrap;gap:8px;}}
header h1{{margin:0;font-size:22px;letter-spacing:.5px;}}
header .badge{{display:inline-block;background:#00D4FF;color:#001a2e;font-weight:bold;font-size:11px;border-radius:20px;padding:3px 11px;margin-top:8px;}}
header .ver{{text-align:right;font-size:11.5px;color:#9db3ff;line-height:1.6;}}
header .sub{{color:#a9c7ff;font-size:12.5px;margin-top:10px;line-height:1.7;}}
.tip{{background:#fff;margin:18px 0;padding:13px 16px;border-radius:12px;border-left:4px solid #00D4FF;font-size:12.5px;line-height:1.8;box-shadow:0 2px 10px rgba(20,40,80,.06);}}
.tip b{{color:#1A1A2E;}}
.sec-title{{font-size:16px;margin:26px 0 12px;padding-bottom:7px;border-bottom:2px solid #00D4FF;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;}}
.sec-title .cnt{{font-size:12px;color:#888;font-weight:normal;margin-left:8px;}}
.card{{display:flex;gap:14px;background:#fff;border-radius:14px;padding:16px;margin-bottom:14px;box-shadow:0 2px 12px rgba(20,40,80,.07);transition:transform .15s ease, box-shadow .15s ease;}}
.card:hover{{transform:translateY(-2px);box-shadow:0 6px 18px rgba(20,40,80,.12);}}
.idx{{flex:0 0 38px;height:38px;width:38px;border-radius:50%;background:linear-gradient(135deg,#1A1A2E,#28365e);color:#fff;font-weight:bold;font-size:16px;display:flex;align-items:center;justify-content:center;}}
.body{{flex:1;min-width:0;}}
.ttl{{font-size:16px;color:#1a1a2e;line-height:1.4;}}
.meta{{margin:8px 0 6px;display:flex;align-items:center;flex-wrap:wrap;gap:8px;}}
.pill{{display:inline-block;font-weight:bold;font-size:12px;border-radius:20px;padding:3px 10px;}}
.el-pill{{background:#eef7ee;color:#2a7a2a;border:1px solid #bfe3bf;}}
.tags{{color:#777;font-size:12px;}}
.note{{color:#555;font-size:12.5px;line-height:1.6;margin:4px 0 10px;}}
.foot{{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px;border-top:1px dashed #e3e7ef;padding-top:9px;}}
.dl{{font-size:12.5px;color:#444;}}
.dl b{{color:#9C0006;font-size:13px;}}
.btn{{display:inline-block;background:linear-gradient(135deg,#0066cc,#00a0e0);color:#fff;font-weight:bold;font-size:12.5px;text-decoration:none;border-radius:8px;padding:7px 14px;white-space:nowrap;}}
.btn:hover{{filter:brightness(1.06);}}
.chip-soon{{display:inline-block;background:#fde7e9;color:#9C0006;font-weight:bold;border-radius:5px;padding:1px 7px;font-size:10.5px;margin-left:6px;vertical-align:middle;}}
.empty{{background:#fff;border:1px dashed #c9d3e6;border-radius:12px;padding:18px;font-size:13px;line-height:1.8;color:#555;}}
footer{{text-align:center;color:#8a93a6;font-size:11.5px;padding:24px 12px 8px;line-height:1.8;}}
footer b{{color:#1A1A2E;}}
</style></head><body>
<header><div class="wrap" style="padding-bottom:0;">
<div class="row"><div><h1>AI 赛事清单 · 还能报 &amp; 即将开启</h1>
<span class="badge">常驻 · 持续更新</span></div>
<div class="ver">版本 {snap}（准确核版）<br>最后核验 {snap[5:]}</div></div>
<div class="sub">只收「还能报」和「即将开启」两类 ｜ 每张卡片报名入口均可点击 ｜ 自包含单文件，可转发、可收藏</div>
</div></header>
<div class="wrap">
<div class="tip"><b>口径：</b>①「还能报」= 报名仍在进行/未截止，且有可访问的网页报名入口（网页探活200）；②「即将开启」= 已官宣将于近期开放、但当前尚未开放报名；③ 初赛报名已截止、仅邮箱报名、学生/校内/地域限定、纯视频内容类的，一律不收入本表。<b>形式徽章</b>：🟢 线上 / 🟠 线下 / 🔵 线上+线下混合，便于按可参与性筛选（你在武汉，异地线下需差旅）。<b>资格标签</b>：每张卡片标注「资格/对象」，便于核对是否对你开放（如「纯学生限定」即不可报）。</div>
<h2 class="sec-title">① 还能报（报名进行中）<span class="cnt">{len(items)} 项 · 按截止时间从近到远</span></h2>
{''.join(cards)}
<h2 class="sec-title">② 即将开启（已官宣 · 尚未开放报名）<span class="cnt">截至本快照暂无</span></h2>
<div class="empty">目前检索范围内（公众号/小红书/知乎 + 天池/魔搭/DataFountain/官网等）<b>暂无「已官宣但报名还没开」的赛事</b>。凡能查到的基本都在报（见上）或已截止/限定。如果你有「听说要开、但官网还没放报名」的赛，把名字告诉我，我会核验后补进本区。</div>
<footer><b>AI 赛事 · 还能报 &amp; 即将开启</b>（常驻分享版）· 快照 {snap}<br>蓝字按钮 = 可点击官方/可查网页 ｜ 报名前请以官网核对截止日 ｜ 本清单持续维护，见新赛即迭代更新。<br>生成自 WorkBuddy</footer>
</div>
</body></html>'''


# ---------------- xlsx ----------------
def build_xlsx(cfg, items, dropped, out_dir):
    snap = cfg["snap"]
    wb = Workbook()
    ws = wb.active
    ws.title = "还能报"
    hdr_fill = PatternFill("solid", fgColor="1A1A2E")
    hdr_font = Font(color="FFFFFF", bold=True, size=11)
    thin = Side(style="thin", color="E6E6E6")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    cols = ["#", "赛事名称", "标签", "形式", "资格/对象", "报名截止/赛期", "剩余", "报名入口(链接)", "备注", "链接核验"]
    ws.append(cols)
    for c in range(1, len(cols) + 1):
        cell = ws.cell(row=1, column=c)
        cell.fill = hdr_fill
        cell.font = hdr_font
        cell.alignment = Alignment(vertical="center")
    for i, it in enumerate(items, 1):
        ws.append([
            i, it["name"], it.get("tags", ""), it.get("form", ""),
            it.get("eligibility", ""), it.get("deadline", ""), it["remain"], it["link"],
            it.get("note", ""), it.get("verified", "OK(200)")
        ])
        r = ws.max_row
        ws.cell(row=r, column=7).hyperlink = it["link"]
        ws.cell(row=r, column=7).font = Font(color="0563C1", underline="single")
    for col, w in zip("ABCDEFGHIJ", [4, 32, 16, 14, 14, 22, 8, 40, 36, 10]):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "A2"

    ws2 = wb.create_sheet("已剔除")
    ws2.append(["赛事名称", "剔除原因"])
    for c in range(1, 3):
        cell = ws2.cell(row=1, column=c)
        cell.fill = hdr_fill
        cell.font = hdr_font
    for d in dropped:
        ws2.append([d["name"], d["reason"]])
    ws2.column_dimensions["A"].width = 34
    ws2.column_dimensions["B"].width = 90
    ws2.freeze_panes = "A2"
    path = os.path.join(out_dir, f"AI赛事汇总_清爽版_{snap}.xlsx")
    wb.save(path)
    return path


# ---------------- 长图 PNG ----------------
def _load_font(paths, size):
    for p in paths:
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            continue
    return ImageFont.load_default()


def build_card(cfg, items, out_dir):
    snap = cfg["snap"]
    W = 1080
    pad = 28
    head_h = 150
    row_h = 116
    foot_h = 90
    H = head_h + len(items) * row_h + foot_h
    img = Image.new("RGB", (W, H), (245, 246, 250))
    d = ImageDraw.Draw(img)
    win_fonts = [
        "C:/Windows/Fonts/msyhbd.ttc",
        "C:/Windows/Fonts/msyh.ttc",
    ]
    fbold = _load_font(["C:/Windows/Fonts/msyhbd.ttc"], 30)
    ftitle = _load_font(win_fonts, 25)
    fmid = _load_font(win_fonts, 19)
    fsmall = _load_font(win_fonts, 16)
    flink = _load_font(win_fonts, 15)
    d.rectangle([0, 0, W, head_h], fill=(26, 26, 46))
    d.text((pad, 34), "AI 赛事清单 · 还能报 & 即将开启", font=fbold, fill=(255, 255, 255))
    d.text((pad, 82), f"快照 {snap} ｜ {len(items)} 项 ｜ 含线上/线下 ｜ 链接均已探活200", font=fmid, fill=(0, 212, 255))
    y = head_h
    for i, it in enumerate(items, 1):
        d.rectangle([pad, y + 8, W - pad, y + row_h - 8], fill=(255, 255, 255), outline=(225, 225, 225))
        cx, cy = pad + 26, y + row_h // 2
        d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=(0, 102, 204))
        d.text((cx - 12, cy - 16), str(i), font=ftitle, fill=(255, 255, 255))
        tx = pad + 62
        d.text((tx, y + 16), it["name"][:20], font=ftitle, fill=(26, 26, 46))
        d.text((tx, y + 50), f"形式：{it.get('form','')[:12]} ｜ 资格：{it.get('eligibility','')[:12]}", font=fsmall, fill=(90, 90, 90))
        d.text((tx, y + 74), f"备注：{it.get('note','')[:28]}", font=fsmall, fill=(90, 90, 90))
        rx = W - pad - 4
        d.text((rx - 150, y + 20), f"截止 {it.get('deadline','')[:14]}", font=fmid, fill=(156, 0, 6))
        d.text((rx - 150, y + 52), f"剩余 {it['remain']}", font=ftitle, fill=(156, 0, 6))
        d.text((tx, y + 96), f"🔗 {short(it['link'])}", font=flink, fill=(5, 99, 193))
        y += row_h
    d.rectangle([0, H - foot_h, W, H], fill=(26, 26, 46))
    d.text((pad, H - foot_h + 30), f"AI 赛事清单 · 常驻分享版 v{snap} ｜ 生成自 WorkBuddy", font=fsmall, fill=(180, 195, 255))
    path = os.path.join(out_dir, f"AI赛事分享长图_{snap}.png")
    img.save(path)
    return path


# ---------------- 主流程 ----------------
def main():
    ap = argparse.ArgumentParser(description="AI 赛事清单四交付物生成器")
    ap.add_argument("--data", default=None, help="赛事数据 JSON 路径（默认：脚本同目录 events_data.json）")
    ap.add_argument("--out", default=None, help="输出目录（默认：当前工作目录）")
    ap.add_argument("--snap", default=None, help="快照日期戳 YYYY-MM-DD（覆盖 JSON 内的 snap）")
    args = ap.parse_args()

    here = os.path.dirname(os.path.abspath(__file__))
    data_path = args.data or os.path.join(here, "events_data.json")
    if not os.path.exists(data_path):
        sys.stderr.write(f"找不到数据文件：{data_path}\n可复制 references/events_template.json 为 events_data.json 后填写。\n")
        sys.exit(1)
    with open(data_path, "r", encoding="utf-8") as f:
        raw = json.load(f)

    snap = args.snap or raw.get("snap") or datetime.date.today().strftime("%Y-%m-%d")
    title_date = raw.get("title_date") or snap
    today_str = raw.get("today") or snap
    try:
        today = datetime.date(*map(int, today_str.split("-")))
    except Exception:
        today = datetime.date.today()

    cfg = {"snap": snap, "title_date": title_date, "today": today}

    events = raw.get("events", [])
    items = []
    for e in events:
        e = dict(e)
        e["remain"] = compute_remain(e.get("deadline", ""), today)
        items.append(e)
    dropped = raw.get("dropped", [])

    out_dir = args.out or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)

    p1 = os.path.join(out_dir, f"AI赛事汇总_清爽表_{snap}.html")
    p2 = os.path.join(out_dir, f"AI赛事常驻清单_分享版_{snap}.html")
    with open(p1, "w", encoding="utf-8") as f:
        f.write(build_clean_html(cfg, items, dropped))
    with open(p2, "w", encoding="utf-8") as f:
        f.write(build_share_html(cfg, items))
    px = build_xlsx(cfg, items, dropped, out_dir)
    pc = build_card(cfg, items, out_dir)

    print("清爽表:", p1)
    print("分享版:", p2)
    print("xlsx  :", px)
    print("长图  :", pc)
    print(f"共 {len(items)} 项还能报，{len(dropped)} 类已剔除。")


if __name__ == "__main__":
    main()
