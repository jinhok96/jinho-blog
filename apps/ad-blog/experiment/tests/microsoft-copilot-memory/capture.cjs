// Microsoft 도움말 쪽의 한 절(소제목부터 정해진 높이)을 Chromium으로 2배 캡처
// 실행: node capture.cjs <url> "<소제목 글자>" <out.png> [높이=760]
const { chromium } = require('playwright');
(async () => {
  const [url, heading, out, h] = process.argv.slice(2);
  const height = Number(h || 760);
  const browser = await chromium.launch();
  const page = await (await browser.newContext({ locale: 'en-US', viewport: { width: 1280, height: 1400 }, deviceScaleFactor: 2 })).newPage();
  try { await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 }); } catch (e) {}
  await page.waitForTimeout(2000);
  // 쿠키 배너가 있으면 닫기
  for (const t of ['Accept all cookies', 'Accept All Cookies', 'Accept', 'Reject all']) {
    const b = page.getByRole('button', { name: t });
    if (await b.count()) { try { await b.first().click({ timeout: 1500 }); } catch (e) {} }
  }
  // 페이지 절대 좌표(스크롤 무관)로 소제목 위치와 본문 폭을 구함
  const r = await page.evaluate((heading) => {
    const hs = [...document.querySelectorAll('h1, h2, h3, h4')].filter((h) => h.innerText.trim().startsWith(heading));
    if (!hs.length) return null;
    const hb = hs[0].getBoundingClientRect();
    const art = (document.querySelector('main#main') || document.querySelector('main') || document.body).getBoundingClientRect();
    return { y: hb.top + window.scrollY, x: art.left + window.scrollX, w: art.width };
  }, heading);
  if (!r) { console.error('소제목 없음:', heading); process.exit(1); }
  const x = Math.max(0, r.x - 24);
  const w = r.w + 48;
  await page.screenshot({ path: out, fullPage: true, clip: { x, y: r.y - 24, width: w, height } });
  console.log(out, Math.round(x), Math.round(r.y), Math.round(w), height);
  await browser.close();
})();
