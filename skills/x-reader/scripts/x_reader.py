#!/usr/bin/env python3
"""x-reader: 极简只读 X 阅读。自写脚本，Python 标准库零依赖。

只做三件事：读单帖、读回复、看某账号最近时间线。
数据源是 FxEmbed 公开接口 api.fxtwitter.com（非官方），只读 GET，
不需要 cookie / Key / 登录。不做搜索、不下载媒体、不做趋势榜。
"""
import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.request

BASE = "https://api.fxtwitter.com"
UA = "x-reader/1.0 (personal read-only tool)"
ID_RE = re.compile(r"(?:x\.com|twitter\.com|fxtwitter\.com|fixupx\.com)/[^/\s]+/status/(\d+)")
HANDLE_RE = re.compile(r"^[A-Za-z0-9_]{1,15}$")


class ReaderError(Exception):
    pass


def fetch(path, retries=3, retry_404=False):
    """GET 一个自己拼的 api.fxtwitter.com 路径，返回解析后的 JSON dict。

    时间线端点很不稳定（实测约 1/3 成功，还会假报 404），调用方给更多重试。
    """
    url = BASE + path
    last_err = None
    for attempt in range(retries):
        if attempt:
            time.sleep(2)
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                body = resp.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")[:200]
            if e.code == 404 and not (retry_404 and attempt < retries - 1):
                raise ReaderError("没找到（帖子/账号不存在、已删除或私密）HTTP 404")
            if e.code == 429:
                raise ReaderError("被限流了 HTTP 429，稍等再试")
            if (e.code >= 500 or e.code == 404) and attempt < retries - 1:
                last_err = ReaderError(f"接口故障 HTTP {e.code}：{detail}")
                continue
            raise ReaderError(f"接口返回 HTTP {e.code}：{detail}")
        except urllib.error.URLError as e:
            if attempt < retries - 1:
                last_err = ReaderError(f"网络错误：{e.reason}")
                continue
            raise ReaderError(f"网络错误：{e.reason}")
        try:
            data = json.loads(body)
        except json.JSONDecodeError:
            raise ReaderError("接口返回的不是 JSON（可能被 Cloudflare 拦截或接口变更）")
        if data.get("code") != 200:
            raise ReaderError(f"接口 code={data.get('code')} message={data.get('message')}")
        return data
    raise last_err


def parse_id(text):
    text = text.strip()
    if text.isdigit():
        return text
    m = ID_RE.search(text)
    if m:
        return m.group(1)
    raise ReaderError(f"认不出帖子链接或 ID：{text}")


def fmt_post(p):
    a = p.get("author") or {}
    lines = [f"{a.get('name', '?')} (@{a.get('screen_name', '?')}) · {p.get('created_at', '?')}"]
    if p.get("reposted_by"):
        rb = p["reposted_by"]
        lines[0] += f" · 由 @{rb.get('screen_name', '?')} 转发"
    lines.append(p.get("text") or "(无正文)")
    counts = [("回复", p.get("replies")), ("转发", p.get("reposts")),
              ("赞", p.get("likes")), ("收藏", p.get("bookmarks")), ("浏览", p.get("views"))]
    lines.append(" ".join(f"{k}{v}" for k, v in counts if v is not None))
    lines.append(p.get("url") or f"https://x.com/i/status/{p.get('id')}")
    return "\n".join(lines)


def slim(p):
    a = p.get("author") or {}
    return {"id": p.get("id"), "author": a.get("name"), "screen_name": a.get("screen_name"),
            "created_at": p.get("created_at"), "text": p.get("text"),
            "replies": p.get("replies"), "reposts": p.get("reposts"),
            "likes": p.get("likes"), "bookmarks": p.get("bookmarks"),
            "views": p.get("views"), "url": p.get("url")}


def cmd_post(args):
    data = fetch(f"/2/status/{parse_id(args.target)}")
    post = data.get("status")
    if not post:
        raise ReaderError("接口没返回帖子内容")
    print(json.dumps(slim(post), ensure_ascii=False, indent=2) if args.json else fmt_post(post))


def cmd_replies(args):
    data = fetch(f"/2/conversation/{parse_id(args.target)}")
    replies = (data.get("replies") or [])[: args.count]
    if args.json:
        print(json.dumps([slim(r) for r in replies], ensure_ascii=False, indent=2))
        return
    if data.get("status"):
        print("【原帖】\n" + fmt_post(data["status"]) + "\n")
    if not replies:
        print("（接口没返回回复，可能没人回复或回复不可见）")
    for i, r in enumerate(replies, 1):
        print(f"【回复 {i}】\n{fmt_post(r)}\n")


def cmd_timeline(args):
    handle = args.target.strip().lstrip("@")
    if not HANDLE_RE.match(handle):
        raise ReaderError(f"账号名不合法：{args.target}")
    data = fetch(f"/2/profile/{handle}/statuses", retries=6, retry_404=True)
    posts = (data.get("results") or [])[: args.count]
    if args.json:
        print(json.dumps([slim(p) for p in posts], ensure_ascii=False, indent=2))
        return
    if not posts:
        print("（接口没返回帖子，账号可能私密/无帖/接口暂时故障）")
    for i, p in enumerate(posts, 1):
        print(f"【{i}】\n{fmt_post(p)}\n")


def main():
    ap = argparse.ArgumentParser(description="极简只读 X 阅读（FxEmbed 公开接口）")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name, fn, help_text in [("post", cmd_post, "读单帖：链接或 ID"),
                                ("replies", cmd_replies, "读回复：链接或 ID"),
                                ("timeline", cmd_timeline, "看时间线：账号名")]:
        sp = sub.add_parser(name, help=help_text)
        sp.add_argument("target")
        sp.add_argument("--count", type=int, default=10, help="最多显示几条（默认10）")
        sp.add_argument("--json", action="store_true", help="输出 JSON")
        sp.set_defaults(fn=fn)
    args = ap.parse_args()
    try:
        args.fn(args)
    except ReaderError as e:
        print(f"错误：{e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
