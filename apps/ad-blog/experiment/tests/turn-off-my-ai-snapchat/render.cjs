// Snapchat 도움말·Snap 개인정보 페이지를 Chromium으로 열어 본문 텍스트와 링크를 저장
// 실행: node render.cjs <url> <out.txt> [links.txt]
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [url, out, linksOut] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await (await browser.newContext({ locale: 'en-US', viewport: { width: 1200, height: 900 } })).newPage();
  try { await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 }); } catch (e) {}
  await page.waitForTimeout(2500);
  for (const el of await page.$$('[aria-expanded="false"]')) { try { await el.click({ timeout: 800 }); } catch (e) {} }
  await page.waitForTimeout(800);
  const res = await page.evaluate(() => {
    const art = document.querySelector('article') || document.querySelector('main') || document.body;
    const links = [...art.querySelectorAll('a[href]')].map(a => a.innerText.trim().replace(/\s+/g, ' ') + '\t' + a.href);
    return { text: document.title + '\n' + location.href + '\n\n' + art.innerText, links };
  });
  fs.writeFileSync(out, `# 가져온 시각: ${new Date().toISOString()}\n# 원본: ${url}\n` + res.text);
  if (linksOut) fs.writeFileSync(linksOut, res.links.join('\n'));
  console.log(out, res.text.length, 'links', res.links.length);
  await browser.close();
})();
