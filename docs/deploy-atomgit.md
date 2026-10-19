# 在 AtomGit 上部署 / 托管

## 当前真实状态

- 代码托管：AtomGit `hackathon-com/hackathon-site`
- AtomGit CI：`.atomgit/workflows/hackathon-pipeline.yml`，每天跑一次数据管线
- **AtomGit Pages：尚未接入**
- 当前生产站点：Cloudflare Workers，见 [deploy-cloudflare.md](deploy-cloudflare.md)

所以现在仓库里“能在 AtomGit 上跑”的只有数据管线 CI，不是站点部署。

## 目标结构

```text
AtomGit 公开仓（hackathon-site）
  ├─ site/              静态站点源码
  ├─ api/               构建后的公开 JSON（search/closing/cards/verification）
  ├─ docs/              本文档
  └─ .github / .atomgit  CI
```

私有仓负责抓取、核验、内部数据；只把通过审计的公开数据同步到公开仓。

## 接入 AtomGit Pages 需要补齐的信息

- Pages 入口：项目设置里的 Pages / 静态站点入口
- 构建命令：当前无构建，直接发布 `site/`
- 输出目录：`site`
- 自定义域名：`黑客松.com`（DNS 与证书）
- 环境变量 / Secrets：部署令牌只放私有仓或平台 Secrets，不写进仓库
- 缓存策略：`/api/*.json` 短缓存，HTML 短缓存
- 回滚：保留最近一次可部署 commit / artifact

## 接入步骤（平台界面为准）

1. 在 AtomGit 项目设置中启用 Pages / 静态站点
2. 选择分支 `main`，输出目录 `site`
3. 构建命令留空（纯静态）或写 `echo "static site"`
4. 绑定自定义域名，按平台提示配置 DNS
5. 部署后验证：
   - `https://<domain>/` 返回 200
   - `https://<domain>/api/cards.json` 可解析
   - `cards.json.events.published` 与主库一致

## 公开仓与私有仓的边界

公开仓只放：

- 站点源码、文档、公开 API 产物
- Issue / PR 模板
- 许可证

不放：

- 抓取器、内部事实库、未核验数据
- 部署令牌、订阅数据、个人资料
- 内部运营/成本/关系文档

## 待办

- [ ] AtomGit Pages 是否支持纯静态目录，确认入口
- [ ] 公开仓 README 与仓库地址统一（当前 remote 与页面链接不一致）
- [ ] 增加部署后自动验证 workflow
