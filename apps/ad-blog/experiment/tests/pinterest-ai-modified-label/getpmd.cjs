// IPTC Get Photo Metadata(getpmd.iptc.org) Option B로 시험 그림을 올리고 결과 화면의 글자·캡처를 저장
// 실행: node getpmd.cjs <그림 파일>...  → results/getpmd-{이름}.txt, screens/getpmd-{이름}.png
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
(async () => {
  fs.mkdirSync('results', { recursive: true });
  const browser = await chromium.launch();
  for (const file of process.argv.slice(2)) {
    const name = path.basename(file, path.extname(file));
    const page = await (await browser.newContext({ locale: 'en-US', viewport: { width: 1200, height: 900 }, deviceScaleFactor: 2 })).newPage();
    await page.goto('https://getpmd.iptc.org/', { waitUntil: 'domcontentloaded', timeout: 60000 });
    await page.setInputFiles('#local-file-selector', file);
    await Promise.all([page.waitForNavigation({ timeout: 90000 }).catch(() => {}), page.evaluate(() => document.querySelector('#uploadForm').submit())]);
    await page.waitForTimeout(4000);
    const text = await page.evaluate(() => document.body.innerText);
    fs.writeFileSync(`results/getpmd-${name}.txt`, `# 가져온 시각: ${new Date().toISOString()}\n# 원본: https://getpmd.iptc.org/ (Option B 업로드: ${path.basename(file)})\n# 결과 주소: ${page.url()}\n\n${text}\n`);
    await page.screenshot({ path: `screens/getpmd-${name}.png`, fullPage: true });
    console.log(name, page.url(), text.length, /Digital Source Type/i.test(text) ? 'DST 표시' : 'DST 없음');
    await page.close();
  }
  await browser.close();
})();
