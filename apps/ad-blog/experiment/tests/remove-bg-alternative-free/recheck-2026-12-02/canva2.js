// Canva Background Remover 로그인 없이 업로드 → 결과 → Download 클릭 시 동작 기록
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const [out, img, tag] = process.argv.slice(2);
const UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36';
(async () => {
  const browser = await chromium.launch({ args: ['--disable-blink-features=AutomationControlled'] });
  const ctx = await browser.newContext({ userAgent: UA, locale: 'en-US', viewport: { width: 1366, height: 900 }, acceptDownloads: true });
  const pg = await ctx.newPage();
  const reqs = [];
  pg.on('response', (r) => {
    const u = r.url();
    if (/bgremov|background|remove|upload|cutout|login|signup/i.test(u) && !/\.(js|css|woff2?|svg)(\?|$)/.test(u)) {
      reqs.push(`${r.status()} ${r.request().method()} ${u.slice(0, 160)}`);
    }
  });
  await pg.goto('https://www.canva.com/features/background-remover/', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await pg.waitForTimeout(8000);
  const inputs = await pg.$$('input[type=file]');
  await inputs[0].setInputFiles(img);
  for (let i = 0; i < 8; i++) {
    await pg.waitForTimeout(5000);
    await pg.screenshot({ path: path.join(out, `canva2-${tag}-t${i}.png`) });
  }
  const dlP = pg.waitForEvent('download', { timeout: 30000 }).catch(() => null);
  try {
    await pg.getByRole('button', { name: 'Download' }).first().click({ timeout: 10000 });
  } catch (e) {
    console.log('click fail', e.message.split('\n')[0]);
  }
  const d = await dlP;
  await pg.waitForTimeout(4000);
  await pg.screenshot({ path: path.join(out, `canva2-${tag}-after-download.png`) });
  if (d) {
    const dst = path.join(out, `canva-${tag}-` + d.suggestedFilename());
    await d.saveAs(dst);
    console.log('download', dst);
  }
  const body = await pg.evaluate(() => document.body.innerText);
  fs.writeFileSync(
    path.join(out, `canva2-${tag}.txt`),
    `# 가져온 시각: ${new Date().toISOString()}\n# 원본: https://www.canva.com/features/background-remover/\n# 최종 주소: ${pg.url()}\n\n${body}`,
  );
  fs.writeFileSync(path.join(out, `canva2-${tag}-requests.txt`), reqs.join('\n'));
  console.log('url', pg.url());
  await browser.close();
})();
