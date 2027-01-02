# 公众号数据 API · 微信数据接口（WeChat API）：公众号历史文章、阅读数、评论，视频号、搜一搜、微信指数

简体中文 | [English](README.en.md)

用代码或 AI 取微信里的公开数据：按名字找公众号，取历史文章、全文 Markdown、阅读数和评论，查视频号作品、微信搜一搜结果和微信指数。35 个接口，一把 [DataXAPI](https://dataxapi.com/zh/?ref=gh-wechat-api) Key 都能调，按次付费，$0.012 起，**出错不收费**。不用登录平台账号，不用 Cookie，不开浏览器。

[免费拿 Key：注册送 $0.10 试用，在这里最多 8 次，不用绑卡](https://dataxapi.com/zh/signin/?button=gh-wechat-api) · [全部接口文档](https://dataxapi.com/zh/apis/?ref=gh-wechat-api) · [一条命令接进 AI](#让-ai-直接用一条命令接好)。最低充 $10，余额不过期；支持支付宝、微信支付和银行卡。

## 能用来做什么

| 想做的事 | 用哪个接口 | 价格 | 教程 |
|---|---|---|---|
| 取一个公众号的历史文章列表 | [`wechat_mp.accounts.articles.list`](https://dataxapi.com/zh/apis/wechat_mp/accounts/articles/list/?ref=gh-wechat-api) | $0.02 一次 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/wechat-official-account-articles.md) |
| 给文章链接，查阅读、点赞、分享、收藏、评论数 | [`wechat_mp.articles.metrics`](https://dataxapi.com/zh/apis/wechat_mp/articles/metrics/?ref=gh-wechat-api) | $0.02 一次 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/wechat-article-reads-and-likes.md) |
| 把公众号文章存成 Markdown | [`wechat_mp.articles.get`](https://dataxapi.com/zh/apis/wechat_mp/articles/get/?ref=gh-wechat-api) | $0.02 一次 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/save-wechat-articles-to-markdown.md) |
| 按关键词搜公众号文章 | [`wechat.posts.search`](https://dataxapi.com/zh/apis/wechat/posts/search/?ref=gh-wechat-api) | $0.02 一次 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/wechat-search-posts.md) |
| 按名字找公众号的原始编号 | [`wechat.accounts.search`](https://dataxapi.com/zh/apis/wechat/accounts/search/?ref=gh-wechat-api) | $0.02 一次 |  |
| 看文章下的精选评论 | [`wechat_mp.articles.comments.list`](https://dataxapi.com/zh/apis/wechat_mp/articles/comments/list/?ref=gh-wechat-api) | $0.02 一次 |  |
| 取一个视频号的全部作品 | [`wechat_channels.users.videos.list`](https://dataxapi.com/zh/apis/wechat_channels/users/videos/list/?ref=gh-wechat-api) | $0.02 一次 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/wechat-channels-user-videos.md) |
| 公众号转 RSS，更新推到飞书 | [`wechat_mp.accounts.articles.list`](https://dataxapi.com/zh/apis/wechat_mp/accounts/articles/list/?ref=gh-wechat-api) | $0.02 一次 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/wechat-to-rss-and-feishu.md) |

## 让 AI 直接用：一条命令接好

WorkBuddy、Claude Code、Codex、Cursor 都能这样接。[先注册](https://dataxapi.com/zh/signin/?button=gh-wechat-api)（免费试用，不用绑卡），电脑装好 Node.js 20 以上，把要接的客户端打开过一次再退出，然后在终端运行：

```bash
npx -y dataxapi@latest connect
```

核对浏览器里的验证码，点同意就接好了，不用复制 Key。它先备份原来的配置，只加 DataXAPI 这一项；想撤销，末尾加 `--undo`。重开客户端，直接说：

> 列出公众号 36氪 最近的文章，再读最新一篇的全文和阅读数，总结它在讲什么

查接口和价格免费，可以让它先报价再取。别的客户端看[手动配置](#接进-aimcp)。

## 不写代码：网页上先免费导出

打开网页，贴一条链接就能导出，存成 CSV。**不用注册**，免费，每天次数有限：

- [公众号文章导出](https://dataxapi.com/zh/tools/wechat-article-export/?ref=gh-wechat-api)：输入公众号名字，最新 10 篇
- [视频号评论导出](https://dataxapi.com/zh/tools/wechat-channels-comment-export/?ref=gh-wechat-api)：前 30 条
- [视频号作品导出](https://dataxapi.com/zh/tools/wechat-channels-creator-videos-export/?ref=gh-wechat-api)：最新 15 条

边看边导，装[浏览器插件](https://dataxapi.com/zh/tools/browser-extension/?ref=gh-wechat-api)：在网页上点一下，评论、作品和搜索结果存成 Excel，超出免费的部分按次付费。

## 快速开始

1. [注册拿 Key](https://dataxapi.com/zh/signin/?button=gh-wechat-api)（`dx_` 开头），放进环境变量：`export DATAXAPI_API_KEY=dx_...`
2. 调一次接口：

```bash
# 微信公众号文章列表：$0.02 一次
curl -G "https://api.dataxapi.com/v1/wechat_mp/accounts/articles/list" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  --data-urlencode 'id=gh_13c97ab93ce8'
```

用 Python 是这样：

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # DATAXAPI_API_KEY
result = dx.wechat_mp.accounts.articles.list(id="gh_13c97ab93ce8")
for item in result["data"]["items"]:
    print(item)
print(result["meta"]["billing"]["amount"])
```

3. 或者跑 `examples/` 里的脚本。只用 Python 标准库（3.9 以上）；不加 `--yes` 只报价、不调用，加了才真跑，跑完告诉你实际花了多少：

| 脚本 | 做什么 | 先看要花多少 |
|---|---|---|
| [quickstart.py](examples/quickstart.py) | 给一个公众号名字，取它最近的文章，存成 CSV（发布时间、标题、链接、头条还是次条） | `cd examples && python3 quickstart.py 36氪` |
| [article_stats_csv.py](examples/article_stats_csv.py) | 一批文章链接，导出阅读、点赞、推荐、分享、收藏、评论数 | `cd examples && python3 article_stats_csv.py links.txt` |
| [weekly_report.py](examples/weekly_report.py) | 公众号增量周报：一批号上次运行以来的新文章和阅读数，设成每周定时跑（每轮花费、定时和停止见 [weekly_report.md](examples/weekly_report.md)） | `cd examples && python3 weekly_report.py accounts.txt` |

不写代码也可以用 [Google 表格追踪多个公众号](examples/google-sheets/)。填起始日和单次预算，粘一列公众号，每次只追加新文章。表头列出新增篇数、没接上的号和花费。

## 两个公众号做一份行业周报，怎么只读选中的文章？

2026-12-26 用 DataXAPI 从两个已知公众号原始编号开始，各取一页公开目录（`wechat_mp.accounts.articles.list`，2 × $0.02）。近七天列出 41 + 10 篇，编辑选两篇后才按原链取正文（`wechat_mp.articles.get`，2 × $0.02），各写一句摘要，导出带原链的 CSV。实扣 $0.08，每轮最多 $0.08，只看目录 $0.04。

两篇都来自第一份目录。按正文手写摘要，保留发布时间和原链。下表用代号替换标题和链接。未查阅读数，AI 费用另计。

| 日期 UTC | 选稿 | 一句摘要 | 原链 |
| --- | --- | --- | --- |
| 12-25 | A | 报道介绍了研究团队如何在智能体执行任务时识别越权操作。 | 链接 A |
| 12-22 | B | 一家离子阱量子计算企业已交付整机，新一轮资金将用于扩大整机规模和研发核心部件。 | 链接 B |

准备 Python 3.9+，设置环境变量 `DATAXAPI_API_KEY`。首次执行 `git clone https://github.com/data-x-api/wechat-api.git`，进入 `wechat-api` 目录。去掉 `--yes` 只看预算。

脚本只收 `gh_` 开头的编号，在 `accounts.txt` 放两个不同的编号，每行一个。在交互式终端看过目录后输入一至两个序号，用空格隔开，再读正文填摘要。直接回车只看目录。下周自己用原名单重跑。高频号一页可能盖不完七天，不适合做全量归档。

`python3 examples/editor_week.py accounts.txt --yes`

AI 助手请直接调接口，跳过交互脚本。可以直接问 AI “用 DataXAPI 各列这两个公众号近七天首页的文章，等我选最多两篇再读全文，每篇一句摘要，附日期和原链。接口费不超过 $0.08。”

## 真实返回长什么样

2026-12-25 真跑的一次微信公众号文章列表（`wechat_mp.accounts.articles.list`，`id=gh_240fbf8b33e4`），返回 40 条，花了 $0.02。其中几条：

| 内容 | 发布 |
|---|---|
| 算力阶级 | 2026-12-24 |
| 今年最火的小生意，两个月赚了上千万 | 2026-12-24 |
| 对标星链四代路线，510所博士创业卫星电推进器，一年半获四轮融资丨36氪… | 2026-12-24 |
| 人类首次：星舰实现「一塔双捕」，火箭完全复用时代正在到来 | 2026-12-24 |
| 蛰伏5年，奔驰宝马们的反击战哑火了丨深氪 | 2026-12-24 |

每条带的字段：`id`、`url`、`type`、`title`、`text`、`published_at`、`author.id`。

每个接口都是同一种结构：列表在 `data.items`，单个在 `data.item`，下一页用 `page.next_cursor`，这次扣了多少在 `meta.billing.amount`，平台不给的字段为 `null` 并在 `meta.unavailable` 里写明。

## 全部 35 个接口

### 公众号

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [微信公众号文章列表](https://dataxapi.com/zh/apis/wechat_mp/accounts/articles/list/?ref=gh-wechat-api) | 按公众号原始编号取一页它发布的文章，从新到旧：标题、摘要、链接、发布时间、头条还是次条、内容形态、封面。默认取主页的“文章”栏，也可取“视频”“贴图”栏。 | $0.02 一次 | `wechat_mp.accounts.articles.list` |
| [微信公众号文章详情](https://dataxapi.com/zh/apis/wechat_mp/articles/get/?ref=gh-wechat-api) | 按文章链接取一篇公众号文章：标题、正文、发布时间、公众号的名称和编号，以及头条还是次条、内容形态、封面、摘要、署名作者、阅读原文链接和发文 IP 属地。 | $0.02 一次 | `wechat_mp.articles.get` |
| [微信公众号实时查找](https://dataxapi.com/zh/apis/wechat/accounts/search/?ref=gh-wechat-api) | 按搜索词在微信搜一搜里找公众号和服务号，最像的排前面，后面可能跟着不太相关的账号：原始编号、微信号、名称、简介、头像、是否认证、主体名称、原创文章数。按次计费；不带粉丝和阅读数，要这些的估计值用 wechat_mp.accounts.search。 | $0.02 一次 | `wechat.accounts.search` |
| [微信公众号文章互动数据](https://dataxapi.com/zh/apis/wechat_mp/articles/metrics/?ref=gh-wechat-api) | 按文章长链接取这篇公众号文章此刻的数字：阅读、点赞、推荐、分享、收藏、评论。 | $0.02 一次 | `wechat_mp.articles.metrics` |
| [微信公众号文章评论](https://dataxapi.com/zh/apis/wechat_mp/articles/comments/list/?ref=gh-wechat-api) | 按文章链接取一页公众号文章的精选评论：正文、评论者、点赞数、回复数、发布时间、IP 属地、是否置顶。 | $0.02 一次 | `wechat_mp.articles.comments.list` |
| [微信公众号资料](https://dataxapi.com/zh/apis/wechat_mp/accounts/get/?ref=gh-wechat-api) | 按公众号原始编号取资料：名称、IP 属地、原创文章数、关联的视频号、是否被封禁。 | $0.02 一次 | `wechat_mp.accounts.get` |
| [微信公众号文章详情和互动数据](https://dataxapi.com/zh/apis/wechat_mp/articles/full/get/?ref=gh-wechat-api) | 按文章长链接一次取一篇公众号文章的正文和此刻的数字：标题、正文、发布时间、公众号，以及阅读、点赞、推荐、分享、收藏、评论数，不用分两次调。 | $0.04 一次 | `wechat_mp.articles.full.get` |
| [微信公众号低粉爆文榜](https://dataxapi.com/zh/apis/wechat_mp/articles/trending/?ref=gh-wechat-api) | 按天取公众号低粉爆文榜：近 3、7 或 30 天发的文章里，阅读数远超本号平时水平的，按爆文分排好，带阅读、点赞、推荐、分享、评论数和高出平时的倍数。 | $0.06 一次 | `wechat_mp.articles.trending` |
| [微信公众号评论回复](https://dataxapi.com/zh/apis/wechat_mp/comments/replies/list/?ref=gh-wechat-api) | 按评论编号和文章链接取公众号文章一条评论下面的回复：正文、回复者、点赞数、发布时间、IP 属地、回复的是哪一条。只给前面的一批，不翻页。 | $0.02 一次 | `wechat_mp.comments.replies.list` |
| [微信公众号账号搜索](https://dataxapi.com/zh/apis/wechat_mp/accounts/search/?ref=gh-wechat-api) | 按名字或关键词找公众号，最像的排前面：原始编号、微信号、名称、头像、主体名称，和第三方数据库的预估活跃粉丝、头条平均阅读和点赞、每周发文数（估计值，非官方，可能滞后数月）。按条计费，limit 定条数（默认 5，最多 15）。只要编号不要估计值，用按次计费的 wechat.accounts.search 更省。 | 每条 $0.05635，一次最多 $0.84525 | `wechat_mp.accounts.search` |
| [微信公众号主体信息](https://dataxapi.com/zh/apis/wechat_mp/accounts/owner/get/?ref=gh-wechat-api) | 按公众号原始编号取它的主体（背后的公司、机构或个人）：名称、类型、登记证照号码、国家或地区、认证状态、种类和日期，以及公众号的注册日期、授权过的第三方服务商。 | $0.1 一次 | `wechat_mp.accounts.owner.get` |
| [微信公众号十万加爆款文章榜](https://dataxapi.com/zh/apis/wechat_mp/articles/top_reads/list/?ref=gh-wechat-api) | 取一个类目一天的十万加文章，最多 50 篇，含摘要、账号、点赞、在看、转发和原文入口，10w+ 表示阅读下限。每日 18:30 更新昨日榜单（北京时间）。 | $0.012 一次 | `wechat_mp.articles.top_reads.list` |

### 视频号

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [微信搜一搜视频号视频搜索](https://dataxapi.com/zh/apis/wechat_channels/videos/search/?ref=gh-wechat-api) | 按搜索词在微信搜一搜里取一页视频号视频，可按相关、最新或最热排、按发布时间筛：文案、发布账号的名称和头像、发布时间、点赞和收藏数、时长、封面。搜一搜不给账号编号，作品编号是 export/ 开头的加密编号：传给 wechat_channels.videos.get 的 export_id 可换出数字编号、视频文件地址和解密密钥，会过期，要尽快用。 | $0.02 一次 | `wechat_channels.videos.search` |
| [微信视频号作品详情](https://dataxapi.com/zh/apis/wechat_channels/videos/get/?ref=gh-wechat-api) | 按作品编号、搜索结果的 export/ 编号或分享链接取一条视频号作品：文案、作者、发布时间、点赞、评论、转发、收藏数，以及视频文件地址和解密密钥。 | $0.02 一次 | `wechat_channels.videos.get` |
| [微信视频号用户作品](https://dataxapi.com/zh/apis/wechat_channels/users/videos/list/?ref=gh-wechat-api) | 按视频号账号编号取一页它发布的视频，从新到旧：文案、发布时间、点赞、评论、转发、收藏数、视频时长。 | $0.02 一次 | `wechat_channels.users.videos.list` |
| [微信视频号账号搜索](https://dataxapi.com/zh/apis/wechat_channels/users/search/?ref=gh-wechat-api) | 按名称找视频号账号：名称要一字不差，同名的都返回。给账号编号、名称、简介、头像、是否认证和认证信息；账号编号可以传给视频号的资料、作品列表、直播回放等接口。 | $0.06 一次 | `wechat_channels.users.search` |
| [微信视频号作品评论](https://dataxapi.com/zh/apis/wechat_channels/videos/comments/list/?ref=gh-wechat-api) | 按作品编号取一页视频号作品的一级评论：正文、评论者、点赞数、发布时间、IP 属地。 | $0.02 一次 | `wechat_channels.videos.comments.list` |
| [微信视频号作品分享链接](https://dataxapi.com/zh/apis/wechat_channels/videos/share_link/get/?ref=gh-wechat-api) | 按作品编号生成一条能在微信里打开的分享链接（weixin.qq.com/sph/ 开头）。同一作品每次生成的链接不同，旧链接仍然指向这个作品；链接不能用编号拼出来。 | $0.02 一次 | `wechat_channels.videos.share_link.get` |
| [微信视频号账号资料](https://dataxapi.com/zh/apis/wechat_channels/users/get/?ref=gh-wechat-api) | 按视频号账号编号取资料：名称、简介、头像、IP 属地、作品数。 | $0.02 一次 | `wechat_channels.users.get` |
| [微信视频号作品互动数据](https://dataxapi.com/zh/apis/wechat_channels/videos/metrics/?ref=gh-wechat-api) | 按作品编号取视频号作品最近的数字：点赞、评论、转发、收藏，带作品文案和发布账号。数字不是调用这一刻的，可能是几个小时前的，返回里写明是什么时候取的。比取整个作品详情便宜。 | $0.015 一次 | `wechat_channels.videos.metrics` |
| [微信视频号直播回放](https://dataxapi.com/zh/apis/wechat_channels/users/live_replays/list/?ref=gh-wechat-api) | 按视频号账号编号取它的直播回放，从新到旧，只给第一页（实测一页最多 59 条）：标题、开播时间、时长、封面，以及回放视频的点赞、评论、转发、收藏数（是回放这条视频的数，不是直播间的观看、在线或点赞人数）。 | $0.02 一次 | `wechat_channels.users.live_replays.list` |
| [视频号视频转文字（逐字稿）](https://dataxapi.com/zh/apis/wechat_channels/videos/transcript/get/?ref=gh-wechat-api) | 给一条视频号作品的分享链接、编号或搜索结果的 export/ 编号，返回视频里说的话：全文、每一句的起止时间和现成的 SRT 字幕，连同文案、作者和时长；可以区分说话人。视频号文件的解密由我们完成，不用自己处理。每次收费，识别语音的另按视频分钟数收。5 分钟以内的视频直接返回文字；超过 5 分钟、2 小时以内的先回一个凭证（job），过一会儿带着它再调这个接口取文字，按实际分钟数收，只在取到文字时收。 | $0.02 一次，另按视频每分钟 $0.0038 | `wechat_channels.videos.transcript.get` |
| [微信视频号账号的合集](https://dataxapi.com/zh/apis/wechat_channels/users/collections/list/?ref=gh-wechat-api) | 按视频号账号编号取这个账号公开的全部合集：名称、简介、封面、视频数、最近更新时间。合集编号可以传给取合集里视频的接口。 | $0.02 一次 | `wechat_channels.users.collections.list` |
| [微信视频号合集里的视频](https://dataxapi.com/zh/apis/wechat_channels/collections/videos/list/?ref=gh-wechat-api) | 按合集编号取一页视频号合集里的视频，按合集自己的顺序（从最早的开始），每页 20 条：文案、作者、发布时间、点赞、评论、转发、收藏数。 | $0.02 一次 | `wechat_channels.collections.videos.list` |
| [微信视频号评论回复](https://dataxapi.com/zh/apis/wechat_channels/comments/replies/list/?ref=gh-wechat-api) | 按评论编号和作品编号取一页视频号评论下面的回复（二级评论）：正文、回复者、点赞数、发布时间、IP 属地、回复的是哪一条。一页约 10 条，可翻页。 | $0.015 一次 | `wechat_channels.comments.replies.list` |
| [视频号视频下载（文件地址和解密）](https://dataxapi.com/zh/apis/wechat_channels/videos/media/get/?ref=gh-wechat-api) | 给一条视频号作品的编号、分享链接或搜索结果的 export/ 编号，返回视频文件地址（带宽高、大小、时长）、封面，以及解密方法和密钥：视频号的文件只有开头 131072 字节加了密，按 decrypt 给的方法解开就是能播放的 MP4。地址和密钥要用同一次返回的那一对，不用带请求头；地址失效了再调一次即可。 | $0.02 一次 | `wechat_channels.videos.media.get` |

### 微信搜一搜、微信指数和小程序

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [微信搜一搜综合搜索](https://dataxapi.com/zh/apis/wechat/posts/search/?ref=gh-wechat-api) | 按搜索词在微信搜一搜里取一页结果，公众号文章和视频号视频混在一起，每条用 type 标明是文章还是视频；可按相关、最新或最热排、按发布时间筛，也可只搜文章或只搜视频：标题或文案、来源账号名称、发布时间，文章带链接（有的带阅读数档位），视频带点赞和收藏数。搜一搜不给账号编号。 | $0.02 一次 | `wechat.posts.search` |
| [微信指数](https://dataxapi.com/zh/apis/wechat/index/keywords/history/?ref=gh-wechat-api) | 按关键词取它最近 30 天的微信指数，一天一个数。微信指数是微信综合搜索、文章、朋友圈等算出的热度分，不是搜索次数，不能和抖音、小红书的指数比；日期是中国时间（UTC+8）的自然日。 | $0.1 一次 | `wechat.index.keywords.history` |
| [微信搜一搜推荐词](https://dataxapi.com/zh/apis/wechat/keywords/related/?ref=gh-wechat-api) | 按关键词取微信搜一搜在搜索框里给的联想推荐词，按搜一搜列出的顺序排，一次约 10 个。只有词和名次，没有指数。 | $0.1 一次 | `wechat.keywords.related` |
| [微信小程序搜索](https://dataxapi.com/zh/apis/wechat/miniprograms/search/?ref=gh-wechat-api) | 按搜索词在微信搜一搜里找小程序，取第一页（约 25 个）：名称、简介、图标、原始编号和 AppID、主体名称和是否认证、平台显示的最近使用人数、是否小游戏。 | $0.1 一次 | `wechat.miniprograms.search` |
| [微信搜一搜 AI 回答（测试中）](https://dataxapi.com/zh/apis/wechat/ai_search/get/?ref=gh-wechat-api) | 取微信搜一搜的 AI 回答、引用来源和推荐追问。实测慢时约 43 分钟，请单独查询。可选整屏截图或仅提到品牌时截图。用登录账号采集，回答可能受账号习惯影响。 | $0.25356 起，选项全开一次最多 $0.27648 | `wechat.ai_search.get` |

### 备用版：原接口取不到时改调

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [微信视频号账号资料（备用版）](https://dataxapi.com/zh/apis/wechat_channels/backup/users/get/?ref=gh-wechat-api) | wechat_channels.users.get 的备用版：参数和返回相同，另一来源，单独计价。不给作品数。 | $0.03 一次 | `wechat_channels.backup.users.get` |
| [微信视频号用户作品（备用版）](https://dataxapi.com/zh/apis/wechat_channels/backup/users/videos/list/?ref=gh-wechat-api) | wechat_channels.users.videos.list 的备用版：参数和返回相同，另一来源，单独计价。 | $0.06 一次 | `wechat_channels.backup.users.videos.list` |
| [微信搜一搜综合搜索（备用版）](https://dataxapi.com/zh/apis/wechat/backup/posts/search/?ref=gh-wechat-api) | wechat.posts.search 的备用版：参数和返回相同，另一来源，单独计价。视频不带收藏数。 | $0.1 一次 | `wechat.backup.posts.search` |
| [微信搜一搜视频号视频搜索（备用版）](https://dataxapi.com/zh/apis/wechat_channels/backup/videos/search/?ref=gh-wechat-api) | wechat_channels.videos.search 的备用版：参数和返回相同，另一来源，单独计价。不带收藏数。 | $0.1 一次 | `wechat_channels.backup.videos.search` |

## 接进 AI（MCP）

一条命令接好的办法在[上面](#让-ai-直接用一条命令接好)。要自己配，先拿 Key。Claude Code：

```bash
claude mcp add --transport http --scope user dataxapi https://api.dataxapi.com/mcp --header "Authorization: Bearer $DATAXAPI_API_KEY"
```

Cursor、Cherry Studio、WorkBuddy 等支持远程 MCP 的客户端：

```json
{
  "mcpServers": {
    "dataxapi": {
      "url": "https://api.dataxapi.com/mcp",
      "headers": {
        "Authorization": "Bearer dx_..."
      }
    }
  }
}
```

接上以后直接用中文问，比如：列出公众号 36氪 最近的文章，再读最新一篇的全文和阅读数，总结它在讲什么。AI 花钱前可以先免费查接口和价格。也可以装成技能：`npx skills add data-x-api/skills`。

## 常见问题

### 公众号数据怎么采集？历史文章、阅读量、评论怎么批量获取

4 种办法：自己号的数据在公众号后台的数据分析里看，官方接口也只给你自己运营的号；别人的文章可以手动复制、用开源导出工具，或者用数据接口批量取。用 DataXAPI，一个号的历史文章一页约 10 篇 $0.02，一篇文章的阅读、点赞、在看、分享 $0.02，不用你的微信和公众号。DataXAPI 有十几个微信公众号接口，一次 $0.012 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

完整说明：https://dataxapi.com/zh/answers/how-to-collect-wechat-official-account-data/?ref=gh-wechat-api

### 公众号数据 API 有哪些？历史文章、全文、阅读数、评论都能取吗

都能。微信官方接口只管自己运营或获授权的公众号，读别人公众号的公开文章可以用第三方接口。用 DataXAPI 取历史目录每页 $0.02，取全文每篇 $0.02，查阅读数每次 $0.02，精选评论和回复分开取。DataXAPI 有十几个微信公众号接口，一次 $0.012 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

完整说明：https://dataxapi.com/zh/answers/wechat-official-account-data-apis/?ref=gh-wechat-api

### 有没有能查公众号文章阅读数的接口？按链接取阅读、点赞、在看、分享

1 次调用一篇：wechat_mp.articles.metrics 按文章长链接取这篇此刻的阅读、点赞、在看、分享、收藏、评论数，每篇 $0.02；别人的号也能查，不用登录。DataXAPI 有十几个微信公众号接口，一次 $0.012 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

完整说明：https://dataxapi.com/zh/answers/wechat-article-read-count-api/?ref=gh-wechat-api

### 公众号、视频号 MCP：在 Claude、Cursor 里查微信数据

DataXAPI 的 MCP 服务能读公众号文章全文、阅读数、评论，视频号作品和评论，以及微信搜一搜：公众号十几个、视频号十几个、搜一搜 7 个接口。接进 Claude、Cursor 或 ChatGPT 后用一句话查，不用你的微信号，一次 $0.02 起。试用金 $0.1，按所选接口单价扣费，失败不收费。

完整说明：https://dataxapi.com/zh/answers/wechat-mcp/?ref=gh-wechat-api

### wewe-rss 失效了怎么办

先看 wewe-rss 里账号的状态：显示“失效”就是微信读书登录掉了，要重新扫码。但它的仓库已在 2026 年 5 月 11 日归档，不会再修。不想继续维护，就改用数据接口读同样的号：不用微信读书账号，不用扫码，每个号查一次 $0.02。DataXAPI 有十几个微信公众号接口，一次 $0.012 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

完整说明：https://dataxapi.com/zh/answers/wewe-rss-not-working/?ref=gh-wechat-api

### 公众号背后是哪家公司？主体名称、认证、注册日期怎么查

1 次调用：wechat_mp.accounts.owner.get 传公众号原始编号，$0.1，返回主体名称、类型（企业、政府、媒体、个人等）、统一社会信用代码等登记证照号码、国家或地区、认证状态和日期，以及公众号的注册日期。DataXAPI 有十几个微信公众号接口，一次 $0.012 起，失败不收费。试用金 $0.1，能调几次取决于接口单价。

完整说明：https://dataxapi.com/zh/answers/wechat-official-account-owner/?ref=gh-wechat-api

### 要不要扫码登录、公众号后台或 Cookie？

都不要。只要一把 DataXAPI Key，也就不会碰到 `200013` 频率限制、不用换号。

### 公众号的原始编号（gh_ 开头）怎么拿？

用“微信公众号实时查找”按名字搜，结果里的 `id` 就是。

### 阅读数显示 10万+ 怎么办？

平台只给“10万+”时记成 100001，并在返回的 `approximate` 里标明这是下限。

### 调用出错扣钱吗？

不扣。每次返回里的 `meta.billing.amount` 写明这次扣了多少（美元）。

### 同一篇文章两次拿到的链接不一样？

公众号每次给的链接可能不同，去重请认文章的 `id`。

### 怎么翻页？

列表接口一次返回一页，把返回里的 `page.next_cursor` 作为 `cursor` 传回去取下一页，每一页单独计费。

## 相关仓库

- [wechat-article-export](https://github.com/data-x-api/wechat-article-export)：公众号历史文章批量导出成 Markdown 和 CSV，带全文
- [wechat-rss](https://github.com/data-x-api/wechat-rss)：把公众号变成 RSS 订阅
- [social-media-monitor](https://github.com/data-x-api/social-media-monitor)：每天自动盯公众号账号和关键词，有新文章推到飞书、企业微信、钉钉
- [bulk-video-transcripts](https://github.com/data-x-api/bulk-video-transcripts)：视频号视频批量转成逐字稿，每条一个文件，另有总表
- [social-media-export](https://github.com/data-x-api/social-media-export)：按关键词批量导出 15 个平台的帖子和评论，存成 CSV、JSON，断了接着取
- [hot-search-archive](https://github.com/data-x-api/hot-search-archive)：微博热搜历史，连同抖音、知乎、B 站、快手的热榜：每天存档，可以直接下载
- [xiaohongshu-mcp-no-login](https://github.com/data-x-api/xiaohongshu-mcp-no-login)：不用登录的小红书 MCP
- [wechat-mcp-no-login](https://github.com/data-x-api/wechat-mcp-no-login)：不用扫码的公众号 MCP
- [wechat-channels-videos-export](https://github.com/data-x-api/wechat-channels-videos-export)：给名字或一条作品链接，导出一个视频号的全部作品，可补逐字稿、存视频
- 其他平台的接口：[抖音](https://github.com/data-x-api/douyin-api)、[小红书](https://github.com/data-x-api/xiaohongshu-api)、[视频号](https://github.com/data-x-api/wechat-channels-api)、[微博](https://github.com/data-x-api/weibo-api)、[B站](https://github.com/data-x-api/bilibili-api)、[知乎](https://github.com/data-x-api/zhihu-api)、[快手](https://github.com/data-x-api/kuaishou-api)、[AI 回答](https://github.com/data-x-api/ai-answers-api)、[电商](https://github.com/data-x-api/ecommerce-data-api)、[TikTok](https://github.com/data-x-api/tiktok-api)、[X（推特）](https://github.com/data-x-api/x-twitter-api)、[YouTube](https://github.com/data-x-api/youtube-api)、[Reddit](https://github.com/data-x-api/reddit-api)、[Instagram](https://github.com/data-x-api/instagram-api)、[广告库](https://github.com/data-x-api/ad-library-api)
- [全部教程和问答](https://github.com/data-x-api/dataxapi/tree/main/docs/zh)

## License

MIT

<sub>接口和价格取自 DataXAPI 的目录 b69f90945cac4a0f、价格版本 202；以 [dataxapi.com/zh/apis](https://dataxapi.com/zh/apis/?ref=gh-wechat-api) 为准。</sub>
