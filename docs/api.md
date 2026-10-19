# 公开 JSON API

无需鉴权，静态文件，适合脚本 / Agent / 小程序读取。

Base URL：`https://黑客松.com`

| 端点 | 内容 |
|---|---|
| `/api/search.json` | 对外发布赛事（`publish_ready=true`） |
| `/api/closing.json` | 14 天内截止 |
| `/api/cards.json` | 对外数字卡：发布数、主库数、城市数、订阅数 |
| `/api/verification.json` | 全库字段核验状态与缺失字段 |
| `/api/transparency.json` | 透明度统计 |

## 示例

```bash
curl https://黑客松.com/api/search.json
curl https://黑客松.com/api/closing.json
curl https://黑客松.com/api/cards.json
```

## `search.json` 字段

| 字段 | 说明 |
|---|---|
| `id` | 记录 ID |
| `name` | 名称 |
| `organizer` | 主办方 |
| `url` | 官方/第一源链接 |
| `deadline` | 截止时间 |
| `deadline_kind` | 截止类型 |
| `start` / `end` | 开始/结束 |
| `mode` | online / offline / hybrid |
| `city` | 城市 |
| `country` | cn / overseas |
| `prize` | 奖金（可选） |
| `lifecycle` | recruiting / ongoing / closed / ended |
| `confidence` | high / medium |
| `verification.publish_ready` | 是否通过发布门槛 |
| `tracks` / `domains` / `tags` | 分类 |
| `answer` | 一句话摘要 |

## 缓存

- `api/*.json`：短缓存，建议 5–15 分钟
- HTML：短缓存
- 需要实时数据时加时间戳参数绕过缓存

## 许可

公开数据 CC BY 4.0，引用请注明“黑客松.com”并附链接。
