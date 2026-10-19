# 维护者手册（当前模式）

## 当前维护模式

- 贡献者：只负责提交，不直接写主仓
- 维护者：负责审核、合并、署名
- 主仓 `main`：只允许维护者合并
- 不开放直接写权限；等盘子大了再邀请 co-maintainer
- `main` 已于 2026-10-19 开启分支保护：owner 可 push/merge；developers / committers / maintainers 均不可。以后邀请 co-maintainer 时，再把对应角色加进 `merger`

## 贡献者怎么提交

1. **赛事源 / 纠错 / 需求**：Issue 模板
2. **工具 / 工作台**：
   - 有自己仓库：给链接，维护者在 `contrib/` 加索引
   - 没仓库：Issue 附 zip，维护者建 `contrib/<tool>/`
3. **会 Git 的人**：Fork + PR，可选，不是默认

## 维护者节奏

| 频率 | 动作 |
|---|---|
| 每天 | 看一次 `contribution-review.json`；新 Issue/PR 48 小时内首次回应 |
| 每周 | 一次合并窗口；更新 `CONTRIBUTORS.md`；清理 stale |
| 每次合并 | 跑检查、确认许可/隐私/来源、写 co-authored-by |

审核队列由 `tools/maintainer_review.py` 写入：

```text
知识库/S1-数据/ledger/contribution-review.json
```

### 审核队列怎么读（2026-10-19 修正）

旧版从仓库 HTML 正则抓 `open_issues_count` / `open_merge_requests_count`。这两个数是**仓库元数据缓存**，实测页面写 5 issues / 6 MR，GitCode API 当时实际只有 0 issues / 1 MR——拿它当审核依据会凭空多出 10 个待办。

现在改为读 GitCode API v5 的**真实 open 列表**：

```bash
cd D:\MASE\黑客松.com
python3 tools\maintainer_review.py --apply            # 轻量：只读列表
python3 tools\maintainer_review.py --details --apply  # 加读每个 PR 的文件列表
```

`--details` 会额外标：

- `unrelated_scope`：改动顶层目录不在 `data/ site/ tools/ docs/ contrib/` 内（例如整包 `workspace/`）
- `large_change`：新增 + 删除 ≥ 2000 行
- `no_description`：PR 模板没填实质内容
- `no_first_response_48h`：48 小时无人回复
- `stale_7d`：7 天没动

响应时限：新 Issue/PR **48 小时内首次回应**；7 天未动标 stale。

### 审核记录

#### 2026-10-19 · PR #1

- 152 个文件、+21,575 行，全部在 `workspace/`；个人 AI 工作台方案、源码和内部计划
- flags：`unrelated_scope`、`large_change`、`no_description`
- 内容含本机绝对路径（`E:\...`、`C:\Users\...`），不适合公开数据仓；未发现 token/私钥
- 结论：**关闭，不合并**；建议单独建仓，或改成 `contrib/<tool>/README.md + LICENSE + 外链` 的小 PR
- 关闭后 API 复核：0 open Issue、0 open MR，队列 `clear`

#### 2026-10-19 · PR #2（合并路径验证）

- 改动：`docs/maintainer-playbook.md` 一行，把硬编码 `D:\MASE\黑客松.com` 改为 `<实例根目录>`
- 路径：分支 push → API 创建 PR #2 → API 合并（`merged=true`，sha `072399f`）→ 回读主分支内容 → 删除源分支
- 结论：`main` 已开启保护，owner 仍能走完“分支 → PR → 合并 → 回读 → 清理”；不是只验证上传

## 合并检查清单

- [ ] 不是重复提交
- [ ] 有 README：谁用、解决什么、怎么跑
- [ ] 有 License
- [ ] 没有 token / cookie / 私钥 / 个人信息
- [ ] 没有未授权素材
- [ ] 数据走公开 API，不复制内部事实库
- [ ] 工具能跑 / 页面能开
- [ ] 署名方式确认
- [ ] 合并后更新 `CONTRIBUTORS.md`

## 怎么代传工具

```bash
git checkout -b contrib/<tool-slug>
mkdir -p contrib/<tool-slug>
# 放入源码、README、LICENSE、截图
git add contrib/<tool-slug>
git commit -m "feat(contrib): add <tool> (co-authored-by: <name>)"
git push origin contrib/<tool-slug>
```

然后在 GitCode 开合并请求：

```text
https://gitcode.com/MIZONGClass/hackathon-site/merge_requests/new?source_branch=contrib/<tool-slug>
```

## 不做什么

- 不自动合并陌生代码
- 不给贡献者主仓写权限
- 不承诺“所有需求都做”
- 不把未核验赛事写成事实
- 不在公开 Issue 讨论安全漏洞和个人信息

## 以后开放 co-maintainer

满足以下再开放：

1. 连续贡献 3 次以上，质量稳定
2. 熟悉数据/隐私/许可边界
3. 有明确负责模块
4. 由现有维护者邀请，不公开申请

开放后也只给对应目录/模块权限，不给整个主仓。
