"""DataXAPI 的最小客户端：只用标准库，Python 3.9 以上。

Key 放在环境变量 DATAXAPI_API_KEY。出错不扣费；遇到限流、服务端错误或断线，用同一个编号自动重试一次，不会扣两次。
每次调用实际扣了多少，累计在 Api.charged（美元）。
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
import uuid
from decimal import Decimal
from http.client import HTTPException
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import HTTPRedirectHandler, Request, build_opener

BASE = "https://api.dataxapi.com/v1/"
EN = "--english" in sys.argv[1:]  # 脚本加了 --english，屏幕输出和表头就用英文
LIST_PARAMS = {"ids", "keywords"}  # 带这两个参数时用 POST 和 JSON 请求体


def say(zh: str, en: str) -> str:
    return en if EN else zh


class Stay(HTTPRedirectHandler):
    """不跟跳转：urllib 跳到别的域名也会带着 Key。"""

    def redirect_request(self, *_):
        return None


urlopen = build_opener(Stay).open


class ApiError(Exception):
    code: str | None = None  # 接口回的错误代码，比如 not_found


class Api:
    def __init__(self, source: str, key: str | None = None):
        self.key = key if key is not None else os.environ.get("DATAXAPI_API_KEY", "")
        self.source = source
        self.calls, self.charged = 0, Decimal(0)

    def _paid(self, body: dict) -> Decimal:
        meta = body.get("meta") or {}
        amount = (meta.get("billing") or {}).get("amount")
        if meta.get("replayed") and body.get("request_id"):  # 重发要回来的是上次的结果，扣费记在上次那笔上
            ask = Request(f"{BASE}calls/{body['request_id']}", headers={"Authorization": f"Bearer {self.key}", "User-Agent": self.source})
            try:
                with urlopen(ask, timeout=30) as response:
                    amount = (json.load(response).get("data") or {}).get("charged", amount)
            except (OSError, ValueError, HTTPException):
                pass
        return Decimal(str(amount or 0))

    def call(self, endpoint: str, *, max_price: str | None = None, idempotency_key: str | None = None, **params) -> dict:
        params = {k: v for k, v in params.items() if v not in (None, "", [])}
        url = BASE + endpoint.replace(".", "/")
        headers = {
            "Authorization": f"Bearer {self.key}",
            "X-Source": self.source,
            "User-Agent": self.source,
            "Idempotency-Key": idempotency_key or str(uuid.uuid4()),  # 重试时用同一个，保证最多扣一次；自己给一个，中断后重跑也只扣一次
        }
        if max_price is not None:
            headers["X-Max-Price"] = max_price  # 这次可能超过它就拒绝执行，不扣费
        if LIST_PARAMS & params.keys():
            request = Request(url, data=json.dumps(params).encode(), headers={**headers, "Content-Type": "application/json"}, method="POST")
        else:
            request = Request(url + ("?" + urlencode(params) if params else ""), headers=headers)
        for last in (False, True):
            self.calls += 1
            wait = 3
            try:
                with urlopen(request, timeout=120) as response:
                    body = json.load(response)
                self.charged += self._paid(body)
                return body
            except HTTPError as error:
                try:
                    answer = json.load(error)
                except (OSError, ValueError, HTTPException):
                    answer = {}
                if not last and (error.code in (429, 500, 502, 503, 504) if "retry" not in answer else answer["retry"] in ("yes", "once", "same_key")):
                    wait = min(int(answer.get("retry_after_seconds") or 3), 60)
                else:
                    if answer.get("charged") is True:
                        self.charged += Decimal(str(answer.get("amount") or 0))
                    failed = ApiError(answer.get(say("message_zh", "message")) or answer.get("message") or f"HTTP {error.code}")
                    failed.code = answer.get("code")
                    raise failed from error
            except (OSError, ValueError, HTTPException) as error:  # 断线，或回答没收全：用同一个编号再要一次
                if last:
                    raise ApiError(say(f"没收到完整回答：{error}。这一次扣没扣，在控制台的用量里看", f"no complete answer received: {error}. Whether it was charged is in your console, under usage")) from error
            time.sleep(wait)
        raise AssertionError


def cell(value):
    """写进表格的一格。= + - @ 开头的文字（前面有空格也算），Excel 会当公式算，前面加个单引号；数字照旧。"""
    return "'" + value if isinstance(value, str) and re.match(r"\s*(?![+-]\d+(\.\d+)?$)[=+\-@＝＋－＠]", value) else value


def need_key(sign_up: str) -> None:
    if not os.environ.get("DATAXAPI_API_KEY"):
        sys.exit(say(f"先设置 DATAXAPI_API_KEY。还没有 Key：{sign_up}（免费试用最多 333 次，不用绑卡）",
                     f"Set DATAXAPI_API_KEY first. No key yet: {sign_up.replace('/zh/', '/')} (free trial of up to 333 calls, no card)"))
