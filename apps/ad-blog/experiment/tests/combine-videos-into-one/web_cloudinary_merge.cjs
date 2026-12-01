// cloudinary.com/tools/merge-videos (로그인 없음, 기본값: 전환 None(Cut)·해상도 720p·비율 Original·MP4·품질 Auto)
// 업로드 → Merge(미리 보기) → Download. node web_cloudinary_merge.cjs OUT SHOT_PREFIX CLIP1 CLIP2 [...]
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [out, shot, ...clips] = process.argv.slice(2);
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1366, height: 1000 }, acceptDownloads: true });
  const p = await ctx.newPage();
  const urls = [];
  p.on('response', r => { if (/res\.cloudinary\.com\/.*\/video\//.test(r.url())) urls.push(r.url()); });
  const t0 = Date.now();
  await p.goto('https://cloudinary.com/tools/merge-videos', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(4000);
  const accept = p.locator('#onetrust-accept-btn-handler');
  if (await accept.count()) await accept.click().catch(() => {});
  await p.locator('#cd-tool-upload-file-input').setInputFiles(clips);
  await p.locator('#merge-preview-btn').waitFor({ state: 'visible', timeout: 600000 });
  await p.waitForTimeout(5000);
  const tUp = Date.now();
  const settings = await p.evaluate(() => [...document.querySelectorAll('select')].map(s => s.id + '=' + s.options[s.selectedIndex].text.trim()));
  const order = await p.evaluate(() => document.querySelector('.cd-mv-timeline, #timeline, [class*=timeline]')?.innerText.slice(0, 300));
  if (shot) await p.screenshot({ path: shot + '-form.png', fullPage: true });
  await p.locator('#merge-preview-btn').click();
  await p.locator('#download-btn').waitFor({ state: 'visible', timeout: 900000 });
  await p.waitForTimeout(3000);
  const tDone = Date.now();
  if (shot) await p.screenshot({ path: shot + '-result.png', fullPage: true });
  let saved = false, how = '';
  try {
    const [dl] = await Promise.all([p.waitForEvent('download', { timeout: 300000 }), p.locator('#download-btn').click()]);
    await dl.saveAs(out); saved = true; how = 'download:' + dl.url().slice(0, 300);
  } catch (e) {
    const href = urls.filter(u => /fl_splice|l_video|splice/.test(u)).pop() || urls.pop();
    if (href) { const r = await p.request.get(href); fs.writeFileSync(out, await r.body()); saved = true; how = 'url:' + href.slice(0, 300); }
  }
  console.log(JSON.stringify({ tool: 'cloudinary-merge', clips, settings, order, upload_s: (tUp - t0) / 1000, process_s: (tDone - tUp) / 1000, saved, how, bytes: saved ? fs.statSync(out).size : null, video_urls: [...new Set(urls)].slice(-4).map(u => u.slice(0, 400)), at: new Date().toISOString() }));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
