"""Adobe 도움말(helpx.adobe.com)은 headless Chromium에 Akamai 'Access Denied'라 curl로 받아 본문 글자만 저장.

실행: python3 -I curl_text.py <url> <out.txt> [끝 표식]
- HTML에서 `<h1 class="page-title">`부터 남겨 왼쪽 목차(수백 줄)를 뺌. h1이 없으면 전체
- 끝 표식(기본: 'Was this page helpful'·'Work smarter with Acrobat'·'Previous' 줄 중 먼저 나오는 것)이 있으면 그 앞까지
- 접힌 질문(spectrum-accordion-item data-label)은 '[접힌 질문: …]' 줄로 남김 (답은 HTML 뒤쪽 블록이라 질문 목록 다음에 차례로 나옴)
- 머리말(# 가져온 시각·# 원본)을 붙여 source_diff 형식과 맞춤
"""

import datetime
import html
import re
import subprocess
import sys
from html.parser import HTMLParser




class Text(HTMLParser):
    BLOCK = {'p', 'div', 'li', 'h1', 'h2', 'h3', 'h4', 'h5', 'tr', 'br', 'section', 'article', 'td', 'th', 'figcaption', 'dt', 'dd'}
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
        lab = dict(attrs).get('data-label')
        if tag == 'spectrum-accordion-item' and lab and not self.skip:
            self.out.append(f'\n[접힌 질문: {lab}]\n')
        if tag == 'img' and not self.skip:
            alt = dict(attrs).get('alt')
            if alt:
                self.out.append(f'[이미지: {alt}]')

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
    ends = [sys.argv[3]] if len(sys.argv) > 3 else ['Was this page helpful', 'Work smarter with Acrobat', '\n Previous\n', '\nPrevious\n']
    raw = subprocess.run(
        ['curl', '-sL', '--max-time', '60', '-H', 'Accept-Language: en-US,en;q=0.9', url],
        capture_output=True,
        check=True,
    ).stdout.decode('utf-8', 'replace')
    i = raw.find('<h1 class="page-title"')
    if i < 0:
        i = raw.find('<h1')
    if i > 0:
        raw = raw[i:]
    p = Text()
    p.feed(raw)
    text = html.unescape(''.join(p.out))
    text = re.sub(r'[ \t ]+', ' ', text)
    text = re.sub(r'\n\s*\n+', '\n\n', text).strip()
    cut = [text.index(e) for e in ends if e in text]
    if cut:
        text = text[: min(cut)]
    now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    with open(out, 'w', encoding='utf-8') as f:
        f.write(f'# 가져온 시각: {now}\n# 원본: {url}\n# 방법: curl + HTML 글자 추출 (helpx는 headless Chromium에 Access Denied)\n\n{text.strip()}\n')
    print(out, len(text))


if __name__ == '__main__':
    main()
