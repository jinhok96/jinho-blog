// Google 도움말 FAQ 질문 하나를 눌러 펼치고 질문~답(다음 질문 전까지)을 2배 캡처
// 실행: node capture-faq.cjs <url> "<질문 글자>" <out.png> [아래 여백=16]
const { chromium } = require('playwright');
(async () => {
  const [url, q, out, pad] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await (await browser.newContext({ locale: 'en-US', viewport: { width: 1280, height: 1400 }, deviceScaleFactor: 2 })).newPage();
  try { await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 }); } catch (e) {}
  await page.waitForTimeout(2500);
  const el = page.getByText(q, { exact: false }).first();
  await el.click({ timeout: 5000 });
  await page.waitForTimeout(1200);
  const r = await page.evaluate((q) => {
    for (const e of document.querySelectorAll('body *')) { const p = getComputedStyle(e).position; if (p === 'fixed' || p === 'sticky') e.style.visibility = 'hidden'; }
    const cands = [...document.querySelectorAll('*')].filter((e) => e.offsetParent && e.children.length === 0 && e.innerText && e.innerText.trim().startsWith(q));
    const t = cands[0];
    // 펼침 블록: 질문을 포함하고 높이가 질문보다 큰 첫 조상
    let box = t.parentElement; const th = t.getBoundingClientRect().height;
    while (box && box.getBoundingClientRect().height < th * 2.2) box = box.parentElement;
    const b = box.getBoundingClientRect();
    return { x: b.left + window.scrollX, y: b.top + window.scrollY, w: b.width, h: b.height };
  }, q);
  const p = Number(pad || 16);
  await page.screenshot({ path: out, fullPage: true, clip: { x: Math.max(0, r.x - 16), y: Math.max(0, r.y - 12), width: r.w + 32, height: r.h + 12 + p } });
  console.log(out, JSON.stringify(r));
  await browser.close();
})();
