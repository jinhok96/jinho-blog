// Messenger Help Center 문서의 한 절(시작 문구 ~ 끝 문구)을 2배로 캡처 (머리글 로고 제외, turn-off-meta-ai-facebook/capture.cjs 복사)
// 실행: node capture.cjs <url> <out.png> "<시작 문구>" "<끝 문구>"
// 시작·끝 문구와 정확히 같은 글자를 가진 가장 깊은 요소를 찾아, 두 요소의 공통 조상 폭으로 자름
const { chromium } = require('playwright');
(async () => {
  const [url, out, startText, endText] = process.argv.slice(2);
  const browser = await chromium.launch();
  const ctx = await browser.newContext({
    locale: 'en-US', viewport: { width: 1280, height: 3600 }, deviceScaleFactor: 2,
    userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36',
  });
  const page = await ctx.newPage();
  try { await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 }); } catch (e) { console.error('goto:', e.message); }
  await page.waitForTimeout(4000);
  const rect = await page.evaluate(([s, e]) => {
    const find = (txt) => {
      let best = null;
      for (const el of document.querySelectorAll('body *')) {
        const t = (el.innerText || '').trim();
        if (t === txt && el.getBoundingClientRect().height > 0 && el.checkVisibility({ opacityProperty: true, visibilityProperty: true })) best = el; // 문서 순서상 마지막(가장 깊은) 요소
      }
      return best;
    };
    const a = find(s), b = find(e);
    if (!a || !b) return { err: `${!a ? 'start' : ''} ${!b ? 'end' : ''} not found` };
    let c = a;
    while (c && !c.contains(b)) c = c.parentElement;
    const ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect(), rc = c.getBoundingClientRect();
    return { x: rc.left + window.scrollX - 12, y: ra.top + window.scrollY - 16, width: rc.width + 24, height: rb.bottom - ra.top + 32 };
  }, [startText, endText]);
  if (rect.err) { console.error(rect.err); process.exit(1); }

  await page.screenshot({ path: out, clip: rect });
  console.log(out, rect);
  await browser.close();
})();
