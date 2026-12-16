// Amazon 고객센터 도움말(amazon.com/gp/help/customer/display.html?nodeId=…)을 Chromium으로 열어
// 접힌 질문(a-expander)을 펼친 뒤 본문(.help-service-content)만 저장 (source_diff 머리말 형식)
// 실행: node render-amz.cjs <out.txt> <url> [<out2.txt> <url2> ...]
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const a = process.argv.slice(2);
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ locale: 'en-US', viewport: { width: 1280, height: 900 } });
  for (let i = 0; i < a.length; i += 2) {
    const [out, url] = [a[i], a[i + 1]];
    const page = await ctx.newPage();
    try {
      await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 });
    } catch (e) {
      console.error('goto:', e.message);
    }
    await page.waitForTimeout(1500);
    const text = await page.evaluate(() => {
      for (const d of document.querySelectorAll('details')) d.open = true;
      for (const el of document.querySelectorAll('.a-expander-content')) {
        el.style.display = 'block';
        el.removeAttribute('aria-expanded');
      }
      const main = document.querySelector('.help-service-content') || document.querySelector('.cs-help-content') || document.body;
      const crumbs = document.querySelector('.cs-help-breadcrumb, [class*="breadcrumb"]');
      return document.title + '\n' + location.href + '\n\n' + (crumbs ? crumbs.innerText.replace(/\s+/g, ' ') + '\n\n' : '') + main.innerText;
    });
    fs.writeFileSync(out, `# 가져온 시각: ${new Date().toISOString()}\n# 원본: ${url}\n` + text);
    console.log(out, text.length);
    await page.close();
  }
  await browser.close();
})();
