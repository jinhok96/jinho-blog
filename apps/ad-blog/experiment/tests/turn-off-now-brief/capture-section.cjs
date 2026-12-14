// Samsung 도움말의 접힌 절(h2 제목)을 펼쳐 그 절만 2배로 캡처 (turn-off-galaxy-ai/capture.cjs 복사)
// 실행: node capture.cjs <url> "<h2 제목>" <out.png>
const { chromium } = require('playwright');
(async () => {
  const [url, title, out] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1100, height: 900 }, deviceScaleFactor: 2, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36' });
  await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(6000);
  // 쿠키·팝업 닫기
  for (const t of ['Accept', 'Accept All', 'Continue', 'LATER', 'Close']) {
    try { await p.getByRole('button', { name: t, exact: true }).first().click({ timeout: 700 }); } catch (e) {}
  }
  await p.addStyleTag({ content: '#onetrust-banner-sdk,.cookie-bar,[class*="cookie"],[class*="chat-"],[id*="chat"],header,.gnb,.nv00-gnb,[class*="sticky"]{display:none !important}' });
  const sec = await p.evaluateHandle((t) => {
    const h = [...document.querySelectorAll('h2,h3')].find((e) => e.textContent.trim() === t);
    return h.closest('.article-accordian-main-split') || h.closest('section');
  }, title);
  // 펼치기
  await p.evaluate((s) => {
    for (const el of s.querySelectorAll('*')) {
      const cs = getComputedStyle(el);
      if (cs.display === 'none' && !['SCRIPT', 'STYLE'].includes(el.tagName)) el.style.display = 'block';
      if (cs.maxHeight && cs.maxHeight !== 'none') el.style.maxHeight = 'none';
      if (cs.overflow === 'hidden') el.style.overflow = 'visible';
    }
    for (const el of s.querySelectorAll('[class*="read-less"],[class*="readless"],button')) { if (/Read less|Read more/i.test(el.textContent)) el.style.display = 'none'; }
  }, sec);
  await p.waitForTimeout(1500);
  // 고정 위치 요소(배경막·떠 있는 머리글)는 캡처에 겹치므로 숨김
  await p.evaluate(() => {
    for (const el of document.querySelectorAll('body *')) {
      const pos = getComputedStyle(el).position;
      if (pos === 'fixed' || pos === 'sticky') el.style.display = 'none';
    }
  });
  await sec.asElement().scrollIntoViewIfNeeded();
  await sec.asElement().screenshot({ path: out });
  console.log(out);
  await b.close();
})();
