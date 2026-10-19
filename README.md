# 黑客松.com

> 一个开放共建的黑客松 / AI 赛事信息层：来源可追、字段可核、机器可读。

- 网站：<https://黑客松.com>
- 代码托管：<https://atomgit.com/MIZONGClass/hackathon-site>
- 数据接口：<https://黑客松.com/api/search.json>
- 当前对外发布数量：以 <https://黑客松.com/api/cards.json> 的 `events.published` 为准，本文不写死数字

## 是什么

黑客松.com 把分散在各平台、主办方官网和公众号里的黑客松 / AI 赛事，整理成可搜索、可核验、可被 AI 调用的结构化数据。

我们不做报名中介，不赚信息差，不承诺获奖或名额。每条公开赛事都尽量链回第一信息源；找不到的字段留空，不猜。

## 当前状态

- 状态：**Beta，持续建设中**
- 已有：赛事索引、字段核验、静态 JSON API、分享卡、MCP / Skill 方向
- 正在补：更多来源、弱重复合并、低置信分类复核、覆盖率统计
- 生产部署：Cloudflare Workers（当前）
- AtomGit 侧：代码托管 + 数据管线 CI；Pages 静态部署尚未接入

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
site/                 静态站点源码与公开 JSON API
docs/                 部署、数据标准、API、路线图
.github/              Issue / PR 模板
api/                  构建后的公开数据（部署时生成或同步）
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
- [Issues](https://atomgit.com/MIZONGClass/hackathon-site/issues)
- [docs/roadmap.md](docs/roadmap.md)
- [docs/maintainer-playbook.md](docs/maintainer-playbook.md)（维护者审核/合并）

## License

- 代码与 schema：MIT，见 [LICENSE](LICENSE)
- 公开数据：CC BY 4.0，见 [LICENSE-DATA](LICENSE-DATA)

引用请注明“黑客松.com”。
