// 문서 안 링크(href·글자) 목록 출력: node links.cjs <url>
const { chromium } = require('playwright');
(async () => {
  const url = process.argv[2];
  const browser = await chromium.launch();
  const page = await (await browser.newContext({ locale: 'en-US' })).newPage();
  try { await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 }); } catch (e) {}
  await page.waitForTimeout(2000);
  const links = await page.evaluate(() => [...document.querySelectorAll('main a[href], article a[href]')].map(a => `${a.innerText.trim().slice(0,80)}\t${a.href}`));
  console.log([...new Set(links)].join('\n'));
  await browser.close();
})();
