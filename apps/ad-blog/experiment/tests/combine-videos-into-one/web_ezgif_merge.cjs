// ezgif.com/merge-videos (서버 처리, 기본값): 파일 여러 개 업로드 → "Merge videos!" → 결과 내려받기 + 화면 캡처
// node web_ezgif_merge.cjs OUT SHOT_PREFIX CLIP1 CLIP2 [CLIP3 ...]
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [out, shot, ...clips] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 1000 } });
  const t0 = Date.now();
  await p.goto('https://ezgif.com/merge-videos', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.setInputFiles('#files', clips);
  await Promise.all([p.waitForNavigation({ timeout: 900000 }), p.click('input[type=submit][value="Upload files!"]')]);
  const tUp = Date.now();
  await p.waitForTimeout(2000);
  const formText = await p.evaluate(() => (document.querySelector('form.form') || document.querySelector('#main') || document.body).innerText.slice(0, 1500));
  // 업로드 뒤 ezgif가 보여 준 순서(썸네일 아래 파일 이름)
  const names = () => p.evaluate(() => [...document.querySelectorAll('ul#af > li.frame')].map(e => (e.querySelector('strong')?.innerText || '').trim()).filter(t => /\.(mp4|mov)$/i.test(t)));
  const listed = await names();
  // FIX_ORDER=1이면 끌어다 놓기로 업로드한 순서로 맞춤 (사용자가 하는 방법 그대로)
  let fixed = null;
  if (process.env.FIX_ORDER) {
    const want = clips.map(c => c.split('/').pop());
    for (let i = 0; i < want.length; i++) {
      const cur = await names();
      if (cur[i] === want[i]) continue;
      const items = p.locator('ul#af > li.frame');
      const from = p.locator('ul#af > li.frame', { has: p.locator('strong', { hasText: want[i] }) }).first();
      const to = items.nth(i);
      const fb = await from.boundingBox(), tb = await to.boundingBox();
      await p.mouse.move(fb.x + fb.width / 2, fb.y + 20);
      await p.mouse.down();
      await p.mouse.move(tb.x + 5, tb.y + 20, { steps: 15 });
      await p.mouse.move(tb.x + 3, tb.y + 20, { steps: 5 });
      await p.mouse.up();
      await p.waitForTimeout(800);
    }
    fixed = await names();
    if (shot) await p.screenshot({ path: shot + '-reordered.png' });
  }
  if (shot) await p.screenshot({ path: shot + '-form.png', fullPage: true });
  await p.click('input[type=submit][value="Merge videos!"]');
  await p.waitForSelector('#output video, #output a[href*=".mp4"]', { timeout: 900000 });
  const tDone = Date.now();
  const href = await p.evaluate(() => {
    const v = document.querySelector('#output video source, #output video');
    const a = [...document.querySelectorAll('#output a')].find(x => /save/i.test(x.innerText) || /\.(mp4|mov|webm)$/.test(x.href));
    return (v && (v.src || v.getAttribute('src'))) || (a && a.href);
  });
  const text = await p.evaluate(() => document.querySelector('#output')?.innerText.slice(0, 800));
  const resp = await p.request.get(new URL(href, p.url()).toString());
  fs.writeFileSync(out, await resp.body());
  if (shot) await p.screenshot({ path: shot + '-result.png', fullPage: true });
  console.log(JSON.stringify({ tool: 'ezgif-merge-server', clips, href, upload_s: (tUp - t0) / 1000, process_s: (tDone - tUp) / 1000, bytes: fs.statSync(out).size, listed, fixed, formText, text, at: new Date().toISOString() }));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
