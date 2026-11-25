# 赛博 GEO · 诊断 Pro（中文说明）

> 贡献者：**杨博**（Atom ID：[happyhouse](https://atomgit.com/happyhouse) · GitHub：[firecangshu](https://github.com/firecangshu)）· License：MIT

按次付费的 **AI 搜索品牌可见度诊断** Skill 资产包：三层诊断 + 竞品横评 + 修复物料包 + HTML 报告。

## 三层诊断

1. **技术可读取性**：18 项检测（robots / llms.txt / sitemap / 结构化数据 / 分页 / 规范链接…）；
2. **AI 推荐探测**：5 类用户意图 × 多轮提问，看品牌被推荐的频次与位置；
3. **归因**：钢人论证四象限（技术 / 内容 / 权威 / 时机），给出可执行的修复清单。

## 资产分级（防泄露）

- **免费版**：检测读数与结论概要；
- **付费部分**：评分公式 / 基准表 / 归因细节只在服务端（发布包排除 `server/`）。

## 文件导览

```text
cyber-geo-pro/
├── SKILL.md                     # skill 主说明（诊断流程 / 输出契约）
├── readme.md                    # 上游原版说明
├── README.zh-CN.md              # 本文件（中文导览）
├── LICENSE                      # MIT（版权人：杨博）
├── changelog.md                 # 版本记录（v1.5.1）
├── references/
│   ├── api-contract.md          # 付费 API 契约（无凭证 402 → 支付激活）
│   ├── backend-deploy.md        # 服务端部署边界
│   └── freemium-split.md        # 免费/付费资产切分（防泄露清单）
└── scripts/
    ├── geo_api_client.py        # 诊断 API 客户端
    └── test_client_a2m.py       # 客户端自测
```

---

*收录于黑客松.com 开源仓 `contrib/` 贡献区 · 2026-11-25。原仓：[firecangshu/cyber-geo-pro](https://github.com/firecangshu/cyber-geo-pro)（v1.5.1）。*
