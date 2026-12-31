# WeChat API: Official Account articles, read counts and comments, Channels videos, WeChat Search and WeChat Index

English | [简体中文](README.md)

The WeChat API from DataXAPI reads WeChat Official Account articles with their reads, likes and comments, Channels (视频号) videos and accounts, WeChat Search and the WeChat Index as JSON. There are 35 endpoints from $0.012 a call, and you need no WeChat account, QR login or cookie. Errors are not charged.

[Get a key](https://dataxapi.com/signin/?button=gh-wechat-api) ($0.10 of free trial credit, up to 8 calls here, no card) · [All endpoints](https://dataxapi.com/apis/?ref=gh-wechat-api) · [Prices](https://dataxapi.com/pricing/?ref=gh-wechat-api) · [Connect your AI in one command](#let-your-ai-use-it-one-command)

## What you can do

| Task | Endpoint | Price | Guide |
|---|---|---|---|
| Past articles of an Official Account | [`wechat_mp.accounts.articles.list`](https://dataxapi.com/apis/wechat_mp/accounts/articles/list/?ref=gh-wechat-api) | $0.02 a call | [Read](https://dataxapi.com/guides/wechat-official-account-articles/) |
| Reads, likes, shares and comments of an article | [`wechat_mp.articles.metrics`](https://dataxapi.com/apis/wechat_mp/articles/metrics/?ref=gh-wechat-api) | $0.02 a call | [Read](https://dataxapi.com/guides/wechat-article-reads-and-likes/) |
| The full text of an article | [`wechat_mp.articles.get`](https://dataxapi.com/apis/wechat_mp/articles/get/?ref=gh-wechat-api) | $0.02 a call | [Read](https://dataxapi.com/guides/wechat-official-account-api-python/) |
| Search articles by keyword | [`wechat.posts.search`](https://dataxapi.com/apis/wechat/posts/search/?ref=gh-wechat-api) | $0.02 a call | [Read](https://dataxapi.com/guides/wechat-search-posts/) |
| Find an account by name | [`wechat.accounts.search`](https://dataxapi.com/apis/wechat/accounts/search/?ref=gh-wechat-api) | $0.02 a call |  |
| Videos of a Channels account | [`wechat_channels.users.videos.list`](https://dataxapi.com/apis/wechat_channels/users/videos/list/?ref=gh-wechat-api) | $0.02 a call | [Read](https://dataxapi.com/guides/wechat-channels-user-videos/) |

## Let your AI use it: one command

Works for Claude Code, Codex, Cursor and WorkBuddy. [Sign up](https://dataxapi.com/signin/?button=gh-wechat-api) (free trial, no card), install Node.js 20 or later, open the client once and quit it, then run:

```bash
npx -y dataxapi@latest connect
```

Check the code in your browser and approve. There is no key to copy. It backs up your config and adds only the DataXAPI entry; add `--undo` to remove it. Open the client again and ask:

> List the latest articles of the Official Account 36氪, then read the newest one and tell me how many reads it has.

Looking up endpoints and prices is free, so you can have it quote first. For other clients, see [manual setup](#use-it-in-claude-cursor-or-chatgpt-mcp).

## No code: export free on the site

Open the page, paste a link and save the CSV. **No sign-up**, free, with a daily limit:

- [WeChat Official Account article export](https://dataxapi.com/tools/wechat-article-export/?ref=gh-wechat-api): type the account's name, the latest 10
- [WeChat Channels comment export](https://dataxapi.com/tools/wechat-channels-comment-export/?ref=gh-wechat-api): the first 30

To export while you browse, use the [browser extension](https://dataxapi.com/tools/browser-extension/?ref=gh-wechat-api): one click saves comments, posts and search results to Excel, pay per use past the free part.

## Quick start

[Create a key](https://dataxapi.com/signin/?button=gh-wechat-api), put it in `DATAXAPI_API_KEY`, then:

```bash
# WeChat Official Account articles: $0.02 a call
curl -G "https://api.dataxapi.com/v1/wechat_mp/accounts/articles/list" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  --data-urlencode 'id=gh_13c97ab93ce8'
```

The same call in Python:

```python
# pip install dataxapi
from dataxapi import DataXAPI

dx = DataXAPI()  # DATAXAPI_API_KEY
result = dx.wechat_mp.accounts.articles.list(id="gh_13c97ab93ce8")
for item in result["data"]["items"]:
    print(item)
print(result["meta"]["billing"]["amount"])
```

Track multiple WeChat Official Accounts in [Google Sheets](examples/google-sheets/README.en.md). Paste your list, set a start date and a budget per run, then append new articles. Each update shows the cost and which accounts still need checking.

## Build a weekly industry digest from two WeChat Official Accounts

On Dec 26, 2026 we used DataXAPI with two known WeChat Official Account IDs. One public index page per account (`wechat_mp.accounts.articles.list`, 2 × $0.02) yielded 41 and 10 articles from the past week. An editor picked two, fetched their full text by URL (`wechat_mp.articles.get`, 2 × $0.02) and wrote one sentence per story in a CSV with source links. We spent $0.08, the cap for this run. Stop at the index for $0.04.

Both picks came from the first account. These are human summaries with titles and links masked. Read counts aren’t included. Any AI fees are separate.

| Date UTC | Pick | Summary | Source |
| --- | --- | --- | --- |
| Dec 25 | A | Researchers describe how to spot an AI agent acting beyond its permissions during a task. | Link A |
| Dec 22 | B | A trapped-ion computing firm delivered a system and plans to fund larger machines and core components. | Link B |

Use Python 3.9+ and set `DATAXAPI_API_KEY`. Run `git clone https://github.com/data-x-api/wechat-api.git` once and work from the `wechat-api` directory. Omit `--yes` for a free estimate.

This script accepts only IDs starting with `gh_`. Put two distinct IDs in `accounts.txt`, one per line. In an interactive terminal, enter one or two story numbers separated by a space, then read each article and type a summary. Press Enter without a number to stop. Rerun it yourself next week. A busy account can fill a page in less than a week, so this won’t give you a complete archive.

`python3 examples/editor_week.py accounts.txt --english --yes`

AI assistants should call the endpoints directly and skip the interactive script. Ask your AI “Use DataXAPI to list this week’s stories on page one of each WeChat account. Wait for me to pick up to two. Read those in full, then give me one sentence per story with date and source link. Cap API spend at $0.08.”

## What you get

A real call of 2026-12-25, `wechat_mp.accounts.articles.list` with `id=gh_240fbf8b33e4`: 40 items for $0.02. Some of them:

| Content | Published |
|---|---|
| 算力阶级 | 2026-12-24 |
| 今年最火的小生意，两个月赚了上千万 | 2026-12-24 |
| 对标星链四代路线，510所博士创业卫星电推进器，一年半获四轮融资丨36氪… | 2026-12-24 |
| 人类首次：星舰实现「一塔双捕」，火箭完全复用时代正在到来 | 2026-12-24 |
| 蛰伏5年，奔驰宝马们的反击战哑火了丨深氪 | 2026-12-24 |

Fields of each item: `id`, `url`, `type`, `title`, `text`, `published_at`, `author.id`.

Every endpoint answers in one shape: a list in `data.items` or one object in `data.item`, the next page in `page.next_cursor`, what the call cost in `meta.billing.amount`. A field the platform does not give is `null` and named in `meta.unavailable`.

## All 35 endpoints

### Official Accounts (公众号)

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [WeChat Official Account articles](https://dataxapi.com/apis/wechat_mp/accounts/articles/list/?ref=gh-wechat-api) | Get a page of the articles a WeChat Official Account published, newest first: title, digest, link, time published. Each also says whether it was the lead article or one below, its format and cover. The page's articles tab by default; its videos or pictures tab when asked. | $0.02 a call | `wechat_mp.accounts.articles.list` |
| [WeChat Official Account article detail](https://dataxapi.com/apis/wechat_mp/articles/get/?ref=gh-wechat-api) | Get one WeChat Official Account article by its link: title, text, time published, the account's name and IDs. It also says whether it was the lead article or one below, its format, cover, digest, byline, "read the original" link and the IP location it was posted from. | $0.02 a call | `wechat_mp.articles.get` |
| [WeChat Official Account live search](https://dataxapi.com/apis/wechat/accounts/search/?ref=gh-wechat-api) | Find WeChat Official Accounts and service accounts for search terms through WeChat Search, closest first, possibly followed by less related ones: original ID, WeChat ID, name, bio, avatar, whether verified, owner, number of original articles. Charged per call; no followers or reads, for estimates of those use wechat_mp.accounts.search. | $0.02 a call | `wechat.accounts.search` |
| [WeChat Official Account article stats](https://dataxapi.com/apis/wechat_mp/articles/metrics/?ref=gh-wechat-api) | Get the current counts of a WeChat Official Account article by its long link: reads, likes, recommends, shares, saves, comments. | $0.02 a call | `wechat_mp.articles.metrics` |
| [WeChat Official Account article comments](https://dataxapi.com/apis/wechat_mp/articles/comments/list/?ref=gh-wechat-api) | Get a page of the featured comments on a WeChat Official Account article by its link: text, commenter, likes, reply count, time posted, IP location, whether it is pinned. | $0.02 a call | `wechat_mp.articles.comments.list` |
| [WeChat Official Account profile](https://dataxapi.com/apis/wechat_mp/accounts/get/?ref=gh-wechat-api) | Get a WeChat Official Account by its original ID: name, IP location, number of original articles, the linked Channels account, whether it is banned. | $0.02 a call | `wechat_mp.accounts.get` |
| [WeChat Official Account article with its stats](https://dataxapi.com/apis/wechat_mp/articles/full/get/?ref=gh-wechat-api) | Get a WeChat Official Account article and its current counts in one call by its long link: title, text, time published, the account, and reads, likes, recommends, shares, saves and comments. | $0.04 a call | `wechat_mp.articles.full.get` |
| [WeChat Official Account low-follower viral articles](https://dataxapi.com/apis/wechat_mp/articles/trending/?ref=gh-wechat-api) | Get the day's list of WeChat Official Account articles read far beyond their account's usual readership, from the last 3, 7 or 30 days, ranked, with reads, likes, recommends, shares, comments and how many times the usual reads they got. | $0.06 a call | `wechat_mp.articles.trending` |
| [WeChat Official Account comment replies](https://dataxapi.com/apis/wechat_mp/comments/replies/list/?ref=gh-wechat-api) | Get the replies under one comment on a WeChat Official Account article, by the comment's ID and the article's link: text, replier, likes, time posted, IP location, which reply each answers. The first batch only; no further pages. | $0.02 a call | `wechat_mp.comments.replies.list` |
| [WeChat Official Account name search](https://dataxapi.com/apis/wechat_mp/accounts/search/?ref=gh-wechat-api) | Find WeChat Official Accounts by name or keyword, closest first: original ID, WeChat ID, name, avatar, owner, and a third-party database's estimates of active followers, lead-article reads and likes, and articles a week (not official, possibly months old). Charged per account; limit sets how many (5 by default, at most 15). Needing the ID and not the estimates, wechat.accounts.search, charged per call, costs less. | $0.05635 an item, at most $0.84525 a call | `wechat_mp.accounts.search` |
| [WeChat Official Account owner](https://dataxapi.com/apis/wechat_mp/accounts/owner/get/?ref=gh-wechat-api) | Get who a WeChat Official Account is registered to, by its original ID: the owner's name, type, registration number, country, verification status, kind and date, and the account's registration date and authorised third-party services. | $0.1 a call | `wechat_mp.accounts.owner.get` |
| [WeChat Official Account 100k+ article ranking](https://dataxapi.com/apis/wechat_mp/articles/top_reads/list/?ref=gh-wechat-api) | Get up to 50 articles with 100,000+ reads for a category and day with summaries and engagement. Yesterday’s chart updates daily at 18:30 UTC+8. | $0.012 a call | `wechat_mp.articles.top_reads.list` |

### WeChat Channels (视频号)

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [WeChat Channels video search](https://dataxapi.com/apis/wechat_channels/videos/search/?ref=gh-wechat-api) | Get a page of WeChat Channels videos for search terms through WeChat Search, by relevance, newest or hottest, filtered by time posted: description, the account's name and avatar, time published, likes and saves, length, cover. WeChat Search gives no account ID, and a video's ID is an encrypted one starting with export/: given as export_id to wechat_channels.videos.get it yields the numeric ID, the video file's address and the key that decrypts it; it expires, so use it soon. | $0.02 a call | `wechat_channels.videos.search` |
| [WeChat Channels video detail](https://dataxapi.com/apis/wechat_channels/videos/get/?ref=gh-wechat-api) | Get one WeChat Channels video by its ID, a search result's export/ ID or its share link: description, author, time published, likes, comments, forwards, saves, and the video file's address with the key that decrypts it. | $0.02 a call | `wechat_channels.videos.get` |
| [WeChat Channels account videos](https://dataxapi.com/apis/wechat_channels/users/videos/list/?ref=gh-wechat-api) | Get a page of the videos a WeChat Channels account published, newest first, by the account's ID: description, time published, likes, comments, forwards, saves, length. | $0.02 a call | `wechat_channels.users.videos.list` |
| [WeChat Channels account search](https://dataxapi.com/apis/wechat_channels/users/search/?ref=gh-wechat-api) | Find WeChat Channels accounts by name: the name has to match exactly, and every account of that name is returned, with its ID, name, signature, avatar, whether it is verified and what the verification says. The ID can be passed to the Channels profile, video list, live replay and other endpoints. | $0.06 a call | `wechat_channels.users.search` |
| [WeChat Channels video comments](https://dataxapi.com/apis/wechat_channels/videos/comments/list/?ref=gh-wechat-api) | Get a page of top-level comments on a WeChat Channels video by its ID: text, commenter, likes, time posted, IP location. | $0.02 a call | `wechat_channels.videos.comments.list` |
| [WeChat Channels video share link](https://dataxapi.com/apis/wechat_channels/videos/share_link/get/?ref=gh-wechat-api) | Make a link that opens a WeChat Channels video in WeChat, by the video's ID (it starts with weixin.qq.com/sph/). Each call makes a different link for the same video, and an older one still leads to it; a link cannot be built from the ID. | $0.02 a call | `wechat_channels.videos.share_link.get` |
| [WeChat Channels account profile](https://dataxapi.com/apis/wechat_channels/users/get/?ref=gh-wechat-api) | Get a WeChat Channels account by its ID: name, signature, avatar, IP location, number of videos. | $0.02 a call | `wechat_channels.users.get` |
| [WeChat Channels video stats](https://dataxapi.com/apis/wechat_channels/videos/metrics/?ref=gh-wechat-api) | Get the latest counts of a WeChat Channels video by its ID: likes, comments, shares, saves, with its description and account. They are not read at the moment of the call and may be a few hours old; the answer says when they were taken. Cheaper than the whole video. | $0.015 a call | `wechat_channels.videos.metrics` |
| [WeChat Channels live replays](https://dataxapi.com/apis/wechat_channels/users/live_replays/list/?ref=gh-wechat-api) | Get the replays of a WeChat Channels account's live streams by the account's ID, newest first, the first page only (up to 59 seen on one): title, time, length, cover, and the replay video's likes, comments, forwards and saves (the counts of the replay as a video, not the stream's viewers or the likes in its room). | $0.02 a call | `wechat_channels.users.live_replays.list` |
| [WeChat Channels video transcript](https://dataxapi.com/apis/wechat_channels/videos/transcript/get/?ref=gh-wechat-api) | Give a WeChat Channels video's share link, ID or a search result's export/ ID and get what is said in it: the whole text, each sentence with its start and end time, and ready SRT subtitles, with the caption, author and length; speakers can be told apart. The Channels file is decrypted for you. Charged a call, plus by the minute of video when its speech is recognised. A video of up to 5 minutes comes back as text; one over 5 minutes and up to 2 hours is answered at once with a job: call again with it a little later for the text, charged by its actual minutes and only when the text is delivered. | $0.02 a call, plus $0.0038 a minute of video | `wechat_channels.videos.transcript.get` |
| [WeChat Channels account collections](https://dataxapi.com/apis/wechat_channels/users/collections/list/?ref=gh-wechat-api) | Get every public collection of a WeChat Channels account by the account's ID: name, description, cover, number of videos, when it was last updated. A collection's ID is what the endpoint that lists its videos takes. | $0.02 a call | `wechat_channels.users.collections.list` |
| [WeChat Channels collection videos](https://dataxapi.com/apis/wechat_channels/collections/videos/list/?ref=gh-wechat-api) | Get a page of the videos in a WeChat Channels collection by the collection's ID, in the collection's own order (oldest first), 20 a page: description, author, time published, likes, comments, forwards, saves. | $0.02 a call | `wechat_channels.collections.videos.list` |
| [WeChat Channels comment replies](https://dataxapi.com/apis/wechat_channels/comments/replies/list/?ref=gh-wechat-api) | Get a page of the replies under a comment on a WeChat Channels video, by the comment's and the video's IDs: text, replier, likes, time posted, IP location, which reply each answers. About 10 a page, with further pages. | $0.015 a call | `wechat_channels.comments.replies.list` |
| [WeChat Channels video download](https://dataxapi.com/apis/wechat_channels/videos/media/get/?ref=gh-wechat-api) | Give a WeChat Channels video by its ID, share link or a search result's export/ ID and get the video file's address (with width, height, size and length), the cover, and the method and key that decrypt it: only the first 131072 bytes of a Channels file are encrypted, and once decrypted as decrypt says, it is a playable MP4. Use the address and key of one answer together; no headers are needed. Once the address stops working, another call gives a new pair. | $0.02 a call | `wechat_channels.videos.media.get` |

### WeChat Search, WeChat Index and mini programs

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [WeChat Search articles and videos](https://dataxapi.com/apis/wechat/posts/search/?ref=gh-wechat-api) | Get a page of WeChat Search results for search terms: Official Account articles and Channels videos mixed, each saying in type whether it is an article or a video; by relevance, newest or hottest, filtered by time posted, or articles only or videos only: title or description, the source account's name, time published, an article's link (with a band of reads on some), a video's likes and saves. WeChat Search gives no account ID. | $0.02 a call | `wechat.posts.search` |
| [WeChat Index](https://dataxapi.com/apis/wechat/index/keywords/history/?ref=gh-wechat-api) | Get a keyword's WeChat Index over the last 30 days, one figure a day. The WeChat Index is WeChat's score of attention across its search, articles, Moments and more, not a count of searches, and is not comparable with Douyin's or Xiaohongshu's; days are calendar days in China time (UTC+8). | $0.1 a call | `wechat.index.keywords.history` |
| [WeChat Search suggestions](https://dataxapi.com/apis/wechat/keywords/related/?ref=gh-wechat-api) | Get the suggestions WeChat Search lists in its search box for a keyword, in the order it lists them, about 10 at a time. The words and their places only, with no index. | $0.1 a call | `wechat.keywords.related` |
| [WeChat mini program search](https://dataxapi.com/apis/wechat/miniprograms/search/?ref=gh-wechat-api) | Find WeChat mini programs for search terms through WeChat Search, the first page (about 25): name, description, icon, original ID and AppID, the owner's name and whether it is verified, how many used it lately as the platform shows it, and whether it is a mini game. | $0.1 a call | `wechat.miniprograms.search` |
| [WeChat AI Search answers (beta)](https://dataxapi.com/apis/wechat/ai_search/get/?ref=gh-wechat-api) | Get WeChat AI Search answers with sources and follow-ups. Allow about 43 minutes for slow responses and submit one at a time. Options include full or mention-only screenshots. Collected while signed in. Account history may affect the answer. | From $0.25356, at most $0.27648 with every option | `wechat.ai_search.get` |

### Backup versions of the endpoints above

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [WeChat Channels account profile (backup)](https://dataxapi.com/apis/wechat_channels/backup/users/get/?ref=gh-wechat-api) | The backup of wechat_channels.users.get: the same parameters and result, priced on its own. No number of videos. | $0.03 a call | `wechat_channels.backup.users.get` |
| [WeChat Channels account videos (backup)](https://dataxapi.com/apis/wechat_channels/backup/users/videos/list/?ref=gh-wechat-api) | The backup of wechat_channels.users.videos.list: the same parameters and result, priced on its own. | $0.06 a call | `wechat_channels.backup.users.videos.list` |
| [WeChat Search articles and videos (backup)](https://dataxapi.com/apis/wechat/backup/posts/search/?ref=gh-wechat-api) | The backup of wechat.posts.search: the same parameters and result, priced on its own. Videos come without saves. | $0.1 a call | `wechat.backup.posts.search` |
| [WeChat Channels video search (backup)](https://dataxapi.com/apis/wechat_channels/backup/videos/search/?ref=gh-wechat-api) | The backup of wechat_channels.videos.search: the same parameters and result, priced on its own. No saves. | $0.1 a call | `wechat_channels.backup.videos.search` |

## Use it in Claude, Cursor or ChatGPT (MCP)

The one-command way is [above](#let-your-ai-use-it-one-command). To set it up by hand, get a key first. Claude Code:

```bash
claude mcp add --transport http --scope user dataxapi https://api.dataxapi.com/mcp --header "Authorization: Bearer $DATAXAPI_API_KEY"
```

Cursor, in `~/.cursor/mcp.json`:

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

ChatGPT and Claude on the web or desktop: add a custom connector with the address `https://api.dataxapi.com/mcp` and sign in to DataXAPI when asked. No key to paste.

Then ask in plain words, for example: "List the latest articles of the Official Account 36氪, then read the newest one and tell me how many reads it has." Your AI can look up endpoints and prices free before it spends anything.

## Questions

### Do I need a WeChat account or a QR login?

No. One DataXAPI key is all you need. You sign up with an email address or a Google account.

### How is this different from WeChat's own API?

[WeChat's developer interfaces](https://developers.weixin.qq.com/doc/subscription/guide/dev/) let an Official Account's own server work on that account: publish, manage comments on its own articles, read its followers. Their directory has no interface to search articles or read another account. DataXAPI reads any public account's articles, by link or by the account's `gh_` ID.

### What does a read count of 100001 mean?

WeChat shows only "100k+" (10万+) above that point. It is recorded as 100001, and `approximate` in the answer marks it as a lower bound.

### How do I collect WeChat Official Account data? Past articles, reads and comments in bulk

4 ways: your own account's numbers are in the Official Account back end's analytics, and the official interface also serves only the accounts you run; other people's articles can be copied by hand, exported with an open-source tool, or read in bulk through a data API. With DataXAPI a page of about 10 of an account's past articles is $0.02, and an article's reads, likes, ‘wows’ and shares $0.02, with no WeChat or Official Account of yours. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.1, charged at each endpoint’s price.

The whole answer: https://dataxapi.com/answers/how-to-collect-wechat-official-account-data/?ref=gh-wechat-api

### Which APIs get WeChat Official Account data: past articles, full text, reads, comments?

All of them. WeChat's own interface only manages an account you run. DataXAPI has Official Account endpoints that read any public account on one key: past articles, full text, reads and likes, comments and replies, the account and who is behind it. The $0.1 trial credit is spent at each endpoint’s price. Failed calls are free.

The whole answer: https://dataxapi.com/answers/wechat-official-account-data-apis/?ref=gh-wechat-api

### Is there an API for a WeChat article's read count? Reads, likes, recommends and shares by its link

1 call an article: wechat_mp.articles.metrics takes the article's long link and gives its reads, likes, recommends, shares, saves and comments as they are now, at $0.02 an article; it works on anyone's account, with no login. DataXAPI reads WeChat Official Accounts with 10+ endpoints, from $0.012 a call; failed calls are free. Trial credit: $0.1, charged at each endpoint’s price.

The whole answer: https://dataxapi.com/answers/wechat-article-read-count-api/?ref=gh-wechat-api

### WeChat MCP server: Official Accounts and Channels in Claude and Cursor

DataXAPI's MCP server has 10+ Official Account, 10+ Channels and 7 WeChat Search endpoints: articles in full with their reads and comments, Channels videos and comments, and WeChat Search results. In Claude, Cursor or ChatGPT you ask in a sentence, with no WeChat account of yours, from $0.02 a call. The $0.1 trial credit is spent at each endpoint’s price. Failed calls are free.

The whole answer: https://dataxapi.com/answers/wechat-mcp/?ref=gh-wechat-api

### Am I charged when a call fails?

No, errors are not charged. `meta.billing.amount` in each answer is what that call cost, in US dollars.

### How do I get the next page?

Where an answer has a `page.next_cursor`, send it back as `cursor` with the same parameters. Each page is a call of its own.

## Related repositories

- [social-media-export](https://github.com/data-x-api/social-media-export): export posts and comments from 15 platforms by keyword to CSV and JSON
- [bulk-video-transcripts](https://github.com/data-x-api/bulk-video-transcripts): transcripts of YouTube, TikTok and Chinese videos in bulk
- [social-media-monitor](https://github.com/data-x-api/social-media-monitor): watch accounts and keywords every day, reports to Slack or Discord
- [hot-search-archive](https://github.com/data-x-api/hot-search-archive): the hot search lists of Weibo, Douyin, Zhihu, Bilibili and Kuaishou, archived every day, free to download
- [xiaohongshu-mcp-no-login](https://github.com/data-x-api/xiaohongshu-mcp-no-login): a Xiaohongshu (RedNote) MCP server that needs no login
- [wechat-mcp-no-login](https://github.com/data-x-api/wechat-mcp-no-login): a WeChat Official Accounts MCP server that needs no login
- [wechat-article-export](https://github.com/data-x-api/wechat-article-export): export WeChat Official Account articles to Markdown and CSV
- [wechat-rss](https://github.com/data-x-api/wechat-rss): WeChat Official Accounts as RSS feeds
- [wechat-channels-videos-export](https://github.com/data-x-api/wechat-channels-videos-export): every video of a WeChat Channels account to CSV, with transcripts and video files
- Other platforms: [Douyin](https://github.com/data-x-api/douyin-api), [Xiaohongshu (RedNote)](https://github.com/data-x-api/xiaohongshu-api), [WeChat Channels](https://github.com/data-x-api/wechat-channels-api), [Weibo](https://github.com/data-x-api/weibo-api), [Bilibili](https://github.com/data-x-api/bilibili-api), [Zhihu](https://github.com/data-x-api/zhihu-api), [Kuaishou](https://github.com/data-x-api/kuaishou-api), [AI answers](https://github.com/data-x-api/ai-answers-api), [E-commerce](https://github.com/data-x-api/ecommerce-data-api), [TikTok](https://github.com/data-x-api/tiktok-api), [X (Twitter)](https://github.com/data-x-api/x-twitter-api), [YouTube](https://github.com/data-x-api/youtube-api), [Reddit](https://github.com/data-x-api/reddit-api), [Instagram](https://github.com/data-x-api/instagram-api), [Ad libraries](https://github.com/data-x-api/ad-library-api)
- [Guides and every endpoint's page](https://github.com/data-x-api/dataxapi)

## License

MIT

<sub>Endpoints and prices from the DataXAPI catalog d47997e3f68b38b0, price book 197; [dataxapi.com/apis](https://dataxapi.com/apis/?ref=gh-wechat-api) has the current ones.</sub>
