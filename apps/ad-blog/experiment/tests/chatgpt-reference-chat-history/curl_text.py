"""Chromium 렌더링이 막히는 페이지(news.samsung.com은 upstream request failed)나 긴 정책 문서를 curl로 받아 본문 글자만 저장.

실행: python3 -I curl_text.py <url> <out.txt> [시작 표식] [끝 표식]
- 머리말(# 가져온 시각·# 원본)을 붙여 source_diff 형식과 맞춤
- 표식을 주면 그 사이 글자만 남김 (메뉴·푸터 제거)
"""

import datetime
import html
import re
import subprocess
import sys
from html.parser import HTMLParser

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36'


class Text(HTMLParser):
    BLOCK = {'p', 'div', 'li', 'h1', 'h2', 'h3', 'h4', 'h5', 'tr', 'br', 'section', 'article', 'td', 'th', 'figcaption'}
    SKIP = {'script', 'style', 'noscript', 'svg', 'template'}

    def __init__(self):
        super().__init__()
        self.out = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.skip += 1
        elif tag in self.BLOCK:
            self.out.append('\n')

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.skip:
            self.skip -= 1
        elif tag in self.BLOCK:
            self.out.append('\n')

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)


def main():
    url, out = sys.argv[1], sys.argv[2]
    start = sys.argv[3] if len(sys.argv) > 3 else None
    end = sys.argv[4] if len(sys.argv) > 4 else None
    raw = subprocess.run(
        ['curl', '-sL', '--max-time', '60', '-A', UA, '-H', 'Accept-Language: en-US,en;q=0.9', url],
        capture_output=True,
        check=True,
    ).stdout.decode('utf-8', 'replace')
    p = Text()
    p.feed(raw)
    text = html.unescape(''.join(p.out))
    text = re.sub(r'[ \t ]+', ' ', text)
    text = re.sub(r'\n\s*\n+', '\n\n', text).strip()
    if start and start in text:
        text = text[text.index(start):]
    if end and end in text:
        text = text[: text.index(end)]
    now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    with open(out, 'w', encoding='utf-8') as f:
        f.write(f'# 가져온 시각: {now}\n# 원본: {url}\n# 방법: curl + HTML 글자 추출\n\n{text}\n')
    print(out, len(text))


if __name__ == '__main__':
    main()
