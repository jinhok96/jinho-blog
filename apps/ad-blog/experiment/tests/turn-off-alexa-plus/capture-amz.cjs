// Amazon 고객센터 도움말의 본문 글(article.help-content)만 2배로 캡처 (머리글·Amazon 로고·왼쪽 목차 제외)
// 실행: node capture-amz.cjs <url> <out.png>
const { chromium } = require('playwright');
(async () => {
  const [url, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const ctx = await b.newContext({ locale: 'en-US', viewport: { width: 1280, height: 900 }, deviceScaleFactor: 2 });
  const p = await ctx.newPage();
  await p.goto(url, { waitUntil: 'networkidle', timeout: 60000 }).catch(() => {});
  await p.waitForTimeout(2000);
  await p.evaluate(() => {
    for (const el of document.querySelectorAll('*')) {
      const st = getComputedStyle(el);
      if (st.position === 'fixed' || st.position === 'sticky') el.style.visibility = 'hidden';
    }
  });
  const el = await p.$('article.help-content');
  if (!el) throw new Error('본문 없음: ' + (await p.title()));
  await el.screenshot({ path: out });
  console.log(out, JSON.stringify(await el.boundingBox()));
  await b.close();
})();
