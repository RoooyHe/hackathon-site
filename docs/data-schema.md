# 数据标准（公开版）

## 发布门槛：核心 7 字段

| 字段 | 说明 |
|---|---|
| `identity.name` | 赛事名称，与第一源一致 |
| `identity.organizer` | 主办方，不能拿平台名冒充 |
| `identity.official_url` | T1 组织者源，或 T1P 平台官方活动页 |
| `time.registration_deadline` | 截止日期 |
| `time.deadline_kind` | 截止类型 |
| `time.start` | 开始日期 |
| `location.mode` | online / offline / hybrid |
| `location.city` | 线下/混合必填；线上可为空 |
| `contact.register_url` | 官方报名入口 |

> 名称、主办方是身份前提；其余为核心字段。结束时间、奖金、场馆、资格、赛道、赛程为可选，不阻塞发布。

## 字段状态

- `verified`：来源原文可查
- `confirmed_absent`：来源明确写“未公布 / 待定 / 线上无场地”
- `pending`：没找到，不发布

## 截止类型 `deadline_kind`

| 值 | 含义 |
|---|---|
| `registration` | 报名截止 |
| `submission` | 作品提交截止 |
| `project_call` | 征集截止 |
| `platform_close` | 平台报名关闭（可能等于活动结束） |
| `rolling` | 滚动 / 额满即止 |
| `multiple` | 多赛段 / 多赛道，见赛程 |

## 第一源分级

| 级别 | 定义 | 发布 |
|---|---|---|
| T1 | 组织者官网 / 官方账号 / 官方仓库 | 可以 |
| T1P | 平台托管的官方活动页，平台是发布通道 | 可以 |
| T2 | 聚合站 / 日历 / 转载 / 非主办方账号 | 不可以，只做线索 |

规则：

1. 有 T1 时必须用 T1，平台页降为 `source_url`
2. 没有 T1、但平台是发布通道，用 T1P
3. T2 不写进 `official_url`
4. 平台 `created_at` / `publish_at` 只作为 `source_published_at` 元数据，不展示成赛事开始时间

## 多赛段 / 多城市 / 多赛道

不压平：

```json
{
  "time": {
    "start": "2026-10-24",
    "end": "2026-10-31",
    "deadline": "2026-10-20",
    "deadline_kind": "registration",
    "schedule": [
      {"stage": "初赛", "start": "2026-10-24", "mode": "online"},
      {"stage": "决赛", "start": "2026-10-30", "city": "杭州", "venue": "..."}
    ],
    "deadlines": [
      {"kind": "track_submission", "scope": "赛道A", "at": "2026-10-28"}
    ]
  },
  "location": {
    "mode": "hybrid",
    "city": "杭州",
    "cities": ["杭州", "宁波", "温州"],
    "venue": "..."
  },
  "tech": {"tracks": ["AI", "AI Agent"]}
}
```

核心只取一个关键截止；没有就 `multiple` + “见赛程”。

## 分类

站内 11 个领域：

艺术/创意、AI/大模型、硬件/具身、游戏、Web/开发者工具、区块链/Web3、企业/商业、健康/医疗、教育/学生、社会公益、安全

多标签：领域最多 4 个，赛道最多 8 个。只按名称、一句话、平台 tags/tracks 命中；没有命中就留空，不硬塞。
