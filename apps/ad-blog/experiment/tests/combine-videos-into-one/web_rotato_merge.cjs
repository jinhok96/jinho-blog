// tools.rotato.app/merge ('100% private, on-device processing', 로그인 없음): 파일 여러 개 선택 → "Merge N videos" → 내려받기
// node web_rotato_merge.cjs OUT SHOT_PREFIX CLIP1 CLIP2 [...]
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [out, shot, ...clips] = process.argv.slice(2);
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1366, height: 1000 }, acceptDownloads: true });
  const p = await ctx.newPage();
  const uploads = [];
  p.on('request', r => { if (['POST', 'PUT'].includes(r.method()) && (r.postDataBuffer()?.length || 0) > 1e6) uploads.push(r.url()); });
  const t0 = Date.now();
  await p.goto('https://tools.rotato.app/merge', { waitUntil: 'networkidle', timeout: 60000 }).catch(() => {});
  await p.waitForTimeout(3000);
  await p.locator('input[type=file]').first().setInputFiles(clips);
  const btn = p.getByRole('button', { name: /Merge \d+ videos/ });
  await btn.waitFor({ timeout: 120000 });
  await p.waitForTimeout(3000);
  const listed = (await p.evaluate(() => document.body.innerText)).match(/Videos to merge[\s\S]*?Merge \d+ videos/)?.[0].split('\n').join(' / ');
  if (shot) await p.screenshot({ path: shot + '-list.png', fullPage: true });
  const t1 = Date.now();
  let dl = null;
  const dlP = p.waitForEvent('download', { timeout: 1200000 }).then(d => (dl = d)).catch(() => null);
  await btn.click();
  // 처리 뒤 Download 버튼이 따로 나오면 누름
  for (let i = 0; i < 240 && !dl; i++) {
    await p.waitForTimeout(5000);
    const c = p.locator('button:visible, a:visible').filter({ hasText: /Download|Save/i });
    if (await c.count()) { await c.first().click().catch(() => {}); await p.waitForTimeout(3000); }
  }
  await dlP;
  const tDone = Date.now();
  if (shot) await p.screenshot({ path: shot + '-done.png', fullPage: true });
  const text = (await p.evaluate(() => document.body.innerText)).slice(0, 600).split('\n').join(' / ');
  if (dl) await dl.saveAs(out);
  console.log(JSON.stringify({ tool: 'rotato-merge', clips, listed, process_s: (tDone - t1) / 1000, saved: !!dl, bytes: dl ? fs.statSync(out).size : null, name: dl ? dl.suggestedFilename() : null, large_uploads: uploads.slice(0, 5), text, at: new Date().toISOString() }));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
