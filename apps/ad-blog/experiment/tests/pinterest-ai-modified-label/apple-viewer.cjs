// Apple 'View metadata for images created or edited with Apple Intelligence' 페이지에 시험 그림을 넣고(브라우저 안에서만 확인) 결과 글자·캡처 저장
// 실행: node apple-viewer.cjs <그림 파일>...
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
(async () => {
  const browser = await chromium.launch();
  for (const file of process.argv.slice(2)) {
    const name = path.basename(file, path.extname(file));
    const page = await (await browser.newContext({ locale: 'en-US', viewport: { width: 1200, height: 900 }, deviceScaleFactor: 2 })).newPage();
    await page.goto('https://machinelearning.apple.com/apple-intelligence-signed-image-metadata', { waitUntil: 'networkidle', timeout: 60000 }).catch(() => {});
    const input = await page.$('input[type=file]');
    if (!input) { console.log(name, 'file input 없음'); continue; }
    await input.setInputFiles(file);
    await page.waitForTimeout(6000);
    const text = await page.evaluate(() => (document.querySelector('main') || document.body).innerText);
    fs.writeFileSync(`results/apple-viewer-${name}.txt`, `# 가져온 시각: ${new Date().toISOString()}\n# 원본: https://machinelearning.apple.com/apple-intelligence-signed-image-metadata (파일 선택: ${path.basename(file)})\n\n${text}\n`);
    await page.screenshot({ path: `screens/apple-viewer-${name}.png`, fullPage: true });
    console.log(name, text.replace(/\s+/g, ' ').slice(0, 400));
    await page.close();
  }
  await browser.close();
})();
