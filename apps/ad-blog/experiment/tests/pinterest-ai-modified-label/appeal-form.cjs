// Pinterest 'Appeal your label' 양식(help.pinterest.com/en/contact?appeals=gen_ai_appeal)을 로그인 없이 열어 본문·입력 칸을 저장하고 캡처
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const url = 'https://help.pinterest.com/en/contact?appeals=gen_ai_appeal';
  const browser = await chromium.launch();
  const page = await (await browser.newContext({ locale: 'en-US', viewport: { width: 1200, height: 1000 }, deviceScaleFactor: 2 })).newPage();
  await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.waitForTimeout(8000);
  const info = await page.evaluate(() => {
    const fields = [...document.querySelectorAll('input,select,textarea,label,legend,button')].filter(e => e.getBoundingClientRect().height > 0)
      .map(e => `${e.tagName.toLowerCase()}${e.type ? '[' + e.type + ']' : ''}: ${(e.innerText || e.value || e.placeholder || e.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ')}`);
    const main = document.querySelector('main') || document.body;
    return { href: location.href, title: document.title, text: main.innerText, fields };
  });
  fs.writeFileSync('source-help-contact-gen-ai-appeal.txt', `# 가져온 시각: ${new Date().toISOString()}\n# 원본: ${url}\n${info.title}\n${info.href}\n\n${info.text.replace(/\n{3,}/g, '\n\n')}\n\n[보이는 입력 요소]\n${info.fields.join('\n')}\n`);
  await page.screenshot({ path: 'screens/appeal-form-raw.png', fullPage: true });
  console.log(info.href, info.text.length, info.fields.length);
  await browser.close();
})();
