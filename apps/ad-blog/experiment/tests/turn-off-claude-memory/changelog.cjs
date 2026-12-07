// claude.com/changelog(공식 변경 기록)를 Chromium으로 열어 'Memory' 필터를 누르고 목록 텍스트를 저장
// 실행: node changelog.cjs <out.txt>
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [out] = process.argv.slice(2);
  const url = 'https://claude.com/changelog';
  const browser = await chromium.launch();
  const page = await (await browser.newContext({ locale: 'en-US', viewport: { width: 1200, height: 1000 } })).newPage();
  try { await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 }); } catch (e) {}
  await page.waitForTimeout(2000);
  let clicked = false;
  for (const el of await page.$$('button, a, label, [role="button"], [role="tab"], [role="checkbox"]')) {
    const t = ((await el.innerText().catch(() => '')) || '').trim();
    if (t === 'Memory') { try { await el.click({ timeout: 2000 }); clicked = true; break; } catch (e) {} }
  }
  await page.waitForTimeout(2500);
  for (let i = 0; i < 15; i++) {
    let more = null;
    for (const el of await page.$$('button, a')) {
      const t = ((await el.innerText().catch(() => '')) || '').trim().toLowerCase();
      if (/^(load more|show more|see more|more)$/.test(t)) { more = el; break; }
    }
    if (!more) break;
    try { await more.click({ timeout: 2000 }); await page.waitForTimeout(1500); } catch (e) { break; }
  }
  const text = await page.evaluate(() => document.title + '\n' + location.href + '\n\n' + document.body.innerText);
  fs.writeFileSync(out, `# 가져온 시각: ${new Date().toISOString()}\n# 원본: ${url} (Memory 필터 ${clicked ? '누름' : '못 누름'})\n` + text);
  console.log(out, text.length, clicked);
  await browser.close();
})();
