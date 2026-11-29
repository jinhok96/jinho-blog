// audio-extractor.net (123apps Audio Extractor): 업로드(파일 선택 즉시 서버로 올라감) → 형식 선택 → Extract audio → Download 링크 클릭
// node web_123ae.cjs CLIP OUT FORMAT(mp3|m4a|wav…) [SHOT_PREFIX]
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [clip, out, fmt, shot] = process.argv.slice(2);
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1366, height: 900 }, acceptDownloads: true });
  const p = await ctx.newPage();
  let uploaded = false;
  p.on('response', r => { if (/\/aextractor\/upload\/flow\/$/.test(r.url()) && r.request().method() === 'POST' && r.status() === 200) uploaded = true; });
  await p.goto('https://audio-extractor.net/', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(4000);
  await p.locator('input[type=file]').first().setInputFiles(clip);
  await p.getByText('Select audio format:').waitFor({ timeout: 300000 });
  for (let i = 0; i < 120 && !uploaded; i++) await p.waitForTimeout(1000);
  await p.waitForTimeout(3000);
  await p.locator('text="' + fmt + '"').first().click();
  await p.waitForTimeout(1000);
  if (shot) await p.screenshot({ path: shot + '-set.png' });
  const tUp = Date.now();
  await p.locator(':text-is("Extract audio")').filter({ visible: true }).first().click();
  await p.getByText('Conversion complete').or(p.getByText('Сonversion complete')).filter({ visible: true }).first().waitFor({ timeout: 900000 }).catch(() => {});
  await p.waitForTimeout(5000);
  const tDone = Date.now();
  const a = p.locator('a[href*="/d/"]').filter({ visible: true }).first();
  const href = await a.getAttribute('href');
  if (shot) await p.screenshot({ path: shot + '-done.png' });
  const [d] = await Promise.all([p.waitForEvent('download', { timeout: 300000 }), a.click()]);
  await d.saveAs(out);
  console.log(JSON.stringify({ tool: '123apps-audio-extractor', fmt, clip, uploaded, href, process_s: (tDone - tUp) / 1000, bytes: fs.statSync(out).size, name: d.suggestedFilename(), at: new Date().toISOString() }));
  await b.close();
  process.exit(0);
})().catch(e => { console.error(e); process.exit(1); });
