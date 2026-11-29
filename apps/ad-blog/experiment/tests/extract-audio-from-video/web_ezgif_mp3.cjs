// ezgif.com Video to MP3: 업로드 → Audio Bitrate(기본 192K) → "Convert Video to MP3!" → 결과 MP3 내려받기 + 화면 캡처
// node web_ezgif_mp3.cjs CLIP OUT [BITRATE] [SHOT_PREFIX] [local]
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [clip, out, bitrate, shot, local] = process.argv.slice(2);
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 1000 }, acceptDownloads: true });
  const p = await ctx.newPage();
  await p.goto('https://ezgif.com/video-to-mp3', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.setInputFiles('#new-image', clip);
  if (local === 'local') await p.check('#local-processing');
  await Promise.all([p.waitForNavigation({ timeout: 600000 }).catch(() => {}), p.click('input[name=upload]')]);
  await p.waitForSelector('select#bitrate', { timeout: 600000 });
  const def = await p.$eval('select#bitrate', s => s.value);
  if (bitrate && bitrate !== 'default') await p.selectOption('select#bitrate', bitrate);
  if (shot) await p.screenshot({ path: shot + '-form.png' });
  const t0 = Date.now();
  await p.click('input[name=video-to-mp3], input[value="Convert Video to MP3!"], button:has-text("Convert Video to MP3")');
  await p.waitForSelector('#output audio, #output a[href*=".mp3"]', { timeout: 600000 });
  const tDone = Date.now();
  await p.waitForTimeout(1500);
  const href = await p.evaluate(() => {
    const v = document.querySelector('#output audio source, #output audio');
    const a = [...document.querySelectorAll('#output a')].find(x => /\/save\//.test(x.href) || /\.mp3$/.test(x.href));
    return (v && (v.src || v.getAttribute('src'))) || (a && a.href);
  });
  const text = await p.evaluate(() => document.querySelector('#output')?.innerText.slice(0, 400));
  let bytes;
  if (/^blob:/.test(href)) {
    const arr = await p.evaluate(async h => Array.from(new Uint8Array(await (await fetch(h)).arrayBuffer())), href);
    fs.writeFileSync(out, Buffer.from(arr));
  } else {
    const resp = await p.request.get(new URL(href, p.url()).toString());
    fs.writeFileSync(out, await resp.body());
  }
  if (shot) await p.screenshot({ path: shot + '-result.png', fullPage: true });
  console.log(JSON.stringify({ tool: 'ezgif-video-to-mp3', local: local === 'local', clip, defaultBitrate: def, bitrate: bitrate || 'default', href: href.slice(0, 120), process_s: (tDone - t0) / 1000, bytes: fs.statSync(out).size, text: (text || '').replace(/\s+/g, ' '), at: new Date().toISOString() }));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
