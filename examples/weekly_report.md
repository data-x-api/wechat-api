# 公众号增量周报：每周自动拿到一批公众号的新文章和阅读数

给一份公众号名单，[`weekly_report.py`](weekly_report.py) 取出这些号**自上次运行以来**新发的文章：发布时间、标题、链接、头条还是次条，
再给每篇取此刻的阅读、点赞、推荐（在看）、分享、收藏、评论数，写成一份 Markdown 周报和一份 CSV。设成每周定时跑，每周一份；
下一次只取上一次之后的新文章，同一篇不会再算一次钱。

只用 Python 标准库（3.9 以上），和同目录的 `dataxapi.py` 放在一起就能跑。不用扫码、不用公众号后台，只要一把 DataXAPI Key。

## 跑一次

```bash
export DATAXAPI_API_KEY=dx_...        # 在 https://dataxapi.com/zh/console/keys/?ref=recipe-wechat-weekly 建一把
printf '36氪\n人人都是产品经理\ngh_13c97ab93ce8\n' > accounts.txt   # 一行一个号：名字或 gh_ 开头的原始编号
python3 weekly_report.py accounts.txt          # 只报价，不调用
python3 weekly_report.py accounts.txt --yes    # 真跑
```

结果在 `wechat-weekly/` 下：`2026-12-10-2058.md`（周报）、同名 `.csv`（用 Excel 打开不乱码），和 `state.json`（记每个号上次取到哪、
名字对应的编号、没补完的号已经报过哪些文章）。别删 `state.json`，删了下次会重新从 7 天前取。

| 参数 | 默认 | 说明 |
|---|---|---|
| `--max-spend` | `1` | 本轮最多花多少美元。到了就停，剩下的文章照样列出、标明“没读数” |
| `--max-pages` | `3` | 每个号最多翻几页文章列表（一页是几次推送的全部文章，常见 10 篇左右） |
| `--no-metrics` | 关 | 只列新文章，不取阅读数，每篇省 $0.02 |
| `--days N` | 不设 | 不看上次运行时间，固定取最近 N 天（第一次运行不设时取 7 天） |
| `--out-dir` | `wechat-weekly` | 周报、CSV 和状态文件放哪 |

## 每轮花多少

三个接口都是 $0.02 一次，失败不扣费：

- 每个号每页文章列表 1 次（[文章列表](https://dataxapi.com/zh/apis/wechat_mp/accounts/articles/list/?ref=recipe-wechat-weekly)）；
- 每篇新文章读数 1 次（[文章阅读数](https://dataxapi.com/zh/apis/wechat_mp/articles/metrics/?ref=recipe-wechat-weekly)，加 `--no-metrics` 就不取）；
- 按名字填的号，第一次多 1 次找编号（[公众号查找](https://dataxapi.com/zh/apis/wechat/accounts/search/?ref=recipe-wechat-weekly)），之后记在 `state.json` 里不再花。

所以**每轮约 $0.02 ×（号数 + 新文章篇数）**，发得多要翻页的号再加页数。2026-12-10 实测（价格按当天价目）：

| 号的发文节奏 | 一周新文章 | 一轮调用 | 一轮花费 |
|---|---|---|---|
| 每天一次推送、每次 3～4 篇 | 27 篇 | 列表 1 次 + 读数 27 次 | $0.56 |
| 两三天一篇 | 3 篇 | 列表 1 次 + 读数 3 次 | $0.08 |
| 新闻号，一天 20 篇上下 | 约 140 篇 | 列表约 14 页 + 读数 140 次 | 约 $3；加 `--no-metrics` 只列文章约 $0.28 |

那次真跑的是上表三个号（两个按名字填），`--max-spend 0.8`：调用 40 次、花了 $0.80，到上限停下，新闻号有 27 篇没读数；
紧接着再跑一次，三个号都没有新文章，调用 3 次、花了 $0.06。

想控制花费：调低 `--max-spend`；新闻号用 `--no-metrics` 单独一份名单；或在[控制台的 API Key 页](https://dataxapi.com/zh/console/keys/?ref=recipe-wechat-weekly)
给这把 Key 设“每月上限”，到了接口直接拒绝，不会多扣。每次调用实际扣了多少都在返回的 `meta.billing.amount` 里，脚本最后打印本轮实际花费。

## 周报长什么样

2026-12-10 真跑的输出，号名、标题和链接已遮掉，数字是原样：

```markdown
# 公众号周报 2026-12-10

60 篇新文章，调用 40 次，花费 $0.80。

## 号 A（27 篇）

| 发布时间 | 标题 | 位置 | 阅读 | 点赞 | 推荐 | 分享 | 收藏 | 评论 |
|---|---|---|---|---|---|---|---|---|
| 2026-12-09 23:54 | [文章标题 1](https://mp.weixin.qq.com/s?__biz=…) | 头条 | 10万+ | 1408 | 1182 | 1834 | 203 | 42 |
| 2026-12-09 23:54 | [文章标题 2](https://mp.weixin.qq.com/s?__biz=…) | 第 2 条 | 5019 | 73 | 42 | 377 | 134 | 1 |
| 2026-12-09 23:54 | [文章标题 3](https://mp.weixin.qq.com/s?__biz=…) | 第 3 条 | 483 | 2 | 1 | 5 | 1 | 0 |
| 2026-12-08 23:10 | [文章标题 5](https://mp.weixin.qq.com/s?__biz=…) | 头条 | 95520 | 1571 | 692 | 11953 | 1279 | 99 |
| …（另 23 篇） | | | | | | | | |

## 号 B（3 篇）

| 发布时间 | 标题 | 位置 | 阅读 | 点赞 | 推荐 | 分享 | 收藏 | 评论 |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 17:00 | [文章标题 6](https://mp.weixin.qq.com/s?__biz=…) | 头条 | 40410 | 685 | 357 | 828 | 58 | 16 |
| 2026-12-09 11:27 | [文章标题 7](https://mp.weixin.qq.com/s?__biz=…) | 头条 | 10万+ | 4077 | 1286 | 5832 | 898 | 206 |
| 2026-12-07 18:29 | [文章标题 8](https://mp.weixin.qq.com/s?__biz=…) | 头条 | 10万+ | 1218 | 604 | 1227 | 76 | 10 |

## gh_…（30 篇）

| 发布时间 | 标题 | 位置 | 阅读 | 点赞 | 推荐 | 分享 | 收藏 | 评论 |
|---|---|---|---|---|---|---|---|---|
| 2026-12-10 20:28 | [文章标题 9](https://mp.weixin.qq.com/s?__biz=…) | 头条 | 77975 | 690 | 260 | 5545 | 472 | 10 |
| 2026-12-10 19:23 | [文章标题 10](https://mp.weixin.qq.com/s?__biz=…) | 头条 | 10万+ | 2779 | 607 | 5191 | 244 | 15 |
| 2026-12-10 17:26 | [文章标题 12](https://mp.weixin.qq.com/s?__biz=…) | 头条 |  |  |  |  |  |  |
| …（另 27 篇） | | | | | | | | |

## 说明

- gh_…：只取到 12-09 09:32 以后的，更早的下一轮接着补（翻了 3 页，调高 --max-pages 或改成每天跑）
- 27 篇超过本轮花费上限 $0.8 没读数；要读全，调高 --max-spend
```

CSV 多两列：“约数”（阅读数超过 10 万时平台只给“10万+”，CSV 里记 100001 并在这里标 `metrics.views`）、“没取到”（那篇为什么没数）。

几点要知道：

- 读数是**运行那一刻**的数。刚发出几小时的文章还在涨，周报里看它的位置和起量，不当最终成绩。
- 名单里加了新号，它第一次从 7 天前取起；名字对不上时不猜，会在“说明”里列出相近的号和它们的 gh_ 编号，改成编号最稳。
- 某个号这轮没取到（网络、接口忙），不会推进它的进度，下一轮自动从上次取到的地方接着取。
- 某个号这轮被 `--max-pages` 或 `--max-spend` 截断、更早的没取到，也不推进它的进度：下一轮从原来的地方接着补，
  这轮已经报过的文章按编号跳过，不会重复列、不会再取读数算钱（翻到它们所在那几页的列表调用照常算）。
- 想每天看也行：同一个命令每天跑，就是日报。新文章总数不变，读数花费一样，只是每个号每天多 1 次列表。

## 设成每周定时跑（三选一）

下面都按每周一早上 9 点（北京时间）。路径换成你放 `weekly_report.py` 的目录。

### macOS / Linux：cron

`crontab -e`，加一行（Key 换成你的）：

```cron
0 9 * * 1 cd /path/to/examples && DATAXAPI_API_KEY=dx_... /usr/bin/python3 weekly_report.py accounts.txt --yes >> wechat-weekly/run.log 2>&1
```

电脑要在那个时间开着、没睡眠。macOS 第一次可能要在“系统设置 → 隐私与安全性 → 完全磁盘访问”里给 `cron` 打勾。

### GitHub Actions

把 `weekly_report.py`、`dataxapi.py`、`accounts.txt` 放进一个私有仓库的根目录，Key 存成仓库的 Secret `DATAXAPI_API_KEY`，
加 `.github/workflows/wechat-weekly.yml`：

```yaml
name: 公众号周报
on:
  schedule:
    - cron: "0 1 * * 1"   # 按 UTC 写，等于北京时间周一 09:00
  workflow_dispatch:       # 也能在 Actions 页手动点一次
permissions:
  contents: write
jobs:
  report:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: python3 weekly_report.py accounts.txt --yes
        env:
          DATAXAPI_API_KEY: ${{ secrets.DATAXAPI_API_KEY }}
      - name: 把周报和 state.json 存回仓库（下周接着取）
        run: |
          git config user.name "wechat-weekly"
          git config user.email "wechat-weekly@users.noreply.github.com"
          git add wechat-weekly
          git commit -m "公众号周报 $(date -u +%F)" || exit 0
          git push
```

周报就在仓库的 `wechat-weekly/` 里。`state.json` 一定要存回去，否则每周都从 7 天前重新取（名单里写名字的还会每周多花一次找编号）。

### Windows：任务计划程序

先在命令提示符里存一次 Key（之后新开的窗口才读得到）：

```bat
setx DATAXAPI_API_KEY dx_...
```

再建任务：

```bat
schtasks /Create /SC WEEKLY /D MON /ST 09:00 /TN wechat-weekly /TR "cmd /c cd /d C:\path\to\examples && python weekly_report.py accounts.txt --yes >> wechat-weekly\run.log 2>&1"
```

用 Claude Code、Codex 这类能设定时任务的 AI 也可以：把这份说明和你的号单给它，让它照“跑一次”先跑通，再按上面任一种设成每周。

## 怎么停

- cron：`crontab -e` 删掉那一行。
- GitHub Actions：仓库的 Actions 页选这个工作流 → Disable workflow，或删掉 `.github/workflows/wechat-weekly.yml`。
- Windows：`schtasks /Delete /TN wechat-weekly /F`。
- 不管用哪种，在控制台的 API Key 页撤销这把 Key，所有用它的定时任务立刻都调不通，也就不再扣费。

## 失败不扣费

接口报错、超时都不扣费；脚本遇到限流或服务端错误会自动重试一次，重试带同一个幂等键，最多扣一次。
没取到的号或文章会写进周报的“说明”和 CSV 的“没取到”一列，其余照常出报告。
