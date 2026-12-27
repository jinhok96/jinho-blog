"""Snapchat 도움말(help.snapchat.com, Zendesk)은 HTML 본문이 각도 템플릿·목록 스크립트와 섞여 있어
공개 Help Center API(/api/v2/help_center/articles/{id}.json)로 본문을 받아 텍스트로 저장한다.
실행: python3 -I snap_help.py {article_id} {이름} [...]
저장: source-help-{이름}.txt (머리말: 가져온 시각·원본(html_url)·API 주소·문서 갱신일)
"""
import datetime as dt
import html
import json
import re
import sys
import urllib.request
from html.parser import HTMLParser

API = "https://help.snapchat.com/api/v2/help_center/en-us/articles/{id}.json"


class Text(HTMLParser):
    BLOCK = {"p", "div", "br", "li", "h1", "h2", "h3", "h4", "h5", "tr", "table", "ul", "ol", "blockquote", "section"}

    def __init__(self):
        super().__init__()
        self.out = []

    def handle_starttag(self, tag, attrs):
        if tag in self.BLOCK:
            self.out.append("\n")
        if tag == "li":
            self.out.append("- ")
        if tag == "img":
            a = dict(attrs)
            if a.get("alt"):
                self.out.append(f"[image: {a['alt']}]")
        if tag in ("td", "th"):
            self.out.append(" | ")

    def handle_endtag(self, tag):
        if tag in self.BLOCK:
            self.out.append("\n")

    def handle_data(self, data):
        self.out.append(data)


def fetch(aid):
    req = urllib.request.Request(API.format(id=aid), headers={"User-Agent": "Mozilla/5.0"})
    return json.load(urllib.request.urlopen(req, timeout=30))["article"]


def main():
    args = sys.argv[1:]
    for aid, name in zip(args[::2], args[1::2]):
        a = fetch(aid)
        p = Text()
        p.feed(a["body"] or "")
        body = re.sub(r"[ \t]+", " ", html.unescape("".join(p.out)))
        body = re.sub(r"\n\s*\n+", "\n\n", body).strip()
        now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        head = (f"# 가져온 시각: {now}\n# 원본: {a['html_url']}\n"
                f"# API: {API.format(id=aid)} (HTML 본문 대조용, Zendesk 공개 API)\n"
                f"# 문서 갱신일(updated_at): {a['updated_at']} · edited_at: {a.get('edited_at')}\n\n")
        out = f"source-help-{name}.txt"
        with open(out, "w") as f:
            f.write(head + a["title"] + "\n\n" + body + "\n")
        print(out, len(body), a["title"], a["edited_at"])


if __name__ == "__main__":
    main()
