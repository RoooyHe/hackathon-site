# 工具 / 工作台贡献区

这里放社区贡献的黑客松相关工具、模板、脚本、工作台。

## 30 秒提交（不需要 Git）

不想碰 Git，直接把下面这段发群/私聊/Issue：

```text
【工具】名称
【链接或 zip】
【谁用】选手 / 主办方 / 教师 / 开发者
【解决什么问题】一句话
【License】MIT / Apache-2.0 / 其他
【怎么署名】名字 + 链接
【是否愿意长期维护】是 / 否
```

维护者会建 `contrib/<工具名>/`、补 README、写 `Co-authored-by`，合并后加进 `CONTRIBUTORS.md`。

## 三种贡献方式

| 方式 | 适合谁 | 要做什么 |
|---|---|---|
| 群消息 / Issue | 所有人 | 发赛事源、纠错、需求、工具链接 |
| 发 zip / 链接 | 不想碰 Git 的人 | 填上面 7 行，维护者代传 |
| Fork + PR | 会 Git / 用 Agent 的人 | 自己保留提交记录 |

## 先登录

AtomGit 的代码/PR 页面底层是 GitCode。Fork、上传、合并请求都需要先登录 GitCode/AtomGit；看到登录页不是 404，先登录再操作。

## 不需要主仓写权限

主仓 `main` 只允许维护者合并。普通贡献者有两种方式：

### 方式 A：Fork + Pull Request（推荐，保留你的提交记录）

1. 打开 <https://atomgit.com/hackathon-com/hackathon-site>
2. 点右上角 **Fork**，派生到你自己的账号
3. 在你的 fork 里新建目录：

   ```text
   contrib/<工具名>/
   ```

4. 上传代码、README、截图、License
5. 打开 GitCode 的合并请求页（需要登录 GitCode/AtomGit）：
   `https://gitcode.com/hackathon-com/hackathon-site/merge_requests/new?source_branch=contrib/<工具名>`
   - 源：你的 fork 分支
   - 目标：`hackathon-com/hackathon-site:main`
6. 在 PR 里写清：谁用、解决什么问题、怎么跑、License

### 方式 B：把 zip / 仓库链接发给维护者

如果不想走 Git：

- 把 zip、README、截图、仓库链接发维护者
- 维护者建 `contrib/<工具名>/`，提交里写 `Co-authored-by: 你的名字`
- 合并后把你加进 `CONTRIBUTORS.md`

## 一个工具需要带什么

```text
contrib/<工具名>/
  README.md       为什么做、谁用、怎么跑、截图
  LICENSE         许可（MIT / Apache-2.0 / 其他）
  src/            源码
  demo/           可选：截图或演示链接
```

README 最少写清：

1. 解决哪一个具体动作
2. 怎么安装 / 运行
3. 数据从哪来（必须走公开 API）
4. 不做什么（隐私、爬虫、绕过官方报名）
5. 谁维护

## 不能提交

- Token、Cookie、私钥、部署凭据
- 参赛者/教师/学生的个人信息
- 未授权的第三方数据或图片
- 把未核验赛事写成事实

## 评审

- 一个 PR 只加一个工具
- 维护者检查：可运行、License、隐私、是否依赖公开 API
- 通过后合并，贡献者进 `CONTRIBUTORS.md`
- 工具出问题，原作者优先修；长期不维护的，维护者可标记 `unmaintained`
