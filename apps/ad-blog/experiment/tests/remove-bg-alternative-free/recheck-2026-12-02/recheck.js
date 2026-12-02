// 2026-12-02 재확인: iLoveIMG·removal.ai·Canva 무료 다운로드 (로그인 없음)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const out = process.argv[2];
const img = process.argv[3];
const which = process.argv[4];
const UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36';
const log = (...a) => {
  const line = `${new Date().toISOString()} ${a.join(' ')}`;
  console.log(line);
  fs.appendFileSync(path.join(out, 'recheck-log.txt'), line + '\n');
};

async function iloveimg(ctx) {
  const pg = await ctx.newPage();
  await pg.goto('https://www.iloveimg.com/remove-background', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await pg.waitForTimeout(4000);
  await pg.setInputFiles('input[type=file]', img);
  await pg.waitForSelector('#processTask', { state: 'visible', timeout: 60000 });
  await pg.waitForTimeout(1500);
  await pg.click('#processTask');
  await pg.getByText('Download file').first().waitFor({ timeout: 180000 });
  await pg.screenshot({ path: path.join(out, 'iloveimg-result.png') });
  const dlP = pg.waitForEvent('download', { timeout: 90000 });
  await pg.getByText('Download file').first().click();
  const dl = await dlP;
  const dst = path.join(out, 'iloveimg-' + dl.suggestedFilename());
  await dl.saveAs(dst);
  log('iloveimg', 'download', dl.suggestedFilename(), dst);
}

async function removalai(ctx) {
  const pg = await ctx.newPage();
  await pg.goto('https://removal.ai/upload/', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await pg.waitForTimeout(5000);
  const inputs = await pg.$$('input[type=file]');
  log('removalai', 'file inputs', inputs.length);
  await inputs[0].setInputFiles(img);
  await pg.waitForTimeout(25000);
  await pg.screenshot({ path: path.join(out, 'removalai-result.png'), fullPage: false });
  const body = await pg.evaluate(() => document.body.innerText);
  fs.writeFileSync(path.join(out, 'removalai-result.txt'), body);
  const btn = pg.getByText(/^Download$/).first();
  try {
    const dlP = pg.waitForEvent('download', { timeout: 60000 });
    await btn.click({ timeout: 10000 });
    const dl = await dlP;
    const dst = path.join(out, 'removalai-' + dl.suggestedFilename());
    await dl.saveAs(dst);
    log('removalai', 'download', dl.suggestedFilename(), dst);
  } catch (e) {
    log('removalai', 'download failed', e.message.split('\n')[0]);
  }
}

async function canva(ctx) {
  const pg = await ctx.newPage();
  await pg.goto('https://www.canva.com/features/background-remover/', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await pg.waitForTimeout(8000);
  log('canva', 'title', await pg.title());
  const inputs = await pg.$$('input[type=file]');
  log('canva', 'file inputs', inputs.length);
  if (inputs.length) {
    await inputs[0].setInputFiles(img);
    await pg.waitForTimeout(20000);
  }
  await pg.screenshot({ path: path.join(out, 'canva-after-upload.png') });
  const body = await pg.evaluate(() => document.body.innerText);
  fs.writeFileSync(path.join(out, 'canva-after-upload.txt'), `# 가져온 시각: ${new Date().toISOString()}\n# 원본: https://www.canva.com/features/background-remover/\n# 최종 주소: ${pg.url()}\n\n${body}`);
  log('canva', 'url after upload', pg.url());
}

(async () => {
  const browser = await chromium.launch({ args: ['--disable-blink-features=AutomationControlled'] });
  const ctx = await browser.newContext({ userAgent: UA, locale: 'en-US', viewport: { width: 1366, height: 900 }, acceptDownloads: true });
  try {
    if (which === 'iloveimg') await iloveimg(ctx);
    if (which === 'removalai') await removalai(ctx);
    if (which === 'canva') await canva(ctx);
  } catch (e) {
    log(which, 'ERR', e.message.split('\n')[0]);
    const pages = ctx.pages();
    if (pages.length) await pages[pages.length - 1].screenshot({ path: path.join(out, `${which}-error.png`) });
  }
  await browser.close();
})();
