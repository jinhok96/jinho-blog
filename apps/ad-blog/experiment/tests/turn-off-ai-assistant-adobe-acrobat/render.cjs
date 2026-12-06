// Microsoft 도움말을 Chromium으로 열어 접힌 단락을 펼친 뒤 본문 텍스트를 저장 (galaxy 글 render.cjs 그대로)
// 실행: node render.cjs <url> <out.txt> [css 선택자]
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [url, out, selector] = process.argv.slice(2);
  const browser = await chromium.launch();
  const ctx = await browser.newContext({
    locale: 'en-US',
    viewport: { width: 1200, height: 900 },
    userAgent:
      'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36',
  });
  const page = await ctx.newPage();
  try {
    await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 });
  } catch (e) {}
  await page.waitForTimeout(2500);
  // 쿠키 배너 닫기 시도
  for (const t of ['Accept', 'Accept All', 'Accept all cookies', 'I agree']) {
    try {
      await page.getByRole('button', { name: t, exact: true }).first().click({ timeout: 700 });
    } catch (e) {}
  }
  // 접힌 단락 펼치기
  for (const el of await page.$$('[aria-expanded="false"], a.zippy, summary')) {
    try {
      await el.click({ timeout: 600 });
    } catch (e) {}
  }
  await page.waitForTimeout(800);
  const text = await page.evaluate((sel) => {
    const root =
      (sel && document.querySelector(sel)) || document.querySelector('main') || document.querySelector('article') || document.body;
    for (const d of root.querySelectorAll('details')) d.open = true;
    for (const el of root.querySelectorAll('*')) {
      if (getComputedStyle(el).display === 'none' && !['SCRIPT', 'STYLE', 'NOSCRIPT', 'TEMPLATE'].includes(el.tagName))
        el.style.display = 'block';
    }
    return document.title + '\n' + location.href + '\n\n' + root.innerText;
  }, selector || null);
  fs.writeFileSync(out, `# 가져온 시각: ${new Date().toISOString()}\n# 원본: ${url}\n` + text);
  console.log(out, text.length);
  await browser.close();
})();
