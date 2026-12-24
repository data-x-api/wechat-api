#!/usr/bin/env python3
"""公众号增量周报：一批公众号自上次运行以来新发的文章，连同阅读、点赞、推荐（在看）、分享、收藏、评论数，
写成一份 Markdown 周报和一份 CSV。设成每周定时跑，每周一份。说明见 weekly_report.md。

    python3 weekly_report.py accounts.txt          # 只报价，不调用
    python3 weekly_report.py accounts.txt --yes    # 真跑

accounts.txt 一行一个公众号：名字或 gh_ 开头的原始编号，# 开头的行不读。
每次调用 $0.02，失败不扣费：每个号每页文章列表 1 次；每篇新文章读数 1 次；按名字填的号第一次多 1 次找编号，
之后记在状态文件里不再花。一轮最多花 --max-spend（默认 $1），到了就停，没读到数的文章照样列出。
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from pathlib import Path

from dataxapi import Api, ApiError, cell, need_key

SOURCE = "recipe-wechat-weekly"
SIGN_UP = f"https://dataxapi.com/zh/signin/?button={SOURCE}"
PRICE = Decimal("0.02")  # 三个接口都是这个价，现价见 https://dataxapi.com/zh/apis/wechat_mp/articles/metrics/?ref=recipe-wechat-weekly
BEIJING = timezone(timedelta(hours=8))
COLUMNS = ["公众号", "发布时间", "标题", "链接", "位置", "阅读", "点赞", "推荐", "分享", "收藏", "评论", "约数", "没取到"]


class OverBudget(Exception):
    pass


class UnknownName(Exception):
    pass


class Run:
    """一轮运行：所有调用都经过这里，花到上限就不再调。"""

    def __init__(self, max_spend: Decimal):
        self.api, self.max_spend = Api(SOURCE), max_spend

    def call(self, endpoint: str, **params) -> dict:
        if self.api.charged + PRICE > self.max_spend:
            raise OverBudget(f"本轮已花 ${self.api.charged}，再调会超过上限 ${self.max_spend}")
        return self.api.call(endpoint, **params)


def resolve(run: Run, account: str, known: dict) -> str:
    if account.startswith("gh_"):
        return account
    if account in known:
        return known[account]
    items = run.call("wechat.accounts.search", query=account)["data"]["items"]
    for item in items:
        if item.get("name") == account:
            known[account] = item["id"]
            return item["id"]
    near = "、".join(f"{i.get('name')}（{i.get('id')}）" for i in items[:5]) or "没有"
    raise UnknownName(f"没有名字完全是“{account}”的公众号，相近的：{near}。在号单里改成准确的名字或 gh_ 编号")


def moment(value: str | None) -> datetime | None:
    return datetime.fromisoformat(value.replace("Z", "+00:00")) if value else None


def key(article: dict) -> str:
    return article.get("id") or article.get("url") or ""


def new_articles(run: Run, account_id: str, since: datetime, max_pages: int) -> tuple[list[dict], str | None]:
    """从新到旧翻页，翻到比 since 早的文章就停。第二个值：没翻到头时说为什么停。"""
    found, cursor = [], None
    for page in range(max_pages):
        try:
            answer = run.call("wechat_mp.accounts.articles.list", id=account_id, cursor=cursor, view="full")  # full 才带头条还是次条，价格一样
        except OverBudget:
            if page == 0:
                raise
            return found, "到了本轮花费上限，调高 --max-spend"
        items = answer["data"]["items"]
        have = {key(i) for i in found}
        found += [i for i in items if (moment(i.get("published_at")) or since) > since and key(i) not in have]
        cursor = (answer.get("page") or {}).get("next_cursor")
        if not cursor or not items or (moment(items[-1].get("published_at")) or since) <= since:
            return found, None
    return found, f"翻了 {max_pages} 页，调高 --max-pages 或改成每天跑"


def read_metrics(run: Run, row: dict, url: str) -> None:
    item = run.call("wechat_mp.articles.metrics", url=url, view="full")["data"]["item"]  # full 才带推荐（在看），价格一样
    m = item.get("metrics") or {}
    approx = [a.get("field", "") for a in item.get("approximate") or []]
    row.update({
        "阅读": m.get("views"),  # 平台只给“10万+”时是 100001，“约数”一列标出
        "点赞": m.get("likes"), "推荐": (item.get("ext") or {}).get("recommends"),
        "分享": m.get("shares"), "收藏": m.get("favorites"), "评论": m.get("comments"),
        "约数": "、".join(approx),
    })


def markdown(rows: list[dict], notes: list[str], started: datetime, run: Run) -> str:
    day = started.astimezone(BEIJING).strftime("%Y-%m-%d")
    lines = [f"# 公众号周报 {day}", "", f"{len(rows)} 篇新文章，调用 {run.api.calls} 次，花费 ${run.api.charged}。", ""]
    for account in dict.fromkeys(r["公众号"] for r in rows):
        mine = [r for r in rows if r["公众号"] == account]
        lines += [f"## {account}（{len(mine)} 篇）", "", "| 发布时间 | 标题 | 位置 | 阅读 | 点赞 | 推荐 | 分享 | 收藏 | 评论 |", "|---|---|---|---|---|---|---|---|---|"]
        for r in mine:
            title = (r["标题"] or "").replace("|", "\\|")
            nums = [r.get(k) if r.get(k) is not None else "" for k in ("阅读", "点赞", "推荐", "分享", "收藏", "评论")]
            if "metrics.views" in (r.get("约数") or ""):
                nums[0] = "10万+"
            lines.append(f"| {r['发布时间']} | [{title}]({r['链接']}) | {r['位置']} | " + " | ".join(map(str, nums)) + " |")
        lines.append("")
    if notes:
        lines += ["## 说明", ""] + [f"- {n}" for n in notes] + [""]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="公众号增量周报：上次运行以来的新文章和它们的阅读数")
    parser.add_argument("accounts", help="一行一个公众号名字或 gh_ 编号的文本文件")
    parser.add_argument("--out-dir", default="wechat-weekly", help="周报、CSV 和状态文件放在这里")
    parser.add_argument("--days", type=int, help="不看上次运行时间，固定取最近几天（不设：上次运行以来，第一次取 7 天）")
    parser.add_argument("--max-pages", type=int, default=3, help="每个号最多翻几页文章列表（一页约 10 篇）")
    parser.add_argument("--max-spend", type=Decimal, default=Decimal("1"), help="本轮最多花多少美元，到了就停")
    parser.add_argument("--no-metrics", action="store_true", help="只列新文章，不取阅读数（每篇省 $0.02）")
    parser.add_argument("--yes", action="store_true", help="确认调用（不加只报价）")
    args = parser.parse_args()

    accounts = [l.strip() for l in Path(args.accounts).read_text(encoding="utf-8").splitlines() if l.strip() and not l.strip().startswith("#")]
    out = Path(args.out_dir)
    state_file = out / "state.json"
    state = json.loads(state_file.read_text(encoding="utf-8")) if state_file.exists() else {}
    for part in ("ids", "since", "seen"):  # seen：没补完的号已经报过的文章编号
        state.setdefault(part, {})
    lookups = sum(1 for a in accounts if not a.startswith("gh_") and a not in state["ids"])
    print(f"{len(accounts)} 个号：文章列表每号每页 ${PRICE}（发得多的号会翻页，最多 {args.max_pages} 页），"
          + ("" if args.no_metrics else f"每篇新文章读数 ${PRICE}，")
          + (f"{lookups} 个按名字填的号先找编号各 ${PRICE}，" if lookups else "")
          + f"本轮最多花 ${args.max_spend}。失败不扣费。")
    if not args.yes:
        print("加 --yes 真跑。")
        return
    need_key(SIGN_UP)

    run, started = Run(args.max_spend), datetime.now(timezone.utc)
    rows, notes = [], []
    for account in accounts:
        last = moment(state["since"].get(account))
        since = started - timedelta(days=args.days) if args.days else (last or started - timedelta(days=7))
        try:
            account_id = resolve(run, account, state["ids"])
            articles, cut = new_articles(run, account_id, since, args.max_pages)
        except UnknownName as error:
            notes.append(f"{account}：{error}")
            continue
        except OverBudget as error:
            notes.append(f"{account}：没取，{error}。下次运行会从上次取到的时间接着取")
            continue
        except ApiError as error:
            notes.append(f"{account}：没取到，{error}。下次运行会从上次取到的时间接着取")
            continue
        seen = set(state["seen"].get(account, []))
        fresh = [a for a in articles if key(a) not in seen]  # 上一轮报过的不再列、不再取读数
        if cut:  # 没翻到头：起点不动，下一轮把更早的补上，这轮报过的记下来跳过
            state["seen"][account] = sorted(seen | {key(a) for a in articles})
            earliest = min(moment(a["published_at"]) for a in articles).astimezone(BEIJING)
            notes.append(f"{account}：只取到 {earliest:%m-%d %H:%M} 以后的，更早的下一轮接着补（{cut}）")
        else:
            state["since"][account] = started.isoformat()  # 这个号取完了，下次从这里接着取
            state["seen"].pop(account, None)
        if not fresh and not cut:
            notes.append(f"{account}：{since.astimezone(BEIJING):%m-%d %H:%M} 以来没有新文章")
        for item in fresh:
            position = (item.get("ext") or {}).get("position")
            rows.append({
                "公众号": account,
                "发布时间": moment(item["published_at"]).astimezone(BEIJING).strftime("%Y-%m-%d %H:%M"),
                "标题": item.get("title"), "链接": item.get("url"),
                "位置": "头条" if position == 1 else (f"第 {position} 条" if position else ""),
            })

    unread = 0
    for row in rows if not args.no_metrics else []:
        try:
            read_metrics(run, row, row["链接"])
        except OverBudget:
            row["没取到"], unread = "超过本轮花费上限，没读数", unread + 1
        except ApiError as error:
            row["没取到"] = str(error)
            notes.append(f"{row['公众号']}《{row['标题']}》没读到数：{error}")
    if unread:
        notes.append(f"{unread} 篇超过本轮花费上限 ${args.max_spend} 没读数；要读全，调高 --max-spend")

    out.mkdir(parents=True, exist_ok=True)
    name = started.astimezone(BEIJING).strftime("%Y-%m-%d-%H%M")  # 同一天跑两次不互相覆盖
    with (out / f"{name}.csv").open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows({k: cell(v) for k, v in row.items()} for row in rows)
    (out / f"{name}.md").write_text(markdown(rows, notes, started, run), encoding="utf-8")
    state_file.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"写好 {out / (name + '.md')} 和 {out / (name + '.csv')}：{len(rows)} 篇新文章，调用 {run.api.calls} 次，实际花费 ${run.api.charged}。")
    for note in notes:
        print(f"  {note}", file=sys.stderr)


if __name__ == "__main__":
    main()
