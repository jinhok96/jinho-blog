// Google 도움말 검색 결과(제목·주소) 목록: node search.cjs "<검색어>" [제품=youtube]
const { chromium } = require('playwright');
(async () => {
  const [q, prod] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await (await browser.newContext({ locale: 'en-US' })).newPage();
  try { await page.goto(`https://support.google.com/${prod || 'youtube'}/search?q=${encodeURIComponent(q)}&hl=en`, { waitUntil: 'networkidle', timeout: 60000 }); } catch (e) {}
  await page.waitForTimeout(2500);
  const rows = await page.evaluate(() => [...document.querySelectorAll('a')].filter((a) => /answer\/\d+/.test(a.href)).map((a) => a.innerText.trim().split('\n')[0] + ' | ' + a.href.split('?')[0]));
  console.log([...new Set(rows)].slice(0, 15).join('\n'));
  await browser.close();
})();
