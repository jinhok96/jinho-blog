// meta.com/ai-glasses/privacy 의 접힌 문답을 눌러 펼친 뒤 본문 저장. 실행: node render-faq.cjs <url> <out.txt>
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [url, out] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await (await browser.newContext({ locale: 'en-US', viewport: { width: 1280, height: 1000 } })).newPage();
  await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.waitForTimeout(5000);
  const qs = ['Who can see the photos', 'Can’t people just cover', 'Are Meta’s AI Glasses always', 'Can I turn my AI glasses off', 'What happens when I query'];
  let text = '';
  for (const q of qs) {
    const el = page.getByText(q).first();
    try {
      await el.scrollIntoViewIfNeeded();
      await el.click({ timeout: 4000 });
      await page.waitForTimeout(900);
    } catch (e) { console.error(q, e.message.split('\n')[0]); }
    const body = await page.evaluate(() => document.body.innerText);
    const i = body.indexOf('Who can see the photos');
    text += `\n## 펼친 문답: ${q}\n` + body.slice(i, body.indexOf('Privacy settings, designed for you'));
  }
  fs.writeFileSync(out, `# 가져온 시각: ${new Date().toISOString()}\n# 원본: ${url}\n` + text);
  console.log(text);
  await browser.close();
})();
