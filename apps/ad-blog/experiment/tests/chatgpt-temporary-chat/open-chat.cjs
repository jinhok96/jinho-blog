// chatgpt.com 로그아웃 화면을 한 번 열어 상태·글자·캡처를 남김 (봇 확인에 막히면 우회하지 않음, 메시지 전송 안 함)
// 실행: node open-chat.cjs <url> <out.png>
const { chromium } = require('playwright');
(async () => {
  const [url, out] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1280, height: 800 }, locale: 'en-US' });
  const res = await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 }).catch((e) => console.log('goto', e.message));
  await page.waitForTimeout(9000);
  console.log('status', res && res.status(), '|', await page.title(), '|', page.url());
  console.log((await page.evaluate(() => document.body.innerText)).slice(0, 2500));
  const labels = await page.evaluate(() => [...document.querySelectorAll('button,a,[role=switch]')].map((b) => (b.getAttribute('aria-label') || b.innerText || '').trim()).filter(Boolean));
  console.log('buttons:', labels.slice(0, 60).join(' | '));
  await page.screenshot({ path: out });
  await browser.close();
})();
