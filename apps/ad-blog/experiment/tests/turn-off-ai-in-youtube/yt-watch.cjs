// 로그인 없이 재생 화면의 설정 메뉴·오디오 트랙·설명란 AI 표시 확인
// node yt-watch.cjs <videoId> <out-prefix>
const { chromium } = require('playwright');
(async () => {
  const [id, out] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await (await browser.newContext({ locale: 'en-US', viewport: { width: 1280, height: 900 } })).newPage();
  await page.goto('https://www.youtube.com/watch?v=' + id, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.waitForTimeout(7000);
  console.log('TITLE', await page.title());
  try { await page.keyboard.press('k'); } catch (e) {}
  await page.waitForTimeout(800);
  // 설명란 펼치기
  try { await page.click('#description-inline-expander #expand', { timeout: 3000 }); } catch (e) {}
  await page.waitForTimeout(1000);
  const desc = await page.evaluate(() => (document.querySelector('#description') || {}).innerText || '');
  console.log('DESC_HAS_AUTODUB', /auto-dubbed/i.test(desc), 'SUMMARY', /summary/i.test(desc));
  const btns = await page.evaluate(() => [...document.querySelectorAll('#below button, #actions button')].map(b => (b.getAttribute('aria-label') || b.innerText || '').trim()).filter(Boolean).slice(0, 30));
  console.log('BUTTONS', JSON.stringify(btns));
  // 설정 메뉴
  await page.hover('#movie_player');
  await page.click('.ytp-settings-button', { timeout: 5000 });
  await page.waitForTimeout(1000);
  const items = await page.evaluate(() => [...document.querySelectorAll('.ytp-settings-menu .ytp-menuitem')].map(m => m.innerText.replace(/\n/g, ' | ')));
  console.log('MENU', JSON.stringify(items));
  await page.screenshot({ path: out + '-menu.png' });
  const audio = await page.$('.ytp-settings-menu .ytp-menuitem:has-text("Audio track")');
  if (audio) {
    await audio.click();
    await page.waitForTimeout(1000);
    const opts = await page.evaluate(() => [...document.querySelectorAll('.ytp-settings-menu .ytp-menuitem')].map(m => m.innerText.replace(/\n/g, ' | ')));
    console.log('AUDIO', JSON.stringify(opts));
    await page.screenshot({ path: out + '-audio.png' });
  }
  await browser.close();
})();
