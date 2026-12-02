const { chromium } = require('playwright');
const fs = require('fs');
const [out, u, name] = process.argv.slice(2);
(async () => {
  const browser = await chromium.launch({ args: ['--disable-blink-features=AutomationControlled'] });
  const ctx = await browser.newContext({
    userAgent: 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36',
    locale: 'en-US',
    viewport: { width: 1366, height: 900 },
  });
  const page = await ctx.newPage();
  const r = await page.goto(u, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.waitForTimeout(8000);
  const btns = await page.$$('button[aria-expanded="false"]');
  for (const b of btns) {
    try {
      await b.click({ timeout: 1000 });
      await page.waitForTimeout(150);
    } catch (e) {}
  }
  await page.waitForTimeout(1500);
  const text = await page.evaluate(() => (document.body ? document.body.innerText : ''));
  const fin = page.url();
  fs.writeFileSync(
    `${out}/${name}.txt`,
    `# 가져온 시각: ${new Date().toISOString()}\n# 원본: ${u}\n# 최종 주소: ${fin}\n# 상태: ${r ? r.status() : null}\n# 제목: ${await page.title()}\n\n${text}`,
  );
  await page.screenshot({ path: `${out}/${name}.png` });
  console.log(r && r.status(), fin, text.length, btns.length);
  await browser.close();
})();
