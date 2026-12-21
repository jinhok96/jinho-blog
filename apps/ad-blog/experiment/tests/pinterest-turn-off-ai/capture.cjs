// Pinterest 도움말의 절을 2배로 캡처 (머리글 로고·채팅 버튼 같은 고정 요소는 숨김)
// 실행: node capture.cjs <url> <out.png> <시작 문구> [끝 문구(이 절 앞에서 멈춤)] [--device web|android|ios] [--mark 문구]...
// 절은 article 안 [id^=section-] 단위. 시작 문구가 든 절부터 끝 문구가 든 절 직전까지의 보이는 절을 합쳐 자름
const { chromium } = require('playwright');
(async () => {
  const args = process.argv.slice(2);
  const opt = (k) => { const i = args.indexOf(k); return i >= 0 ? args.splice(i, 2)[1] : null; };
  const device = opt('--device');
  const marks = []; let m; while ((m = opt('--mark'))) marks.push(m);
  const [url, out, start, end] = args;
  const browser = await chromium.launch();
  const page = await (await browser.newContext({ locale: 'en-US', viewport: { width: 1200, height: 900 }, deviceScaleFactor: 2 })).newPage();
  await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.waitForTimeout(5000);
  if (device) {
    await page.evaluate((d) => {
      for (const sw of document.querySelectorAll('pin-device-specific')) {
        const l = sw.shadowRoot && sw.shadowRoot.querySelector(`[data-device="${d}"]`);
        if (l) l.click();
      }
    }, device);
    await page.waitForTimeout(1200);
  }
  const box = await page.evaluate(({ start, end, marks }) => {
    for (const el of document.querySelectorAll('body *')) {
      const p = getComputedStyle(el).position;
      if ((p === 'fixed' || p === 'sticky') && !el.closest('article')) el.style.visibility = 'hidden';
    }
    const secs = [...document.querySelectorAll('article [id^=section-]')].filter(s => s.getBoundingClientRect().height > 0);
    const si = secs.findIndex(s => s.innerText.includes(start));
    if (si < 0) return null;
    let ei = end ? secs.findIndex((s, i) => i > si && s.innerText.includes(end)) : -1;
    if (ei < 0) ei = si + 1;
    for (const mk of marks) {
      const walker = document.createTreeWalker(document.querySelector('article'), NodeFilter.SHOW_TEXT);
      let n; while ((n = walker.nextNode())) {
        if (!n.parentElement || n.parentElement.getBoundingClientRect().height === 0) continue;
        const i = n.data.indexOf(mk);
        if (i < 0) continue;
        const r = document.createRange(); r.setStart(n, i); r.setEnd(n, i + mk.length);
        const span = document.createElement('span');
        span.style.cssText = 'outline:3px solid #1d5fd6;outline-offset:3px;border-radius:4px';
        r.surroundContents(span); break;
      }
    }
    const rs = secs.slice(si, ei).map(s => s.getBoundingClientRect());
    const top = Math.min(...rs.map(r => r.top)) + scrollY, bottom = Math.max(...rs.map(r => r.bottom)) + scrollY;
    const left = Math.min(...rs.map(r => r.left)), right = Math.max(...rs.map(r => r.right));
    return { x: Math.max(0, left - 24), y: Math.max(0, top - 20), width: right - left + 48, height: bottom - top + 36 };
  }, { start, end, marks });
  if (!box) { console.log('start not found'); process.exit(1); }
  await page.screenshot({ path: out, clip: box, fullPage: true });
  console.log(out, JSON.stringify(box));
  await browser.close();
})();
