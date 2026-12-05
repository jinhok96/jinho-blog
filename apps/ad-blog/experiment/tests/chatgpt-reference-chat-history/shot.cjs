// 공식 도움말 한 절을 캡처: node shot.cjs <url> <찾을 제목 글자> <out.png> [scale]
const { chromium } = require('playwright');
(async () => {
  const [url, heading, out, scale] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1100, height: 900 }, deviceScaleFactor: Number(scale || 2), locale: 'en-US' });
  const res = await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.waitForTimeout(4000);
  console.log('status', res && res.status(), 'title', await page.title());
  if (heading) {
    const h = page.locator(`h2:has-text("${heading}"), h3:has-text("${heading}")`).first();
    if (await h.count()) { await h.scrollIntoViewIfNeeded(); await page.evaluate(() => window.scrollBy(0, -120)); }
    else console.log('heading not found');
  }
  await page.screenshot({ path: out });
  await browser.close();
})();
