// youtube.com 공개 화면 확인 (로그인 없음): node yt-probe.cjs <url> <out.png>
const { chromium } = require('playwright');
(async () => {
  const [url, out] = process.argv.slice(2);
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ locale: 'en-US', viewport: { width: 1280, height: 900 } });
  const page = await ctx.newPage();
  try { await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 }); } catch (e) { console.log('goto', e.message); }
  await page.waitForTimeout(6000);
  console.log('URL', page.url());
  console.log('TITLE', await page.title());
  const t = await page.evaluate(() => document.body.innerText.slice(0, 1500));
  console.log(t);
  await page.screenshot({ path: out });
  await browser.close();
})();
