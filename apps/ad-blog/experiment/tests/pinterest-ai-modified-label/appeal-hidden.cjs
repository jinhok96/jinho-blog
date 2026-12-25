// 양식의 접힌 절(Describe the issue·Additional information)에 이미 DOM으로 들어 있는 항목 이름을 읽기만 함 (입력·제출 안 함)
const { chromium } = require('playwright');
(async () => {
  const browser = await chromium.launch();
  const page = await (await browser.newContext({ locale: 'en-US' })).newPage();
  await page.goto('https://help.pinterest.com/en/contact?appeals=gen_ai_appeal', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.waitForTimeout(8000);
  const all = await page.evaluate(() => [...document.querySelectorAll('label,legend,h2,h3,textarea,select,option,input')].map(e => `${e.tagName.toLowerCase()}${e.type ? '[' + e.type + ']' : ''}${e.getBoundingClientRect().height > 0 ? '' : ' (숨김)'}: ${(e.innerText || e.placeholder || e.name || '').trim().replace(/\s+/g, ' ')}`));
  console.log(all.join('\n'));
  await browser.close();
})();
