"""Pick up to two stories from this week's public articles, then write a line on each."""
import argparse
import csv
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from dataxapi import Api, ApiError, cell, need_key


def article_link(url):
    link = urlsplit(url)
    if link.hostname != "mp.weixin.qq.com":
        return ""
    query = [(k, v) for k, v in parse_qsl(link.query) if k in {"__biz", "mid", "idx", "sn"}]
    return urlunsplit(("https", link.hostname, link.path, urlencode(query), ""))


def brief(api, accounts, output):
    cutoff = datetime.now(timezone.utc) - timedelta(days=7)
    articles = {}
    for account in accounts:
        page = api.call("wechat_mp.accounts.articles.list", id=account, max_price="0.02")
        for item in page["data"]["items"]:
            stamp = item.get("published_at")
            if stamp and item.get("url") and datetime.fromisoformat(stamp.replace("Z", "+00:00")) >= cutoff:
                articles[item.get("id") or item["url"]] = item
    choices = list(articles.values())
    if not choices:
        sys.exit("No dated links in the past seven days / 近七天没有可选文章")
    for i, item in enumerate(choices, 1):
        print(i, item["published_at"], item.get("title"))
    numbers = input("Pick 1–2 numbers or Enter to stop / 输入一至两个序号，空格分隔，回车跳过 > ").split()
    if not numbers:
        return
    if len(numbers) > 2 or not all(n.isdecimal() and 1 <= int(n) <= len(choices) for n in numbers):
        sys.exit("Invalid selection / 序号有误，未取正文")
    with output.open("x", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["published_at", "title", "summary", "url"])
        for n in dict.fromkeys(map(int, numbers)):
            article = choices[n - 1]
            detail = api.call("wechat_mp.articles.get", url=article["url"], max_price="0.02")["data"]["item"]
            print(article.get("title"), detail.get("text") or "[no text / 无正文]", sep="\n")
            summary = input("Your one-line summary / 写一句摘要 > ") if detail.get("text") else ""
            writer.writerow(map(cell, [article["published_at"], article.get("title"), summary, article_link(article["url"])]))
            f.flush()
    print(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("accounts", help="One gh_ ID per line / 每行一个 gh_ 原始编号")
    parser.add_argument("--yes", action="store_true")
    parser.add_argument("--english", action="store_true", help="Use English API errors and key instructions")
    args = parser.parse_args()
    accounts = Path(args.accounts).read_text(encoding="utf-8-sig").split()
    if len(set(accounts)) != 2 or len(accounts) != 2 or not all(re.fullmatch(r"gh_[a-zA-Z0-9]+", a) for a in accounts):
        parser.error("Two distinct gh_ IDs / 请填两个不同的 gh_ 原始编号")
    output = Path(datetime.now().strftime("brief-%Y-%m-%d-%H%M%S.csv"))
    print("Cap / 上限 $0.08 (2 × $0.02 + up to 2 × $0.02)")
    if args.yes:
        if not sys.stdin.isatty():
            sys.exit("Run in an interactive terminal to select stories / 请在交互式终端选稿，未发起调用")
        need_key("https://dataxapi.com/zh/signin/?button=gh-wechat-api")
        api = Api("gh-wechat-api")
        try:
            brief(api, accounts, output)
        except ApiError as error:
            sys.exit(str(error))
        finally:
            print(f"Charged / 实扣 ${api.charged}")
