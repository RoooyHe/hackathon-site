# 参与共建

感谢参与黑客松.com。这个项目的目标不是“多一个赛事列表”，而是做一个**来源可追、字段可核、机器可读**的公开赛事信息层。

## 你可以贡献什么

### 不需要写代码

- **赛事源**：主办方官网 / 官方公众号 / 官方平台活动页
- **纠错**：条目链接 + 哪个字段 + 正确值 + 来源
- **需求 / 许愿**：你希望网站、数据、工作台变成什么样
- **现成工具**：仓库或链接 + 解决什么问题 + 是否愿意一起维护
- **试用反馈**：页面、搜索、移动端、API
- **内容**：赛后复盘、作品链接、使用场景

### 写代码

- 前端、可访问性、移动端
- 文档、示例、测试
- 公开 API / Schema / MCP / Skill
- 来源适配器（只提交公开、可复核的来源）

## 提 Issue

请尽量写清：

1. 影响页面 / 接口 / 数据条目
2. 复现步骤、实际结果、期望结果
3. 官方来源链接或截图
4. 是否愿意提交修复
5. 是否涉及隐私、安全或数据口径

模板：

- 赛事源：`.github/ISSUE_TEMPLATE/event-source.yml`
- 数据纠错：`.github/ISSUE_TEMPLATE/data-correction.yml`
- 功能 / 许愿：`.github/ISSUE_TEMPLATE/feature.yml`
- 工具共建：`.github/ISSUE_TEMPLATE/tool-proposal.yml`

## 当前维护模式

贡献者只负责提交，合并由维护者做；主仓 `main` 不开放直接写。新 Issue/PR **48 小时内首次回应**，7 天未动标 stale；审核节奏和检查清单见 [docs/maintainer-playbook.md](docs/maintainer-playbook.md)。

## 提 PR（AtomGit 底层是 GitCode）

- 仓库：`https://atomgit.com/hackathon-com/hackathon-site`
- Fork：`https://gitcode.com/hackathon-com/hackathon-site/fork`
- 合并请求：`https://gitcode.com/hackathon-com/hackathon-site/merge_requests/new?source_branch=<你的分支>`
- 以上 Fork/PR 页面需要先登录 GitCode/AtomGit



- 一个 PR 只解决一个问题
- 不提交凭据、令牌、个人信息、内部事实库
- 不把未核验内容写成事实
- 数据改动附来源；代码改动附测试或复现步骤
- 页面改动说明桌面端和移动端影响
- 新工具先开 Issue 对齐范围，再写代码

## 数据规则

- 公开赛事必须有来源链接
- 第一源分 T1 / T1P / T2；T2 只做线索，不进 `official_url`
- 核心 7 字段：名称、主办方、第一源、报名截止 + 类型、开始、形式 + 城市、报名入口
- 找不到的字段留空，不猜
- 截止时间必须区分：报名截止 / 提交截止 / 征集截止 / 平台报名关闭 / 滚动报名

详见 [docs/data-schema.md](docs/data-schema.md)。

## 工具共建

不知道怎么上传？看 [contrib/README.md](contrib/README.md)：可以 Fork + PR，也可以把 zip/仓库链接发给维护者代传。

欢迎分享现成工具，也欢迎认领一个新工具。先开 `tool-proposal` Issue，写清：

- 谁用
- 最小版本解决哪一个动作
- 数据从哪来（必须走公开 API）
- 谁维护
- 许可和隐私边界

通过范围评审后再写代码；一个工具一个仓库或一个独立目录，不和主站强耦合。

## 许可

- 代码与 schema：MIT
- 公开数据：CC BY 4.0
- 提交 PR 即表示你同意按对应许可发布你的贡献；第三方素材请确认授权
