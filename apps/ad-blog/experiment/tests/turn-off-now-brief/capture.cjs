// Samsung 도움말 쪽의 한 절(소제목부터 정해진 높이)을 Chromium으로 2배 캡처 (turn-off-gemini-in-google-photos/capture.cjs 복사)
// 실행: node capture.cjs <url> "<소제목 글자>" <out.png> [높이=760] [펼칠 탭 글자]
// 본문 폭은 소제목의 조상 중 폭 500~1,000px 블록(없으면 소제목 왼쪽부터 860px). 쿠키 배너·고정 머리글은 숨김
const { chromium } = require('playwright');
(async () => {
  const [url, heading, out, h, tab] = process.argv.slice(2);
  const height = Number(h || 760);
  const browser = await chromium.launch();
  const page = await (await browser.newContext({ locale: 'en-US', viewport: { width: 1280, height: 1400 }, deviceScaleFactor: 2 })).newPage();
  try { await page.goto(url, { waitUntil: 'networkidle', timeout: 60000 }); } catch (e) {}
  await page.waitForTimeout(2500);
  for (const t of ['Accept Cookies', 'Accept all cookies', 'Accept All Cookies', 'Accept', 'Reject All', 'Reject all']) {
    const b = page.getByRole('button', { name: t, exact: true });
    if (await b.count()) { try { await b.first().click({ timeout: 1500 }); break; } catch (e) {} }
  }
  // Samsung US 도움말의 접힌 절(Read more) 펼치기
  for (const el of await page.$$('text=/^Read more$/')) { try { await el.click({ timeout: 800 }); } catch (e) {} }
  // Google 도움말의 접힌 단락(a.zippy) 펼치기
  for (const el of await page.$$('a.zippy')) { try { await el.click({ timeout: 800 }); } catch (e) {} }
  await page.waitForTimeout(800);
  if (tab) { try { const ok = await page.evaluate((t) => { const h = [...document.querySelectorAll('h2, h3, button, a, summary')].find((e) => e.textContent.trim() === t && e.offsetParent); if (!h) return false; (h.closest('.article-accordian-main-split-acc') || h).click(); h.click(); return true; }, tab); if (!ok) throw new Error('x'); await page.waitForTimeout(800); } catch (e) { console.error('탭 없음:', tab); } }
  const r = await page.evaluate((heading) => {
    // 고정 위치 요소(머리글·배너)를 숨겨 캡처에 겹치지 않게
    for (const el of document.querySelectorAll('body *')) { const p = getComputedStyle(el).position; if (p === 'fixed' || p === 'sticky') el.style.visibility = 'hidden'; }
    const cands = [...document.querySelectorAll('h1, h2, h3, h4, h5, a.zippy, strong, b, p, span, li')].filter((e) => e.offsetParent && e.innerText && e.innerText.trim().startsWith(heading));
    if (!cands.length) return null;
    // 소제목 태그를 먼저(옆 목차의 같은 글자를 피함), 그다음 짧은 글자 순
    const isH = (e) => (/^H[1-5]$/.test(e.tagName) || e.matches('a.zippy')) ? 0 : 1;
    cands.sort((a, b) => isH(a) - isH(b) || a.innerText.length - b.innerText.length);
    const el = cands[0];
    // 본문 열: 소제목에서 위로 올라가며 폭이 1,000px 미만인 첫 조상
    let box = el.parentElement; while (box && box.getBoundingClientRect().width < 500) box = box.parentElement;
    while (box && box.getBoundingClientRect().width > 1000 && box !== el) box = null;
    const hb = el.getBoundingClientRect();
    const ab = box ? box.getBoundingClientRect() : { left: hb.left, width: 860 };
    return { y: hb.top + window.scrollY, x: ab.left + window.scrollX, w: ab.width };
  }, heading);
  if (!r) { console.error('소제목 없음:', heading); process.exit(1); }
  const x = Math.max(0, r.x - 24); const w = Math.min(1280 - x, r.w + 48);
  await page.screenshot({ path: out, fullPage: true, clip: { x, y: Math.max(0, r.y - 24), width: w, height } });
  console.log(out, Math.round(x), Math.round(r.y), Math.round(w), height);
  await browser.close();
})();
