// 글을 쓸 때 저장한 1차 출처 사본(tests/{slug}/source-*.txt)과 지금 페이지를 문장 단위로 비교한다.
//
// 2026-11-08 세션 90 (`seo-audit` Content Quality: Accurate information / Updated and current).
// 도움말 문서는 공지 없이 고쳐짐 (예: Gemini 도움말이 10-26 ~ 11-07 사이 메뉴 이름 'Settings & help' → 'Settings',
// Connected Apps 끊기 '스위치' → 'More options > Disconnect'). 링크가 살아 있는지는 extlink_check.py,
// 문장이 바뀌었는지는 이 도구가 봄.
//
// 대상: 지금 공개 중인 글(content/posts/{slug}.mdx)의 사본 중 셋째 줄 안에 `# 원본: {URL}` 머리말이 있는 것
//       (지운 글 사본은 --all일 때만). 같은 URL 사본이 여럿이면 글마다 가장 최근에 받은 것과 비교하고,
//       여러 글이 같은 URL을 쓰면 페이지는 한 번만 엶. 머리말 없는 사본(curl로 받은 HTML 등)은 건너뜀.
//       `# 방법:` 줄이 있는 사본(curl·JSON·PDF: 브라우저로 열면 확인 화면이 나오던 곳)은 열지 않고 도메인별 개수만 알림
// 실행: node apps/ad-blog/experiment/tools/source_diff.cjs [--slug a,b] [--all] [--save] [--max 8] [--json 저장경로] [--pages 저장경로]
//   --save  고쳐진 문장이 있는 출처만 `{원래 이름에서 날짜 뺀 것}-{한국 날짜}.txt`로 새 사본 저장 (사실 확인표에서 인용)
//   --pages 받은 페이지 본문을 저장하고, 파일이 이미 있으면 거기 있는 URL은 다시 열지 않음 (비교 규칙만 바꿔 다시 볼 때)
// 비교 (2026-12-31 세션 139 개편: 바뀜 722/1,000개가 대부분 렌더러 차이라 실제 개정을 가려내지 못했음):
//   - 30자 이상 문장을 상대 본문 전체에서 찾되 글자·숫자만 남겨 비교 → 줄바꿈·목록 기호·따옴표·머리글이 붙은 위치 차이는 잡지 않음
//   - 여러 줄이 붙은 긴 문장(메뉴·목차)은 줄마다 다시 찾아 정말 없는 줄만 남김
//   - 없어진 문장마다 새 본문에서 비슷한 문장(단어 겹침 60% 이상)을 찾아 '고쳐짐'(− / + 한 쌍)과 '사라짐'으로 나눔
//   - 한 도메인의 서로 다른 문서 3개 이상에서 똑같이 없어지거나 생긴 문장은 사이트 틀(머리글·바닥글)로 보고 뺌
//   - 새로 보이는 문장만 있는 출처는 '추가만'(페이지 틀이 섞임)으로 개수만 셈. 고쳐진 출처에서는 새 문장도 보여 줌
//     (예: 고쳐진 메뉴 이름보다 새로 붙은 '1월 19일부터 켜짐' 한 문장이 더 중요할 수 있음)
//   - 옛 문장의 80% 이상이 없고 짝도 거의 없으면 봇 확인·빈 본문으로 보고 '확인 불가'
//   - 없어진 문장의 연속 6단어가 글이나 사실 확인표에 있으면 `[인용]`을 붙임. 인용한 문장이 고쳐진 출처가 맨 위,
//     사라짐만 있는 출처(추출 차이가 많이 섞임)는 끝에 한 줄씩
//   Apple 설명서는 목차를 빼고 본문(#article-section 등)만 읽음 (tests/siri-history-on-iphone/render.cjs와 같은 선택자)
// 판단은 사람이: 바뀐 문장이 글의 단계·수치·이름과 관계있을 때만 글을 고침 (README 개선 세션 7 '문제 찾기')
// Playwright는 클라우드 세션에 미리 설치된 것을 씀 (require('playwright'))
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const TESTS = path.resolve(__dirname, '..', 'tests');
const POSTS = path.resolve(__dirname, '..', '..', 'content', 'posts');
const CONCURRENCY = 10;
const PER_HOST = 3; // 한 도메인에 동시에 여는 페이지 수
const PAIR_MIN = 0.6; // '고쳐짐'으로 묶는 단어 겹침(Dice)
const FRAME_MIN = 3; // 한 도메인의 서로 다른 문서 이만큼에서 똑같이 없어진 문장은 사이트 틀(머리글·바닥글)로 보고 뺌
const GONE_MAX = 0.8; // 이 비율 넘게 옛 문장이 없으면 본문을 못 받은 것으로 봄
const SELECTOR = '#article-section, #sections, article, main, .main';

function args() {
  const a = process.argv.slice(2);
  const get = (k) => (a.includes(k) ? a[a.indexOf(k) + 1] : undefined);
  return {
    slugs: get('--slug') ? get('--slug').split(',') : null,
    all: a.includes('--all'),
    save: a.includes('--save'),
    max: Number(get('--max') || 8),
    json: get('--json'),
    pages: get('--pages'),
  };
}

function kstDate() {
  return new Date(Date.now() + 9 * 3600e3).toISOString().slice(0, 10);
}

/** tests/{slug}/source-*.txt 중 `# 원본:` 머리말이 있는 사본 → {url: 최신 파일} (slug별, all이 아니면 공개 중인 글만) */
function collect(slugs, all) {
  const out = [];
  for (const slug of fs.readdirSync(TESTS).sort()) {
    const dir = path.join(TESTS, slug);
    if (!fs.statSync(dir).isDirectory() || (slugs && !slugs.includes(slug))) continue;
    if (!all && !fs.existsSync(path.join(POSTS, `${slug}.mdx`))) continue;
    const byUrl = {};
    for (const name of fs.readdirSync(dir).filter((n) => /^source-.*\.txt$/.test(n))) {
      const head = fs.readFileSync(path.join(dir, name), 'utf8').split('\n', 5).join('\n');
      const m = head.match(/^# 원본: (\S+)/m);
      if (!m) continue;
      const manual = /^# 방법: /m.test(head);
      // 같은 URL이면 '가져온 시각'이 가장 늦은 사본 (없으면 파일 이름)
      const fetched = (head.match(/^# 가져온 시각: (\S+)/m) || [])[1] || '';
      const prev = byUrl[m[1]];
      if (!prev || fetched > prev.fetched || (fetched === prev.fetched && name > prev.name)) byUrl[m[1]] = { name, fetched, manual };
    }
    for (const [url, { name, manual }] of Object.entries(byUrl)) out.push({ slug, url, file: path.join(dir, name), manual });
  }
  return out;
}

const LINE = '\u0001'; // 이어 붙인 줄의 경계 표시

/** 머리말(#)·제목·주소 줄을 빼고 문장 집합으로 (문장 안 줄 경계는 LINE으로 남김) */
function sentences(text, fromPage = false) {
  let lines = text.split('\n').filter((l) => !l.startsWith('# '));
  // 사본 형식: 제목 줄 + 주소 줄 + 본문 → 제목·주소를 뺌 (지금 페이지는 본문만 넘김)
  if (!fromPage && /^https?:\/\//.test((lines[1] || '').trim())) lines = lines.slice(2);
  const joined = lines.filter((l) => !/^https?:\/\//.test(l.trim())).map((l) => l.replace(/\s+/g, ' ').trim()).filter(Boolean).join(LINE).replace(/[ \u0001]+([.,;:!?])/g, '$1');
  // 30자 이상 문장만, 본문에 섞인 스크립트·JSON 조각(중괄호)과 Apple 설명서 틀(판 선택·목차·이전/다음·'Helpful?' 의견 칸)은 뺌
  // (세션 56~58 사본은 바깥 main을 읽어 이 틀이 들어 있음)
  const clean = (s) => s
    .replace(/^.*?\bTable of Contents[\s\u0001]+/, '')
    .replace(/(^|[\s\u0001]+)Previous[\s\u0001].*?\bHelpful\?$/, '')
    .replace(/[\s\u0001]*\bHelpful\?$/, '')
    .trim();
  const list = joined.split(/(?<=[.!?])[\s\u0001]+/).map(clean)
    .filter((s) => s.length >= 30 && !/[{}]/.test(s) && !/character limit|Thanks for your feedback|personal information in your comment/i.test(s));
  return { list: [...new Set(list)], squashed: squash(joined) };
}

/** 글자·숫자만 남김 (띄어쓰기·기호·따옴표 모양·대소문자 차이를 없앰) */
function squash(text) {
  return text.normalize('NFKC').toLowerCase().replace(/[^\p{L}\p{N}]+/gu, '');
}

function words(text) {
  return text.normalize('NFKC').toLowerCase().match(/[\p{L}\p{N}]+/gu) || [];
}

/** 두 문장의 단어 겹침 (Dice, 0~1) */
function dice(a, b) {
  const rest = new Map();
  for (const w of b) rest.set(w, (rest.get(w) || 0) + 1);
  let hit = 0;
  for (const w of a) if (rest.get(w)) { hit += 1; rest.set(w, rest.get(w) - 1); }
  return (2 * hit) / (a.length + b.length || 1);
}

function count(text, part) {
  return part ? text.split(part).length - 1 : 0;
}

/**
 * own의 문장 중 상대 본문에 없는 것. 여러 줄짜리 긴 문장은 없는 줄(30자 이상)만 남기고, 줄이 모두 있으면(순서·틀 차이) 뺌.
 * 상대 본문에 있어도 나온 횟수가 줄었으면 없는 것으로 봄 (표에서 같은 조건 두 행 중 하나만 바뀐 경우)
 */
function missing(own, other) {
  const out = [];
  const lacks = (s) => { const q = squash(s); return count(other.squashed, q) < count(own.squashed, q); };
  for (const s of own.list) {
    if (!lacks(s)) continue;
    const lines = s.split(LINE);
    if (lines.length > 1) {
      const absent = lines.filter(lacks);
      if (!absent.length) continue;
      if (s.length > 250) { out.push(...absent.filter((l) => l.length >= 30)); continue; }
    }
    out.push(lines.join(' '));
  }
  return [...new Set(out)];
}

/** 옛 본문·새 본문 비교 → { edited: [[옛, 새]], removed, added, gone(옛 문장 중 없어진 비율) } */
function compare(old, cur) {
  const gone = missing(old, cur);
  const added = missing(cur, old);
  const pool = added.map((s) => ({ s, w: words(s) }));
  const edited = [];
  const removed = [];
  for (const s of gone) {
    const w = words(s);
    let best = null;
    for (const c of pool) {
      const score = dice(w, c.w);
      if (score >= PAIR_MIN && (!best || score > best.score)) best = { c, score };
    }
    if (best) { edited.push([s, best.c.s]); pool.splice(pool.indexOf(best.c), 1); } else removed.push(s);
  }
  return { edited, removed, added: pool.map((c) => c.s), gone: old.list.length ? gone.length / old.list.length : 0 };
}

/** 같은 문서의 기기별 주소(?cms_platform=…)를 하나로 보는 [도메인, 문서] */
function docOf(url) {
  try { const u = new URL(url); return [u.host, u.pathname.replace(/\/+$/, '')]; } catch (e) { return [url, url]; }
}

/** 도메인마다 서로 다른 문서 FRAME_MIN개 이상에서 똑같이 없어진 문장(사이트 틀)을 diff에서 뺌 */
function dropFrames(diffs) {
  const docs = new Map();
  const key = (url, s) => `${docOf(url)[0]} ${squash(s)}`;
  for (const { url, diff } of diffs) {
    for (const s of [...diff.removed, ...diff.added, ...diff.edited.map(([a]) => a)]) {
      const k = key(url, s);
      if (!docs.has(k)) docs.set(k, new Set());
      docs.get(k).add(docOf(url)[1]);
    }
  }
  const isFrame = (url, s) => docs.get(key(url, s)).size >= FRAME_MIN;
  for (const { url, diff } of diffs) {
    diff.removed = diff.removed.filter((s) => !isFrame(url, s));
    diff.edited = diff.edited.filter(([s]) => !isFrame(url, s));
    diff.added = diff.added.filter((s) => !isFrame(url, s));
  }
}

/** 글과 사실 확인표에 문장의 연속 6단어가 있는지 (글이 실제로 기대는 문장인지) */
function citedIn(slug) {
  const files = [path.join(POSTS, `${slug}.mdx`), path.join(TESTS, slug, 'factcheck.md'), path.join(TESTS, slug, 'facts.md')];
  const text = files.filter((f) => fs.existsSync(f)).map((f) => ` ${words(fs.readFileSync(f, 'utf8')).join(' ')} `).join('\n');
  return (sentence) => {
    const w = words(sentence);
    for (let i = 0; i + 6 <= w.length; i += 1) if (text.includes(` ${w.slice(i, i + 6).join(' ')} `)) return true;
    return false;
  };
}

async function render(ctx, url) {
  const page = await ctx.newPage();
  try {
    try { await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 45000 }); } catch (e) { /* 늦게 끝나는 페이지도 읽음 */ }
    await page.waitForTimeout(3000);
    // 접힌 단락 펼치기: 본문 안 요소만, 최대 40개 (사이트 메뉴의 aria-expanded까지 누르면 페이지마다 수십 초가 걸림)
    const toggles = await page.$$(`:is(${SELECTOR}) :is(a.zippy, [aria-expanded="false"])`);
    for (const el of toggles.slice(0, 40)) { try { await el.click({ timeout: 300 }); } catch (e) { /* 펼칠 수 없는 요소 */ } }
    await page.waitForTimeout(500);
    return await page.evaluate((sel) => {
      // 선택자 목록 순서대로 (querySelector에 목록을 통째로 주면 문서 순서상 먼저 나오는 바깥 main을 고름 → Apple 목차가 섞임)
      const art = sel.split(',').map((s) => document.querySelector(s.trim())).find(Boolean) || document.body;
      for (const el of art.querySelectorAll('*')) { if (getComputedStyle(el).display === 'none') el.style.display = 'block'; }
      return { title: document.title, href: location.href, text: art.innerText, at: new Date().toISOString() };
    }, SELECTOR);
  } catch (e) {
    return { error: e.message };
  } finally {
    await page.close();
  }
}

/** 도메인마다 PER_HOST개까지만 동시에 열며 URL 전부 렌더링 → Map(url → 결과) */
async function renderAll(ctx, urls, pages) {
  const queue = urls.filter((u) => !pages.has(u));
  const active = new Map();
  const host = (u) => { try { return new URL(u).host; } catch (e) { return u; } };
  await Promise.all(Array.from({ length: CONCURRENCY }, async () => {
    while (queue.length) {
      const i = queue.findIndex((u) => (active.get(host(u)) || 0) < PER_HOST);
      if (i < 0) { await new Promise((r) => setTimeout(r, 200)); continue; }
      const [url] = queue.splice(i, 1);
      const h = host(url);
      active.set(h, (active.get(h) || 0) + 1);
      pages.set(url, await render(ctx, url));
      active.set(h, active.get(h) - 1);
      process.stderr.write(`${pages.size}/${urls.length} ${url}\n`);
    }
  }));
  return pages;
}

(async () => {
  const opt = args();
  const found = collect(opt.slugs, opt.all);
  const manual = found.filter((j) => j.manual);
  const jobs = found.filter((j) => !j.manual);
  if (!jobs.length) {
    console.log('비교할 사본이 없습니다 (`# 원본:` 머리말이 있는 tests/{slug}/source-*.txt).');
    return;
  }
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ locale: 'en-US', viewport: { width: 1100, height: 900 } });
  // 글자만 비교하므로 그림·글꼴·영상은 받지 않음
  await ctx.route('**/*', (route) => (['image', 'media', 'font'].includes(route.request().resourceType()) ? route.abort() : route.continue()));
  const saved = opt.pages && fs.existsSync(opt.pages) ? Object.entries(JSON.parse(fs.readFileSync(opt.pages, 'utf8'))) : [];
  const urls = [...new Set(jobs.map((j) => j.url))];
  const pages = await renderAll(ctx, urls, new Map(saved));
  await browser.close();
  if (opt.pages) fs.writeFileSync(opt.pages, JSON.stringify(Object.fromEntries(pages)));

  const results = [];
  const cited = {};
  const compared = [];
  for (const job of jobs) {
    const now = pages.get(job.url);
    if (now.error || !now.text || now.text.trim().length < 200) {
      results.push({ ...job, status: 'error', note: now.error || '본문이 비어 있음 (로그인·봇 확인 화면일 수 있음)' });
      continue;
    }
    const old = sentences(fs.readFileSync(job.file, 'utf8'));
    const diff = compare(old, sentences(now.text, true));
    if (diff.gone > GONE_MAX && diff.edited.length < old.list.length * 0.2) {
      results.push({ ...job, ...diff, status: 'error', note: `옛 문장 ${old.list.length}개 중 ${Math.round(diff.gone * 100)}%가 없음 (봇 확인·다른 화면·전면 개정 → 직접 열어 확인)` });
      continue;
    }
    compared.push({ job, now, url: job.url, diff });
  }
  dropFrames(compared);
  for (const { job, now, diff } of compared) {
    const isCited = (cited[job.slug] ||= citedIn(job.slug));
    const citedEdits = diff.edited.filter(([s]) => isCited(s)).length;
    const citedCount = citedEdits + diff.removed.filter(isCited).length;
    const status = diff.edited.length || diff.removed.length ? 'changed' : diff.added.length ? 'added' : 'same';
    let copy;
    if (diff.edited.length && opt.save) {
      const base = path.basename(job.file, '.txt').replace(/-\d{4}-\d{2}-\d{2}$/, '');
      copy = path.join(path.dirname(job.file), `${base}-${kstDate()}.txt`);
      if (copy !== job.file) fs.writeFileSync(copy, `# 가져온 시각: ${now.at}\n# 원본: ${job.url}\n${now.title}\n${now.href}\n\n${now.text}`);
      else copy = undefined;
    }
    results.push({ ...job, ...diff, status, cited: citedCount, citedEdits, saved: copy });
  }

  const of = (st) => results.filter((r) => r.status === st);
  const rel = (f) => path.relative(TESTS, f);
  const changed = of('changed').sort((a, b) => b.citedEdits - a.citedEdits || b.edited.length - a.edited.length || b.cited - a.cited || rel(a.file).localeCompare(rel(b.file)));
  const errors = of('error').sort((a, b) => rel(a.file).localeCompare(rel(b.file)));
  console.log(`## 1차 출처 문장 비교 (${kstDate()} KST, 출처 ${results.length}개 · 페이지 ${urls.length}개 · 고쳐짐 ${changed.filter((r) => r.edited.length).length}(인용한 문장 ${changed.filter((r) => r.citedEdits).length}) · 사라짐만 ${changed.filter((r) => !r.edited.length).length} · 추가만 ${of('added').length} · 그대로 ${of('same').length} · 확인 불가 ${errors.length})\n`);
  for (const r of changed.filter((c) => c.edited.length)) {
    const isCited = cited[r.slug];
    const mark = (s) => (isCited(s) ? '[인용] ' : '');
    console.log(`### ${rel(r.file)} (고쳐짐 ${r.edited.length} · 사라짐 ${r.removed.length} · 추가 ${r.added.length} · 인용 ${r.cited})\n${r.url}${r.saved ? `\n새 사본: ${rel(r.saved)}` : ''}`);
    const first = (list, key) => [...list].sort((a, b) => isCited(key(b)) - isCited(key(a))).slice(0, opt.max);
    for (const [s, t] of first(r.edited, (x) => x[0])) console.log(`- ${mark(s)}− ${s.slice(0, 300)}\n  + ${t.slice(0, 300)}`);
    for (const s of first(r.removed, (x) => x)) console.log(`- ${mark(s)}− ${s.slice(0, 300)}`);
    for (const s of r.added.slice(0, opt.max)) console.log(`- 새로 + ${s.slice(0, 300)}`);
    if (r.edited.length > opt.max || r.removed.length > opt.max || r.added.length > opt.max) console.log('- … (--max로 더 보기)');
    console.log('');
  }
  for (const r of changed.filter((c) => !c.edited.length)) {
    const s = r.removed.find(cited[r.slug]) || r.removed[0];
    console.log(`- 사라짐만: ${rel(r.file)} (${r.removed.length}, 인용 ${r.cited}) — ${s.slice(0, 120)}`);
  }
  for (const r of errors) console.log(`- 확인 불가: ${rel(r.file)} — ${r.note}`);
  if (manual.length) {
    const hosts = {};
    for (const j of manual) { const h = new URL(j.url).host; hosts[h] = (hosts[h] || 0) + 1; }
    console.log(`- 열지 않음(\`# 방법:\` 사본 ${manual.length}개, 글을 고칠 때 같은 방법으로 다시 받아 비교): ${Object.entries(hosts).sort((a, b) => b[1] - a[1]).map(([h, n]) => `${h} ${n}`).join(' · ')}`);
  }
  if (opt.json) fs.writeFileSync(opt.json, JSON.stringify(results, null, 1));
})();
