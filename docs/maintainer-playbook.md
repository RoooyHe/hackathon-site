# 维护者手册（当前模式）

## 当前维护模式

- 贡献者：只负责提交，不直接写主仓
- 维护者：负责审核、合并、署名
- 主仓 `main`：只允许维护者合并
- 不开放直接写权限；等盘子大了再邀请 co-maintainer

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
