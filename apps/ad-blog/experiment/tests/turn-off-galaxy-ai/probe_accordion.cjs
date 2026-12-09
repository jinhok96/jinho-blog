const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 900 }, userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36' });
  await p.goto(process.argv[2], { waitUntil: 'domcontentloaded', timeout: 60000 });
  await p.waitForTimeout(5000);
  const info = await p.evaluate((t) => {
    const h = [...document.querySelectorAll('h2')].find((e) => e.textContent.trim() === t);
    const out = [];
    let x = h;
    for (let i = 0; i < 4; i++) { x = x.parentElement; out.push(x.className + ' children=' + [...x.children].map(c => c.tagName + '.' + c.className.toString().slice(0,40) + '(' + c.textContent.trim().slice(0,30).replace(/\s+/g,' ') + ')').slice(0,6).join(' | ')); }
    return out.join('\n');
  }, process.argv[3]);
  console.log(info);
  await b.close();
})();
