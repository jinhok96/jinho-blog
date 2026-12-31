// Meta 도움말 페이지의 한 부분을 2배로 캡처 (meta-ai-glasses-privacy/capture.cjs 복사, 여백·상자 두께만 고침) (머리글 로고·검색창·고정 요소는 잘라 냄)
// 실행: node capture.cjs <url> <out.png> <시작 문구> <끝 문구> [--root 선택자] [--mark 문구]...
// 시작 문구가 든 가장 작은 블록의 위쪽부터 끝 문구가 든 가장 작은 블록의 아래쪽까지, root(기본 article) 폭으로 자름
// --mark 문구는 accent(#1d5fd6) 상자로 표시
const { chromium } = require('playwright');
(async () => {
  const args = process.argv.slice(2);
  const opt = (k) => { const i = args.indexOf(k); return i >= 0 ? args.splice(i, 2)[1] : null; };
  const root = opt('--root') || 'article';
  const marks = []; let m; while ((m = opt('--mark'))) marks.push(m);
  const [url, out, start, end] = args;
  const browser = await chromium.launch();
  const page = await (await browser.newContext({ locale: 'en-US', viewport: { width: 1200, height: 900 }, deviceScaleFactor: 2 })).newPage();
  await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.waitForTimeout(5000);
  const box = await page.evaluate(({ root, start, end, marks }) => {
    for (const el of document.querySelectorAll('body *')) {
      const p = getComputedStyle(el).position;
      if (p === 'fixed' || p === 'sticky') el.style.visibility = 'hidden';
    }
    const R = document.querySelector(root);
    if (!R) return { err: 'root not found' };
    const smallest = (txt, after = -Infinity) => {
      // 문서 순서로 처음 나오는(after보다 아래) 블록 중 가장 작은 것
      let best = null;
      for (const el of R.querySelectorAll('*')) {
        if (!el.innerText || !el.innerText.includes(txt)) continue;
        const r = el.getBoundingClientRect();
        if (r.height === 0 || r.top + scrollY < after) continue;
        if (!best || r.height * r.width < best.r.height * best.r.width) best = { el, r };
      }
      return best;
    };
    const first = (txt, after = -Infinity) => {
      const walker = document.createTreeWalker(R, NodeFilter.SHOW_TEXT);
      let n;
      while ((n = walker.nextNode())) {
        const el = n.parentElement;
        if (!el || !n.data.includes(txt)) continue;
        const r = el.getBoundingClientRect();
        if (r.height === 0 || r.top + scrollY < after) continue;
        return { el, r };
      }
      return smallest(txt, after);
    };
    for (const mk of marks) {
      // 문구가 한 텍스트 조각 안에 있으면 그 부분만, 여러 조각(굵은 글씨 등)에 걸치면 그 문구를 담은 가장 작은 블록을 상자로
      const walker = document.createTreeWalker(R, NodeFilter.SHOW_TEXT);
      let n; let done = false;
      while (!done && (n = walker.nextNode())) {
        if (!n.parentElement || n.parentElement.getBoundingClientRect().height === 0) continue;
        const i = n.data.indexOf(mk);
        if (i < 0) continue;
        const r = document.createRange(); r.setStart(n, i); r.setEnd(n, i + mk.length);
        const span = document.createElement('span');
        span.style.cssText = 'outline:2px solid #1d5fd6;outline-offset:1px;border-radius:4px';
        r.surroundContents(span); done = true;
      }
      if (!done) {
        const b = smallest(mk);
        if (!b) return { err: 'mark not found: ' + mk };
        b.el.style.cssText += ';outline:2px solid #1d5fd6;outline-offset:1px;border-radius:4px';
      }
    }
    const s = first(start);
    const e = s && first(end, s.r.top + scrollY - 20);
    if (!s) return { err: 'start not found' };
    if (!e) return { err: 'end not found' };
    const rr = R.getBoundingClientRect();
    const top = s.r.top + scrollY, bottom = e.r.bottom + scrollY;
    return { x: Math.max(0, rr.left - 20), y: Math.max(0, top - 10), width: rr.width + 40, height: bottom - top + 22 };
  }, { root, start, end, marks });
  if (!box || box.err) { console.log(box && box.err); await browser.close(); process.exit(1); }
  await page.screenshot({ path: out, clip: box, fullPage: true });
  console.log(out, JSON.stringify(box));
  await browser.close();
})();
