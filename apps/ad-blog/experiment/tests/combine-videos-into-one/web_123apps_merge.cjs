// online-video-cutter.com/merge-videos (123apps 편집기 'Merge Videos'): 파일 여러 개 업로드 → 타임라인에 차례로 놓임
// → Export(무료 기본값) → 내려받기. 화면 캡처는 SHOT_PREFIX-*.png
// node web_123apps_merge.cjs OUT SHOT_PREFIX CLIP1 CLIP2 [...]
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [out, shot, ...clips] = process.argv.slice(2);
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1366, height: 900 }, acceptDownloads: true });
  const p = await ctx.newPage();
  const t0 = Date.now();
  await p.goto('https://online-video-cutter.com/merge-videos', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(4000);
  await p.locator('input[type=file]').first().setInputFiles(clips);
  await p.locator('button.btn-export').waitFor({ timeout: 300000 });
  await p.waitForTimeout(40000);
  const tUp = Date.now();
  const timeline = await p.evaluate(() => [...document.querySelectorAll('[class*=timeline] [class*=name], [class*=clip] [class*=title]')].map(e => e.innerText.trim()).filter(Boolean).slice(0, 10));
  if (shot) await p.screenshot({ path: shot + '-editor.png' });
  await p.locator('button.btn-export').first().click();
  await p.waitForTimeout(2500);
  const popText = await p.locator('.el-popover:visible').last().innerText().catch(() => '');
  if (shot) await p.screenshot({ path: shot + '-export.png' });
  const t1 = Date.now();
  let got = false;
  const [download] = await Promise.all([
    p.waitForEvent('download', { timeout: 900000 }).then(d => { got = true; return d; }),
    (async () => {
      await p.locator('.el-popover:visible').last().getByRole('button', { name: /Export/ }).click();
      for (let i = 0; i < 160 && !got; i++) {
        await p.waitForTimeout(5000);
        const c = p.locator('button:visible, a:visible').filter({ hasText: /^\s*(Download|Save)\s*$/i });
        if (await c.count()) { await c.last().click().catch(() => {}); }
      }
    })().catch(() => {}),
  ]);
  const tDone = Date.now();
  await download.saveAs(out);
  if (shot) await p.screenshot({ path: shot + '-done.png' });
  console.log(JSON.stringify({ tool: '123apps-merge', clips, timeline, popText: popText.split('\n').join(' / '), upload_s: (tUp - t0) / 1000, process_s: (tDone - t1) / 1000, bytes: fs.statSync(out).size, name: download.suggestedFilename(), at: new Date().toISOString() }));
  await b.close();
  process.exit(0);
})().catch(e => { console.error(e); process.exit(1); });
