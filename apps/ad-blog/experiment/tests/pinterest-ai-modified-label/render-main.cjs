// 페이지를 Chromium으로 열어 지정한 요소(기본 main)의 본문 텍스트를 저장 (Apple 지원 문서는 article이 없어 render.cjs가 CSS까지 저장함)
// 실행: node render-main.cjs <url> <out.txt> [선택자]
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [url, out, sel] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await (await browser.newContext({ locale: 'en-US', viewport: { width: 1100, height: 900 } })).newPage();
  try { await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 }); } catch (e) {}
  await page.waitForTimeout(2000);
  const text = await page.evaluate((sel) => {
    const el = document.querySelector(sel || 'main') || document.body;
    el.querySelectorAll('script,style,noscript').forEach((n) => n.remove());
    return document.title + '\n' + location.href + '\n\n' + el.innerText;
  }, sel);
  fs.writeFileSync(out, `# 가져온 시각: ${new Date().toISOString()}\n# 원본: ${url}\n` + text.replace(/\n{3,}/g, '\n\n'));
  console.log(out, text.length);
  await browser.close();
})();
