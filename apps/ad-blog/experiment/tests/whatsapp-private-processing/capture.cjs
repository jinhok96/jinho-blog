// WhatsApp Help Center 문서의 한 절을 2배로 캡처 (소제목부터 끝 표식 직전까지, 본문 열 폭)
// 실행: node capture.cjs <url> <시작 소제목(정확히)> <끝 표식(앞부분 일치)> <out.png> [높이(CSS px, 끝 표식 대신)]
// 머리글의 WhatsApp 로고·글 속 그림은 잘라 내는 범위 밖이 되게 시작·끝을 정함
const { chromium } = require('playwright');
(async () => {
  const [url, start, end, out, fixedH] = process.argv.slice(2);
  const b = await chromium.launch();
  const ctx = await b.newContext({ locale: 'en-US', viewport: { width: 1280, height: 900 }, deviceScaleFactor: 2 });
  const p = await ctx.newPage();
  await p.goto(url, { waitUntil: 'networkidle', timeout: 60000 }).catch(() => {});
  await p.waitForTimeout(2500);
  const box = await p.evaluate(([s, e]) => {
    const leaves = [...document.querySelectorAll('body *')].filter((x) => x.childElementCount === 0 && x.innerText && x.innerText.trim());
    const si = leaves.findIndex((x) => x.innerText.trim() === s);
    if (si < 0) return null;
    const ei = leaves.findIndex((x, i) => i > si && x.innerText.trim().startsWith(e));
    const sr = leaves[si].getBoundingClientRect();
    const er = ei > 0 ? leaves[ei].getBoundingClientRect() : null;
    // 본문 열: 시작 소제목의 h2/div 조상 중 폭 700~800인 것
    let col = leaves[si];
    while (col && col.getBoundingClientRect().width < 700) col = col.parentElement;
    const cr = col.getBoundingClientRect();
    const y0 = sr.top + window.scrollY - 16;
    const y1 = (er ? er.top + window.scrollY : sr.bottom + window.scrollY + 400) - 10;
    // 고정 머리글 숨김
    for (const el of document.querySelectorAll('*')) {
      const st = getComputedStyle(el);
      if (st.position === 'fixed' || st.position === 'sticky') el.style.visibility = 'hidden';
    }
    return { x: cr.left - 16, y: y0, width: cr.width + 32, height: y1 - y0 };
  }, [start, end]);
  if (box && fixedH) box.height = Number(fixedH);
  if (!box) throw new Error('시작 소제목 없음: ' + start);
  await p.screenshot({ path: out, clip: box, fullPage: true });
  console.log(out, JSON.stringify(box));
  await b.close();
})();
