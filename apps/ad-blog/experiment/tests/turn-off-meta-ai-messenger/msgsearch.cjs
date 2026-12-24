// Facebook Help Center 검색 결과의 제목·링크 목록을 뽑음 (문서 번호 찾기용)
const { chromium } = require('playwright');
(async () => {
  const queries = process.argv.slice(2);
  const browser = await chromium.launch();
  for (const q of queries) {
    const ctx = await browser.newContext({ locale: 'en-US', userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36', viewport: { width: 1280, height: 900 } });
    const page = await ctx.newPage();
    const url = 'https://www.facebook.com/help/messenger-app/search/?query=' + encodeURIComponent(q);
    try { await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 }); } catch (e) { console.error('goto:', e.message); }
    await page.waitForTimeout(2500);
    const links = await page.evaluate(() => Array.from(document.querySelectorAll('a[href*="/help/"]')).map(a => [a.innerText.trim().split('\n')[0], a.href]).filter(x => x[0] && /\/help\/(\d+|[a-z-]+\/\d+)/.test(x[1])));
    console.log('### ' + q);
    const seen = new Set();
    for (const [t, h] of links) { const k = h.split('?')[0]; if (seen.has(k)) continue; seen.add(k); console.log(t + ' | ' + k); }
    await ctx.close();
    await new Promise(r => setTimeout(r, 2000));
  }
  await browser.close();
})();
