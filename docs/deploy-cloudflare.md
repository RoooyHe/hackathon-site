# 部署到 Cloudflare Workers（当前生产）

当前线上 `https://黑客松.com` 由 Cloudflare Workers 提供静态站点。

## 前置

- Node.js 18+
- 项目根目录已安装 `wrangler`
- Token 只放本机用户目录，不提交到仓库

推荐 Token 文件：

```text
C:\Users\<you>\.atomcode\cf-api-token.txt
```

或环境变量：

```text
CLOUDFLARE_API_TOKEN
```

## 配置

`tools/hackathonscraper/wrangler.toml`：

- Worker 名：`divine-base-ca47`
- 入口：`subscribe_worker.js`
- 静态资源目录：`../../site`

## 部署

```bat
cd /d D:\MASE\黑客松.com\tools\hackathonscraper
deploy_cf.cmd
```

脚本会读取 Token，执行：

```text
node node_modules\wrangler\bin\wrangler.js deploy --config wrangler.toml
```

## 部署后验证

1. `https://黑客松.com/` 返回 200
2. `https://黑客松.com/api/cards.json` 可解析
3. `cards.json.events.published` 与 `site/api/cards.json` 一致
4. 抽查一条新发布记录，链接能打开官方页

## 回滚

- Cloudflare 控制台 → Workers → 版本 → 选择上一版本重新部署
- 或 `wrangler rollback`

## 注意

- 不把 Token 写进 `wrangler.toml`、脚本或仓库
- 部署前先跑 `check_facts.mjs`，避免把未核验数据发上线
- 公开仓不包含 `deploy_cf.cmd` 的 Token 路径和内部部署配置
