// muse.ai/security-and-privacy 의 접힌 FAQ를 하나씩 눌러 펼친 뒤 답을 저장. 실행: node faq.cjs <out.txt>
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const url = 'https://muse.ai/security-and-privacy';
  const browser = await chromium.launch();
  const page = await (await browser.newContext({ locale: 'en-US', viewport: { width: 1280, height: 1000 } })).newPage();
  await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.waitForTimeout(6000);
  const qs = ['What can Muse do without asking me', 'What can Muse on Mac access', 'Does Muse read my private messages', 'Can Muse spend my money', 'What does Muse remember about me', 'How do I stay safe using Muse'];
  let text = '';
  for (const q of qs) {
    const el = page.getByText(q).first();
    try {
      await el.scrollIntoViewIfNeeded();
      await el.click({ timeout: 4000 });
      await page.waitForTimeout(1200);
    } catch (e) { console.error(q, e.message.split('\n')[0]); }
    const body = await page.evaluate(() => document.body.innerText);
    const i = body.indexOf('FREQUENTLY ASKED QUESTIONS');
    text += `\n## 펼친 문답: ${q}\n` + body.slice(i, body.lastIndexOf('© Meta 2026'));
  }
  fs.writeFileSync(out(), `# 가져온 시각: ${new Date().toISOString()}\n# 원본: ${url}\n` + text);
  console.log(text);
  await browser.close();
})();
function out() { return process.argv[2]; }
