# 黑客松.com

> 全球黑客松 / AI 赛事的公开数据层：把分散在主办方官网、公众号和平台上的活动，整理成**可搜索、可核验、可被 Agent 直接调用**的结构化数据。

**给谁用**：参赛者按截止时间找赛；主办方让赛事被准确收录；开发者 / AI Agent 直接读 JSON。

**凭什么可信**：第一源分 T1 / T1P / T2，只发布 T1 / T1P；核心 7 字段逐项核验；找不到就留空，不猜；每日更新。

**现在是什么状态**：Beta，持续补来源和覆盖。当前对外发布数量以 <https://黑客松.com/api/cards.json> 的 `events.published` 为准，本文不写死数字。

[网站](https://黑客松.com) · [开源仓库](https://atomgit.com/hackathon-com/hackathon-site) · [数据接口](https://黑客松.com/api/search.json) · [参与共建](CONTRIBUTING.md)

![黑客松.com 首页](assets/screenshot-home.png)

## 30 秒看懂

| 问题 | 回答 |
|---|---|
| 这是什么 | 全球黑客松 / AI 赛事的结构化索引，不是报名中介 |
| 给谁用 | 参赛者、主办方、开发者、AI Agent |
| 数据从哪来 | 主办方官网 / 官方账号 / 平台官方活动页；聚合站只做线索 |
| 为什么能信 | 每条公开赛事尽量链回第一源；字段有 `verified` / `confirmed_absent` / `pending` 状态 |
| 怎么用 | 网页搜索，或直接 GET 公开 JSON；无需鉴权 |
| 怎么共建 | 提 Issue、纠错、补来源；会 Git 可以 Fork + PR |

## 我们不做

- 不做报名中介，不赚信息差
- 不承诺获奖、名额或内推
- 不把聚合站 / 转载 / 猜测写成事实
- 不为了数量放宽发布门槛

## 评审 / 平台快速看

- **代码托管**：<https://atomgit.com/hackathon-com/hackathon-site>（AtomGit，底层 GitCode）
- **许可证**：代码 MIT；公开数据 CC BY 4.0
- **官网首页**：<https://黑客松.com>，首页和页脚均有本仓库链接
- **公开数据**：
  - <https://黑客松.com/api/search.json>
  - <https://黑客松.com/api/cards.json>
  - <https://黑客松.com/api/verification.json>
- **数据口径**：[docs/data-schema.md](docs/data-schema.md)
- **API 说明**：[docs/api.md](docs/api.md)
- **架构与边界**：[docs/architecture.md](docs/architecture.md)
- **路线图**：[docs/roadmap.md](docs/roadmap.md)
- **维护者手册**：[docs/maintainer-playbook.md](docs/maintainer-playbook.md)
- **一页纸 / 合作速览**：[docs/project-one-pager.md](docs/project-one-pager.md)
- **品牌素材 / 头像**：[docs/brand-assets.md](docs/brand-assets.md)

## 当前状态

- 状态：**Beta，持续建设中**
- 已有：赛事索引、字段核验、静态 JSON API、分享卡、MCP / Skill 方向
- 正在补：更多来源、弱重复合并、低置信分类复核、覆盖率统计
- 生产部署：Cloudflare Workers（当前）
- AtomGit 侧：代码托管 + 公开文档；生产数据由私有管线核验后同步，Pages 静态部署尚未接入

## 数据原则

发布只要求 7 个核心字段：

1. 赛事名称
2. 主办方
3. 第一源链接
4. 报名截止 + 截止类型
5. 开始时间
6. 形式 + 城市
7. 报名入口

结束时间、奖金、场馆、资格、赛道、赛程都是可选字段：有就展示，没有不阻塞发布。

字段状态：

- `verified`：来源原文可查
- `confirmed_absent`：来源明确写“未公布 / 待定 / 线上无场地”
- `pending`：没找到，不发布

第一源分级：

| 级别 | 含义 | 能否发布 |
|---|---|---|
| T1 | 组织者官网 / 官方账号 / 官方仓库 | 能 |
| T1P | 平台托管的官方活动页（Unstop / DoraHacks / AtomGit / Devpost） | 能 |
| T2 | 聚合站 / 日历 / 转载 / 非主办方账号 | 不能，只做线索 |

详见 [docs/data-schema.md](docs/data-schema.md)。

## 仓库结构

```text
index.html / about.html / contribute.html / transparency.html   静态站点页面
api/                  公开 JSON 数据（search / closing / cards / verification）
docs/                 数据标准、API、部署、路线图、维护者手册
.github/              Issue / PR 模板
contrib/              社区工具索引
```

> 本仓库是**公开共建仓**：只放站点源码、公开文档和公开数据。
> 抓取管线、内部事实库、部署密钥和未核验数据在私有仓，不在这里。

## 快速使用

公开 JSON，无需鉴权：

```bash
curl https://黑客松.com/api/search.json
curl https://黑客松.com/api/closing.json
curl https://黑客松.com/api/cards.json
curl https://黑客松.com/api/verification.json
```

字段说明见 [docs/api.md](docs/api.md)。

## 本地开发

```bash
# 只改静态页面 / API 展示时
python3 -m http.server 8080 -d site
# 打开 http://localhost:8080
```

完整数据管线在私有仓运行；本仓不包含抓取器、内部数据源和密钥。

## 部署

- 当前生产：Cloudflare Workers，见 [docs/deploy-cloudflare.md](docs/deploy-cloudflare.md)
- AtomGit Pages：尚未接入，所需信息清单和接入步骤见 [docs/deploy-atomgit.md](docs/deploy-atomgit.md)

## 一起共建

这个项目按“公开共建”设计。你可以：

- 提赛事源：官方链接 + 关键字段
- 纠错：条目链接 + 哪个字段 + 正确值 + 来源
- 提需求 / 许愿：功能、工作台、数据口径
- 分享现成工具：仓库 / 链接 / 解决什么问题
- 提 PR：前端、文档、API、测试、可访问性
- 做 maintainer：认领一个模块，长期维护

入口：

- [CONTRIBUTING.md](CONTRIBUTING.md)
- [Issues](https://atomgit.com/hackathon-com/hackathon-site/issues)
- [docs/roadmap.md](docs/roadmap.md)
- [docs/maintainer-playbook.md](docs/maintainer-playbook.md)（维护者审核/合并）

## License

- 代码与 schema：MIT，见 [LICENSE](LICENSE)
- 公开数据：CC BY 4.0，见 [LICENSE-DATA](LICENSE-DATA)

引用请注明“黑客松.com”。
