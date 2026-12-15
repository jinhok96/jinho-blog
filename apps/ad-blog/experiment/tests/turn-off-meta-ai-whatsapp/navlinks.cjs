// WhatsApp Help Center 왼쪽 목차의 'AI Experiences'·'Privacy, Safety, and Security' 항목을 눌러 문서 주소를 모음
const { chromium } = require('playwright');
(async () => {
  const browser = await chromium.launch();
  const page = await (await browser.newContext({ locale: 'en-US' })).newPage();
  await page.goto('https://faq.whatsapp.com/2257017191175152', { waitUntil: 'networkidle', timeout: 60000 }).catch(() => {});
  await page.waitForTimeout(2000);
  const titles = process.argv.slice(2);
  for (const t of titles) {
    try {
      await page.getByText(t, { exact: true }).first().click({ timeout: 3000 });
      await page.waitForLoadState('networkidle', { timeout: 20000 }).catch(() => {});
      await page.waitForTimeout(1200);
      console.log(t + '\t' + page.url());
      await page.goBack({ waitUntil: 'networkidle' }).catch(() => {});
      await page.waitForTimeout(1200);
    } catch (e) {
      console.log(t + '\tFAIL ' + e.message.split('\n')[0]);
    }
  }
  await browser.close();
})();
