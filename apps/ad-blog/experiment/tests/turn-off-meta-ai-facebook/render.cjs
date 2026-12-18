// Facebook Help Center·Meta Privacy Center 문서를 Chromium으로 열어 본문 텍스트를 저장 (source_diff 머리말 형식, turn-off-meta-ai-whatsapp/render.cjs 복사)
// 실행: node render.cjs <url> <out.txt> [--links links.tsv]
// --links: 페이지 안 링크(텍스트·주소)를 따로 저장 (도움말 목차에서 문서 번호 찾기용)
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const args = process.argv.slice(2);
  const [url, out] = args;
  const li = args.indexOf('--links');
  const linksOut = li >= 0 ? args[li + 1] : null;
  const browser = await chromium.launch();
  const ctx = await browser.newContext({
    locale: 'en-US',
    viewport: { width: 1280, height: 900 },
    userAgent:
      'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36',
  });
  const page = await ctx.newPage();
  try {
    await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 });
  } catch (e) {
    console.error('goto:', e.message);
  }
  await page.waitForTimeout(2500);
  for (const t of ['Accept', 'Allow all cookies', 'Accept All', 'Only allow essential cookies']) {
    try {
      await page.getByRole('button', { name: t, exact: true }).first().click({ timeout: 700 });
    } catch (e) {}
  }
  for (const el of await page.$$('[aria-expanded="false"], summary')) {
    try {
      await el.click({ timeout: 500 });
    } catch (e) {}
  }
  await page.waitForTimeout(800);
  const text = await page.evaluate(() => {
    for (const d of document.querySelectorAll('details')) d.open = true;
    return document.title + '\n' + location.href + '\n\n' + document.body.innerText;
  });
  fs.writeFileSync(out, `# 가져온 시각: ${new Date().toISOString()}\n# 원본: ${url}\n` + text);
  if (linksOut) {
    const links = await page.evaluate(() =>
      [...document.querySelectorAll('a[href]')].map((a) => a.innerText.trim().replace(/\s+/g, ' ') + '\t' + a.href),
    );
    fs.writeFileSync(linksOut, [...new Set(links)].join('\n'));
  }
  console.log(out, page.url(), text.length);
  await browser.close();
})();
