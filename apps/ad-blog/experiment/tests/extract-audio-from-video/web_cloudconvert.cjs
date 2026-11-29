// cloudconvert.com/mp4-to-mp3 (로그인 없음, 기본 옵션): 파일 선택 → Convert → Download
// node web_cloudconvert.cjs CLIP OUT PAGE(mp4-to-mp3|mov-to-mp3) [SHOT_PREFIX]
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [clip, out, page, shot] = process.argv.slice(2);
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1366, height: 900 }, acceptDownloads: true });
  const p = await ctx.newPage();
  await p.goto('https://cloudconvert.com/' + page, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(5000);
  await p.locator('input[type=file]').first().setInputFiles(clip);
  await p.getByText('file ready to convert').waitFor({ timeout: 120000 }).catch(() => {});
  await p.waitForTimeout(2000);
  if (shot) await p.screenshot({ path: shot + '-set.png' });
  const t0 = Date.now();
  await p.getByRole('button', { name: /^\s*Convert\s*$/ }).last().click();
  const dl = p.getByRole('link', { name: /Download/ }).or(p.getByRole('button', { name: /Download/ })).filter({ visible: true }).first();
  await dl.waitFor({ timeout: 900000 });
  const tDone = Date.now();
  await p.waitForTimeout(1500);
  if (shot) await p.screenshot({ path: shot + '-done.png' });
  const [d] = await Promise.all([p.waitForEvent('download', { timeout: 300000 }), dl.click()]);
  await d.saveAs(out);
  console.log(JSON.stringify({ tool: 'cloudconvert', page, clip, process_s: (tDone - t0) / 1000, bytes: fs.statSync(out).size, name: d.suggestedFilename(), at: new Date().toISOString() }));
  await b.close();
  process.exit(0);
})().catch(e => { console.error(e); process.exit(1); });
