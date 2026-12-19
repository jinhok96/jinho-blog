// 로그인 없이 YouTube 검색 결과의 영상 ID·제목 목록: node yt-search.cjs "<검색어>"
const { chromium } = require('playwright');
(async () => {
  const [q] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await (await browser.newContext({ locale: 'en-US', viewport: { width: 1280, height: 900 } })).newPage();
  await page.goto('https://www.youtube.com/results?search_query=' + encodeURIComponent(q), { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.waitForTimeout(6000);
  const items = await page.evaluate(() => [...document.querySelectorAll('a#video-title')].slice(0, 12).map(a => a.href + ' | ' + a.innerText.trim()));
  console.log(items.join('\n'));
  await browser.close();
})();
