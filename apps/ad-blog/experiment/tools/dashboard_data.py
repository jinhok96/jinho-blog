"""운영 대시보드(claude.ai 아티팩트) 데이터 생성 (ToolProof 운영 실험용)

Search Console API·글 frontmatter·clusters.md·내부 링크·README 목표 지표·traffic-playbook·log.md를 읽어 대시보드 DB 문서를 JSON 파일로 만든다.
업로드는 세션에서 `ArtifactData` 도구로 한다 (README "운영 대시보드" 절차).

실행: /tmp/gsc/bin/python -I apps/ad-blog/experiment/tools/dashboard_data.py [--out /tmp/dashboard] [--no-inspect] [--versions '{"summary": 3, ...}'] [--prev posts.json]
출력: {out}/stats/{doc_id}.json + {out}/history/*.json + {out}/writes.json (ArtifactData batch의 writes 값 그대로)
      + {out}/data.js (비로그인 열람용 스냅숏, 아티팩트 파일 `data.js`로 발행)
      + 저장소 `experiment/dashboard/first-seen.json` 갱신 (글별 첫 관측값, 세션이 커밋)

첫 관측값(indexedAt·firstCrawlAt·firstImpressionAt·firstSeenLinkAt, 2026-11-07부터 발견 경로 discoveredAt·discoveredVia·
feedSeenAt·sitemapSeenAt·crawledAt)은 2026-11-04부터 저장소 파일
`experiment/dashboard/first-seen.json`에서 읽고 같은 파일에 다시 씀. 그 전에는 이전 회차 `posts` DB 문서를
`ArtifactData list`의 `out_dir`로 저장해 `--prev`로 넘겼으나, 세션 79부터 DB 문서를 파일로 저장하는 것이
거부돼(다른 사람이 썼을 수 있는 문서) DB를 파일로 받지 않아도 돌게 바꿈. `--prev`는 선택(주면 두 값 중 이른 값).
버전도 `--versions`를 빼면 `experiment/dashboard/versions.json`(지난 batch 결과의 문서 버전)을 씀

`stats`는 화면이 읽는 최신 값이라 회차마다 바뀌고, 같은 내용을 `history` 컬렉션에 회차별 새 문서
(`{summary.updatedAt}_{doc_id}` = {runAt, doc, data})로 함께 남긴다. history는 만들기만 하고 고치거나 지우지 않는다.

`stats` 컬렉션 하나에 문서 몇 개만 둔다 (세션마다 버전을 옮겨 적는 수를 줄이려고). 기존 문서를 덮어쓰려면
마지막 batch 결과의 버전(`experiment/dashboard/versions.json`, 또는 `--versions`)을 쓴다 (없는 문서는 새로 만듦).
- summary: 갱신 시각·28일 합계·userTodos(user-todos.md '할 일' 표 → 화면 맨 위 '내가 할 일', [{kind, task, how, since, session}],
           task·how = [{text} | {text, url}] 조각 목록, 2026-11-08 회차부터)·사이트맵 상태(sitemap = /sitemap.xml, 11-04까지 회차는 rss.xml 값.
           sitemaps = 제출한 사이트맵·피드 전부 {path, type, lastSubmitted, lastDownloaded, isPending, errors, warnings, submitted},
           2026-11-05 회차부터)·linkAudit(link_audit.py 문제 항목별 건수, 문제 있는 항목만)
           ·goals(README 목표 지표 표 + 현재 값·진행률)
           ·adsense(README AdSense 재신청 조건 3개: operatingDays·indexRate·weeks(월~일 주별 클릭·노출, complete = 확정 주)
                    ·clickStreak(확정 주 기준 직전 주보다 클릭이 늘어난 연속 주 수)·met·allMet. 2026-11-03 회차부터)
           ·crawl(URL 검사 회차만: latest = 색인된 페이지 중 가장 최근 크롤링, listPages = 홈·카테고리 첫 페이지별 lastCrawlTime,
                  unindexed = 색인 안 된 글 수, unindexedSeen = 그중 Google이 본 링크가 있는 글 수,
                  inFeed·unindexedInFeed = URL 검사 sitemap에 rss.xml이 있는 글 수 전체·그중 색인 안 된 글 (2026-11-05 회차부터, V7))
- daily-YYYY-MM: {rows: [{date, clicks, impressions, ctr, position, state}]} (state = final 확정 | fresh 미확정)
- posts: {rows: [{slug, title, category, createdAt, updatedAt?, images, words, tags, cluster, inbound, newsType, verifyType, verifyTypeSince, keyword,
                  28일 지표, queries, daily, sources, firstDays, weeks, move, index, indexedAt, firstCrawlAt, firstImpressionAt,
                  discoveredAt, discoveredVia, feedSeenAt, sitemapSeenAt, crawledAt}],
         otherPages: [{path, 28일 지표, queries, daily, sources}], discoverySince}
         (cluster = clusters.md의 {id, name, priority, role} 또는 null(미지정), inbound = 이 글로 링크하는 글 slug,
          newsType = 발행 때 정한 뉴스 칼럼 유형 '화제' | '영향' 또는 null(칼럼 아님) — tests/{slug}/factcheck.md에서 읽음,
                     상시 글로 전환해도 유지 (가설 H5 판정용, 2026-11-05 회차부터),
          verifyType = 검증 유형 '검증형' | '일부' | '조사형' 또는 null(사실 확인표에 줄 없음),
          verifyTypeSince = 발행 뒤 그 유형이 된 날짜 'YYYY-MM-DD' 또는 null(발행 때부터) — 둘 다 tests/{slug}/factcheck.md에서 읽음
                     (가설 H3 판정용, 2026-11-06 회차부터),
          keyword = 주 검색어 {query, trend, class, measuredAt} 또는 null(사실 확인표에 줄 없음): query = tests/{slug}/factcheck.md의
                    '주 검색어 (가설 H6)' 줄, trend = dashboard/keyword-trends.json의 Google Trends 상대량(미국 최근 3개월 평균,
                    기준 `remove background` 최고점 = 100, keyword_trends.py), class = '롱테일'(trend < 5) | '상위' | null(미측정)
                    (가설 H6 판정용, 2026-11-06 세션 85 회차부터),
          weeks = 발행 1주부터 주별 웹 노출·노출 가중 평균 순위 [{imp, pos}] (7일을 다 채운 주만, 최대 12주, 가설 H3, 2026-11-06 회차부터),
          28일 지표 = 웹 검색, queries = 검색어 상위 10, daily = 날짜별 노출·클릭·순위(최근 28일),
          sources = 검색 유형별 28일 노출·클릭(노출 있는 유형만),
          views·visits = Cloudflare Web Analytics 28일 조회수·방문 (CF 환경변수가 있을 때만, daily 각 날짜에도 views·visits,
          조회수만 있고 검색 노출이 없는 날은 노출 0으로 추가. 날짜는 UTC),
          engagement = GA4 28일 {views, users, engagementSeconds, scrolls} (GA4를 읽은 회차만, 조회 없으면 0. 한국 날짜, 2026-11-05 회차부터),
          firstDays = 발행일부터 날짜별 누적 노출(최대 D+28),
          move = 최근 7일 vs 직전 7일 순위 {pos, prevPos, imp, prevImp, delta} 또는 null(최근 7일 노출 없음),
          색인 시점 3가지 (Search Console은 색인된 날짜를 주지 않아 회차마다 처음 본 값을 고정, 한번 정하면 바꾸지 않음):
          indexedAt = URL 검사가 처음 PASS인 회차 시각, firstCrawlAt = 그때의 lastCrawl(마지막 크롤링은 이후 바뀌므로 첫 값),
          firstImpressionAt = 웹 검색 노출이 처음 생긴 날짜(Search Console 날짜, 태평양 시간).
          앞의 두 값은 first-seen.json(또는 --prev)에서 이어받음. 2026-10-24 이전 색인분은 log.md URL 검사 기록으로 날짜만 소급),
          index = URL 검사 {verdict, coverage, lastCrawl, crawledAs, fetch, canonicalOk, sitemaps, referring}
                  (sitemaps = Google이 이 글을 확인한 제출 사이트맵·피드 경로 ['/rss.xml', '/sitemap.xml'],
                   referring = Google이 아는 이 글을 링크하는 페이지 경로. 둘 다 2026-11-05 회차부터 → V7 판정에 회차별 history로 씀),
          seenLinks = (색인 안 된 글만) Google이 마지막으로 크롤링한 판에서 이 글로 가던 링크 [{page, kind, crawl}] (link_seen.py),
          firstSeenLinkAt = 그 링크를 Google이 처음 본 크롤링 시각 (first-seen.json에서 이어받아 고정, 색인 뒤에도 유지 → 노하우 9 판정)
          (2026-10-26 회차부터. 그 전 회차 history에는 없음),
          발견 경로 첫 관측값 (V7·노하우 9 판정용, 2026-11-07 세션 88 회차부터. first-seen.json에서 이어받아 고정, discovery_fields):
          discoveredAt = URL 검사가 처음 'URL is unknown'이 아닌 회차 시각(그보다 이른 크롤링이 있으면 그 시각),
          discoveredVia = 그 회차의 sitemap 칸 (['/rss.xml'] 등, [] = 사이트맵·피드 없이, null = 추적 전 색인 글·소급 근거 없음),
          feedSeenAt·sitemapSeenAt = sitemap 칸에 /rss.xml·/sitemap.xml이 처음 보인 회차 시각,
          crawledAt = 처음 본 크롤링 시각 (색인 여부와 무관).
          posts 문서의 discoverySince = 이 값들을 회차마다 기록하기 시작한 시각 — 이보다 이른 값은 '그때 이미'(상한, log.md 기록으로 소급)
- traffic: (Cloudflare 환경변수가 있을 때만) 사이트 전체 실제 조회수 {range, views, visits, daily: [{date, views, visits}](UTC 날짜, 빠진 날 0),
           referers: 유입 사이트별 28일 조회수·방문 상위 10 (자기 사이트·직접 방문은 'direct')}
- engagement: (GA4를 읽은 회차만, 2026-11-05 회차부터) 사이트 전체 참여 지표 {range, propertyId, views, users, engagementSeconds,
              sessions, engagedSessions, scrolls, daily: [{date, views, users, engagementSeconds, scrolls}](한국 날짜, 빠진 날 0)}.
              engagementSeconds = 페이지가 화면 앞에 있던 시간 합(초), scrolls = 90% 스크롤 이벤트 수 (ga_analytics.py).
              유럽 동의 거부 방문은 빠질 수 있어 전체 조회수는 traffic(Cloudflare) 기준
- 실제 독자만 (2026-11-10 회차부터): GA4 값(engagement·sources·audience·글별 engagement)은 운영자(한국)·헤드리스(화면 800x600) 방문을,
  Cloudflare 값(traffic·글별 views·sources.cf·vitals)은 봇(bot=1)·운영자(KR) 방문을 빼고 셈. 뺀 수는 audience.excluded·vitals.excluded(=traffic.excluded).
  Cloudflare Web Analytics는 표본 수집이라 값은 표본 간격(traffic.sampleInterval, 10)을 곱한 추정치
- audience: (GA4를 읽은 회차만) 방문자·행동 {range, timezone, excluded: {operator, bot: {sessions, views}}, totals(activeUsers·newUsers·sessions·engagedSessions·
            engagementRate·bounceRate·averageSessionDuration·sessionsPerUser·viewsPerSession·engagementSeconds·views·scrolledUsers·eventsPerSession),
            newVsReturning, devices·countries(상위 10)·os(상위 8) [{key, sessions, engagedSessions, engagementSeconds, views}], hours(0~23, 한국 시간)·weekdays(0=일),
            landing: 첫 페이지 상위 20 {page, sessions, engagedSessions, engagementSeconds, views, bounceRate}, scrollDepth: [{percent 25·50·75·90, events, users}],
            internal: 내부 이동 상위 20 {from, to, views}(pageReferrer가 내 사이트), outbound: 외부 링크 클릭 상위 20 {domain, url, page, clicks},
            firstChannels: 첫 유입 채널별 신규 사용자, ads: AdSense 지표 {linked, total, pages, formats}(GA4에 AdSense를 연결해야 채워짐)}
- vitals: (Cloudflare를 읽은 회차만) Core Web Vitals·방문 환경 {range, sampleInterval, excluded, site·devices·paths(상위 30): 지표별 {p75(ms, CLS는 원값), good, ni, poor, total},
          elements: LCP·CLS·INP 원인 요소 상위 5, performance: p75(ms) pageLoad·response·fcp·dns·connection,
          countries·devices_views·browsers·os·navigation(navigate 전체 로드·back_forward·reload 등) [{key, views, visits}], hours(0~23, UTC)}
- 글별 engagement.depth: percent_scrolled 25·50·75·90 이벤트 수 (25·50·75는 사이트 이벤트 2026-11-10 배포 뒤부터, 90은 향상된 측정). scrolls는 90% 도달 수
- sources: (GA4나 Cloudflare를 읽은 회차만, 2026-11-10 회차부터) 유입 경로 {gscClicks(Search Console 28일 Google 검색 클릭),
           ga: {range, firstDate, sessions, channels: {채널 키: {sessions, views, engagedSessions, engagementSeconds}},
                sources: [{source, medium, channel, sessions, views, engagedSessions}] 상위 30, landing: [{channel, page, sessions}] 직접 제외 상위 30,
                daily: [{date, channels: {채널 키: sessions}}]} (한국 날짜),
           cf: {range, hosts: [{key(리퍼러 호스트, 자기 사이트·없음은 direct), views, visits, channel}] 상위 50} (UTC 날짜)}.
           채널 키 = ga_analytics.CHANNELS (google·bing·search·ai·pinterest·social·referral·direct). ChatGPT는 utm_source만 붙여
           Cloudflare에서는 direct로 잡히므로 채널 판단은 GA4 기준
- breakdown: 28일 기기별·국가별(상위 10)·검색 유형별(웹·이미지·동영상·뉴스·Discover) 지표, 사이트 검색어 상위 20,
             movers(최근 7일 vs 직전 7일 검색어 순위: up 오른·down 내린·new 처음 노출, 각 상위 10),
             queryTotal·positionBuckets(공개된 검색어 전체의 28일 평균 순위 구간별 검색어 수·노출·클릭 [{label, queries, impressions, clicks}],
             1~3위·4~10위·11~20위·21~50위·51위 이하, 2026-11-10 회차부터)
- experiments: {rows: traffic-playbook 검증 기록 표}
- knowhow: {rows: traffic-playbook 노하우 상태 표}
- sessions: {rows: log.md 세션 제목 (date, title, order)}
"""

import argparse
import datetime as dt
import hashlib
import json
import pathlib
import posixpath
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from gsc_report import (  # noqa: E402
    API, POSTS_DIR, SITE_ORIGIN, adsense_status, call, index_refs, load_token, main_sitemap, search_analytics, site_path, weekly_clicks,
)
import cf_analytics  # noqa: E402
import ga_analytics  # noqa: E402
import link_seen  # noqa: E402
import keyword_trends  # noqa: E402
from link_audit import CLUSTERS_FILE, ROLES, SECTIONS, audit, parse_clusters, parse_post  # noqa: E402

EXPERIMENT = pathlib.Path(__file__).resolve().parents[1]
FIRST_SEEN_FILE = EXPERIMENT / 'dashboard' / 'first-seen.json'  # 글별 첫 관측값 (세션이 커밋, 2026-11-04)
VERSIONS_FILE = EXPERIMENT / 'dashboard' / 'versions.json'  # 마지막 batch 결과의 stats 문서 버전 (세션이 batch 뒤 고침)
FIRST_SEEN_KEYS = ('indexedAt', 'firstCrawlAt', 'firstImpressionAt', 'firstSeenLinkAt', 'discoveredAt', 'feedSeenAt', 'sitemapSeenAt', 'crawledAt')
DISCOVERY_KEYS = ('discoveredAt', 'discoveredVia', 'feedSeenAt', 'sitemapSeenAt', 'crawledAt')  # 발견 경로 첫 관측값 (2026-11-07 세션 88)
UNKNOWN_COVERAGE = 'URL is unknown to Google'  # URL 검사 coverageState: Google이 이 URL을 모름 (발견 전)
LAUNCH = dt.date(2026, 10, 10)  # 도메인 연결 전날부터 집계
SEARCH_TYPES = ('web', 'image', 'video', 'news', 'discover', 'googleNews')
BRAND = re.compile(r'tool\s*-?\s*proof', re.I)  # 브랜드 검색어 (목표 지표 "비브랜드 검색어"에서 제외)
# README 목표 지표 표의 지표 이름 → 현재 값 키. 표에 없는 키워드의 행은 현재 값 없이 목표만 표시
GOAL_KEYS = (('색인율', 'indexRate'), ('28일 노출', 'impressions'), ('10위 안', 'top10Queries'), ('허브', 'hubClusters'), ('받는 링크', 'weakInbound'))
RATIO_GOALS = {'indexRate', 'hubClusters'}  # 0~1 비율로 비교 ("17/32 (53%)"·"2/4"·"전부")
LOWER_BETTER = {'weakInbound'}
FIRST_DAYS = 28  # 경과일별 누적 노출: 발행일(D+0)부터 D+28까지
WEEKS = 12  # 주별 순위: 발행 1주부터 12주까지 (가설 H3은 8주로 판정, 노출 부족 보류 때 다시 보려고 4주 여유)
MOVE_MIN_IMP = 2  # 순위 변화: 두 기간 모두 노출이 이만큼 있어야 비교 (노출 1회짜리 순위는 크게 흔들림)
MOVE_MIN_DELTA = 1.0  # 이보다 작게 움직인 검색어는 목록에서 뺌
# 검색어 순위 구간 (대시보드 '검색어' 패널, 2026-11-10): (표시 이름, 최소 순위, 최대 순위). 순위 = 28일 평균 순위
POSITION_BUCKETS = (('1~3위', 1, 3), ('4~10위', 3, 10), ('11~20위', 10, 20), ('21~50위', 20, 50), ('51위 이하', 50, None))


def position_buckets(queries: list[dict]) -> list[dict]:
    """검색어 목록(노출 있는 검색어, metrics 형식) → 순위 구간별 검색어 수·노출·클릭.
    구간은 (최소, 최대] (첫 구간만 1 이상 3 이하). 평균 순위 3.4는 4~10위, 10.0은 4~10위"""
    out = []
    for label, lo, hi in POSITION_BUCKETS:
        rows = [q for q in queries if q['position'] is not None and (q['position'] >= lo if lo == 1 else q['position'] > lo) and (hi is None or q['position'] <= hi)]
        out.append({'label': label, 'queries': len(rows), 'impressions': sum(q['impressions'] for q in rows), 'clicks': sum(q['clicks'] for q in rows)})
    return out


def metrics(row: dict | None) -> dict:
    row = row or {}
    return {
        'clicks': int(row.get('clicks', 0)),
        'impressions': int(row.get('impressions', 0)),
        'ctr': round(row.get('ctr', 0), 4),
        'position': round(row.get('position', 0), 1) if row.get('impressions') else None,
    }


def frontmatter(path: pathlib.Path) -> dict:
    text = path.read_text(encoding='utf-8')
    head = text.split('---', 2)[1]
    fm = {}
    for key in ('title', 'category', 'createdAt', 'updatedAt'):
        m = re.search(rf'^{key}:\s*(.+)$', head, re.M)
        if m:
            fm[key] = m.group(1).strip().strip('\'"')
    fm['images'] = len(re.findall(r'!\[[^\]]*\]\(', text))
    fm['tags'] = re.findall(r'^\s+-\s+(.+)$', head.split('tags:', 1)[1], re.M) if 'tags:' in head else []
    body = re.sub(r'!\[[^\]]*\]\([^)]*\)', '', text.split('---', 2)[2])
    fm['words'] = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’.-]*", body))
    return fm


NEWS_TYPES = ('화제', '영향')
NEWS_TYPE_BOLD = re.compile(r'\*\*(화제|영향)\*\*')
NEWS_TYPE_PLAIN = re.compile(r'유형[^\n]*?[:：|]\s*(화제|영향)(?!성)')


def news_type(slug: str, tests: pathlib.Path = EXPERIMENT / 'tests') -> str | None:
    """발행 때 정한 뉴스 칼럼 유형 '화제' | '영향' (README 가설 H5 판정용, 2026-11-05 세션 82).

    tests/{slug}/factcheck.md에서 '유형'이 들어간 첫 줄의 값 (writing-guide 뉴스 칼럼 사실 확인표 규칙).
    카테고리가 아니라 사실 확인표에서 읽으므로 콘텐츠 정리로 상시 글로 전환한 뒤에도 발행 때 유형이 남음. 없으면 None
    """
    path = tests / slug / 'factcheck.md'
    if not path.exists():
        return None
    lines = [line for line in path.read_text(encoding='utf-8').splitlines() if '유형' in line]
    for pattern in (NEWS_TYPE_BOLD, NEWS_TYPE_PLAIN):  # 굵게 쓴 값 우선 (`화제성 신호` 같은 낱말을 값으로 읽지 않게)
        for line in lines:
            if m := pattern.search(line):
                return m.group(1)
    return None


VERIFY_TYPES = ('검증형', '일부', '조사형')
VERIFY_TYPE_LINE = re.compile(r'검증 유형[^\n]*?\*\*(검증형|일부|조사형)\*\*')
VERIFY_SINCE = re.compile(r'(\d{4}-\d{2}-\d{2})부터')
FACT_FILES = ('factcheck.md', 'facts.md')  # 2026-10-14 전 일부 글은 facts.md


def verify_type(slug: str, tests: pathlib.Path = EXPERIMENT / 'tests') -> tuple[str | None, str | None]:
    """글의 검증 유형과 그 유형이 된 날짜 (README 가설 H3 판정용, 2026-11-06 세션 84).

    tests/{slug}/factcheck.md(옛 글은 facts.md)에서 '검증 유형'이 들어간 첫 줄의 굵은 값:
    '검증형'(핵심 답을 직접 실행·측정으로 얻음) | '일부'(핵심은 1차 출처 문서, 직접 실행은 일부) | '조사형'(문서 대조만).
    같은 줄에 'YYYY-MM-DD부터'가 있으면 발행 뒤 그날 이 유형이 됐다는 뜻 → 날짜, 없으면 None(발행 때부터). 줄이 없으면 (None, None)
    """
    for name in FACT_FILES:
        path = tests / slug / name
        if not path.exists():
            continue
        for line in path.read_text(encoding='utf-8').splitlines():
            if m := VERIFY_TYPE_LINE.search(line):
                since = VERIFY_SINCE.search(line[m.end():])
                return m.group(1), since.group(1) if since else None
    return None, None


def keyword_info(slug: str, trends: dict, tests: pathlib.Path = EXPERIMENT / 'tests') -> dict | None:
    """글의 주 검색어와 Trends 상대량·롱테일/상위 (README 가설 H6 판정용, 2026-11-06 세션 85).

    검색어는 사실 확인표 '주 검색어 (가설 H6)' 줄(없으면 None), 상대량은 dashboard/keyword-trends.json(keyword_trends.py가 측정).
    경계는 그 파일의 threshold(5): 미만 '롱테일', 이상 '상위'. 아직 측정하지 않은 검색어는 trend·class None
    """
    query = keyword_trends.primary_keyword(slug, tests)
    if not query:
        return None
    t = trends.get('keywords', {}).get(query)
    if not t:
        return {'query': query, 'trend': None, 'class': None, 'measuredAt': None}
    threshold = trends.get('threshold', keyword_trends.THRESHOLD)
    return {'query': query, 'trend': t['avg'], 'class': '롱테일' if t['avg'] < threshold else '상위', 'measuredAt': t.get('measuredAt')}


def cluster_map(clusters: list[dict]) -> dict[str, dict]:
    """slug → {id, name, priority, role} (clusters.md 클러스터 맵. 여러 곳에 있으면 link_audit처럼 첫 번째)"""
    out: dict[str, dict] = {}
    for c in clusters:
        for role in ROLES:
            for slug in c[role]:
                out.setdefault(slug, {'id': c['id'], 'name': c['name'], 'priority': c['priority'], 'role': role})
    return out


def first_days(created: str, by_date: dict[str, dict], last_day: dt.date) -> list[int]:
    """발행일부터 날짜별 누적 노출 [D+0, D+1, ...] (마지막 집계일까지, 최대 D+28).
    발행일은 createdAt의 UTC 날짜 (Search Console 날짜는 태평양 시간이라 하루 어긋날 수 있음)"""
    day0 = dt.date.fromisoformat(created[:10])
    out, total = [], 0
    for k in range(min(FIRST_DAYS, (last_day - day0).days) + 1):
        r = by_date.get(str(day0 + dt.timedelta(days=k)))
        total += int(r['impressions']) if r else 0
        out.append(total)
    return out


def weekly_positions(created: str, by_date: dict[str, dict], last_day: dt.date) -> list[dict]:
    """발행일부터 7일 단위 주별 웹 노출과 노출 가중 평균 순위 [{imp, pos}] (가설 H3: 1~4주 vs 5~8주 순위, 2026-11-06 세션 84).

    W주 = D+7(W-1) ~ D+7W-1 (발행일 = D+0, createdAt의 UTC 날짜). 마지막 집계일까지 7일을 다 채운 주만, 최대 WEEKS주.
    순위는 날짜별 페이지 평균 순위를 그날 노출로 가중 평균 (Search Console이 기간 평균 순위를 내는 방식), 노출 0인 주는 pos None
    """
    day0 = dt.date.fromisoformat(created[:10])
    out = []
    for w in range(WEEKS):
        if day0 + dt.timedelta(days=7 * w + 6) > last_day:
            break
        imp, weighted = 0, 0.0
        for k in range(7):
            r = by_date.get(str(day0 + dt.timedelta(days=7 * w + k)))
            if r and r.get('impressions'):
                imp += int(r['impressions'])
                weighted += r['position'] * r['impressions']
        out.append({'imp': imp, 'pos': round(weighted / imp, 1) if imp else None})
    return out


def first_impression(by_date: dict[str, dict]) -> str | None:
    """노출이 처음 생긴 날짜 (YYYY-MM-DD)"""
    return min((d for d, r in by_date.items() if r.get('impressions')), default=None)


def load_prev(path: str | None, first_seen: pathlib.Path = FIRST_SEEN_FILE) -> dict[str, dict]:
    """글별 첫 관측값 {slug: {indexedAt, firstCrawlAt, firstImpressionAt, firstSeenLinkAt}}.

    저장소 first-seen.json을 읽고, --prev(이전 회차 posts DB 문서 JSON)가 있으면 합침. 둘 다 값이 있으면 이른 값
    (모두 '처음 본' 시각이라 이른 쪽이 맞음. 날짜만 있는 값과 시각까지 있는 값도 ISO 문자열로 비교됨)
    """
    merged: dict[str, dict] = {}
    sources = []
    if first_seen.exists():
        sources.append(json.loads(first_seen.read_text(encoding='utf-8')).get('posts', {}))
    if path:
        data = json.loads(pathlib.Path(path).read_text(encoding='utf-8'))
        sources.append({r['slug']: r for r in data.get('rows', []) if r.get('slug')})
    for rows in sources:
        for slug, row in rows.items():
            cell = merged.setdefault(slug, {})
            for key in FIRST_SEEN_KEYS:
                if row.get(key):
                    cell[key] = min(cell[key], row[key]) if cell.get(key) else row[key]
            # 첫 발견 경로(목록)는 고른 discoveredAt과 같은 출처의 값을 씀 (빈 목록 = 사이트맵·피드 없이 발견)
            if row.get('discoveredVia') is not None and 'discoveredVia' not in cell and row.get('discoveredAt') == cell.get('discoveredAt'):
                cell['discoveredVia'] = row['discoveredVia']
    return merged


def load_discovery_since(path: pathlib.Path = FIRST_SEEN_FILE) -> str | None:
    """발견 경로 첫 관측값을 회차마다 기록하기 시작한 시각 (first-seen.json `discoverySince`, 없으면 None = 이번 회차가 처음)"""
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding='utf-8')).get('discoverySince')


def save_first_seen(posts: list[dict], run_at: str, discovery_since: str, path: pathlib.Path = FIRST_SEEN_FILE) -> None:
    """이번 회차 글별 첫 관측값을 저장소 파일에 씀 (값이 있는 키만, 지금 있는 글만. discoveredVia는 빈 목록도 남김)"""
    def cell(p: dict) -> dict:
        row = {k: p[k] for k in FIRST_SEEN_KEYS if p.get(k)}
        if p.get('discoveredVia') is not None:
            row['discoveredVia'] = p['discoveredVia']
        return row

    rows = {p['slug']: cell(p) for p in sorted(posts, key=lambda p: p['slug'])}
    doc = {'updatedAt': run_at, 'discoverySince': discovery_since, 'posts': rows}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')


def index_dates(prev: dict, index: dict | None, run_at: str, first_imp: str | None) -> dict:
    """색인 시점 3가지. 이전 값이 있으면 유지하고, 이번 회차에 처음 PASS면 지금 시각·lastCrawl로 정함"""
    indexed_at, first_crawl = prev.get('indexedAt'), prev.get('firstCrawlAt')
    if index and index.get('verdict') == 'PASS':
        indexed_at = indexed_at or run_at
        first_crawl = first_crawl or index.get('lastCrawl')
    imps = [d for d in (first_imp, prev.get('firstImpressionAt')) if d]
    return {'indexedAt': indexed_at, 'firstCrawlAt': first_crawl, 'firstImpressionAt': min(imps) if imps else None}


def discovery_fields(prev: dict, index: dict | None, run_at: str, first_crawl: str | None) -> dict:
    """발견 경로 첫 관측값 (V7·노하우 9 판정용, 2026-11-07 세션 88 회차부터). 한번 정하면 바꾸지 않음.

    URL 검사는 회차마다 같은 글이 Discovered ↔ URL is unknown으로 흔들리므로(세션 81~87) 처음 본 값만 고정하고 되돌리지 않음.
    discoveredAt = URL 검사가 처음 'URL is unknown to Google'이 아닌 상태(Discovered·Crawled·색인)로 나온 회차 시각.
                   그보다 이른 크롤링 기록(crawledAt)이 있으면 그 시각 (크롤링됐다면 그 전에 발견된 것)
    discoveredVia = 그 회차의 URL 검사 sitemap 칸 (['/rss.xml']·['/sitemap.xml']·둘 다·[] = 사이트맵·피드 없이).
                    추적 전에 이미 색인된 글(indexedAt이 이전 회차 값)은 지금 칸이 발견 경로가 아니라 null
    feedSeenAt·sitemapSeenAt = sitemap 칸에 /rss.xml·/sitemap.xml이 처음 보인 회차 시각
    crawledAt = 처음 본 크롤링 시각 (색인 여부와 무관, 본 값 중 가장 이른 lastCrawl. 색인된 글은 firstCrawlAt과 같거나 이름)
    first-seen.json `discoverySince`보다 이른 값은 '그 시각에는 이미 그랬음'(상한)이고, 그 뒤 값은 회차 간격(약 6시간) 안에서 정확
    """
    out = {k: prev.get(k) for k in DISCOVERY_KEYS}
    crawls = [c for c in (out['crawledAt'], first_crawl, (index or {}).get('lastCrawl')) if c]
    out['crawledAt'] = min(crawls) if crawls else None
    if not index or not index.get('coverage'):
        return out
    sitemaps = index.get('sitemaps') or []
    if not out['discoveredAt'] and index['coverage'] != UNKNOWN_COVERAGE:
        out['discoveredAt'] = min(run_at, out['crawledAt']) if out['crawledAt'] else run_at
        out['discoveredVia'] = None if prev.get('indexedAt') else sitemaps
    if '/rss.xml' in sitemaps and not out['feedSeenAt']:
        out['feedSeenAt'] = run_at
    if '/sitemap.xml' in sitemaps and not out['sitemapSeenAt']:
        out['sitemapSeenAt'] = run_at
    return out


def seen_link_fields(token: str, site: str, posts: list[dict], crawled: dict[str, dt.datetime], prev: dict[str, dict]) -> dict:
    """색인 안 된 글에 Google이 본 링크(seenLinks)와 처음 본 시각(firstSeenLinkAt)을 붙이고 summary.crawl을 돌려줌 (노하우 9 판정용).

    seenLinks = Google이 마지막으로 크롤링한 판(홈·카테고리 첫 페이지·색인된 글)에서 그 글로 가던 링크 [{page, kind, crawl}].
    firstSeenLinkAt = 그 링크들의 크롤링 시각 중 가장 이른 값. 페이지가 다시 크롤링되면 crawl 값이 늦어지므로
    처음 정한 값을 이전 회차(--prev)에서 이어받고 바꾸지 않음 (색인된 뒤에도 유지 → indexedAt과 비교)
    """
    pages = {}
    for page in link_seen.list_pages():
        res = call('POST', f'{API}/v1/urlInspection/index:inspect', token, {'inspectionUrl': SITE_ORIGIN + page, 'siteUrl': site})
        idx = res.get('inspectionResult', {}).get('indexStatusResult', {})
        pages[page] = idx.get('lastCrawlTime')
        if when := link_seen.crawl_time(idx):
            crawled[page] = when
    unindexed = {p['slug'] for p in posts if p.get('index', {}).get('verdict') != 'PASS'}
    in_feed = {p['slug'] for p in posts if '/rss.xml' in p.get('index', {}).get('sitemaps', [])}
    try:
        seen = link_seen.seen_links(crawled, unindexed)
    except Exception as error:  # noqa: BLE001 - git 이력이 없으면(origin/main 미fetch) 이 값만 빼고 갱신
        print(f'Google이 본 링크를 계산하지 못함 (seenLinks 없이 진행): {error}', file=sys.stderr)
        seen = None
    for p in posts:
        first = prev.get(p['slug'], {}).get('firstSeenLinkAt')
        if seen is not None and p['slug'] in unindexed:
            p['seenLinks'] = seen[p['slug']]
            first = first or min((s['crawl'] for s in p['seenLinks']), default=None)
        p['firstSeenLinkAt'] = first
    latest = max(crawled.values(), default=None)
    return {
        'latest': latest.strftime('%Y-%m-%dT%H:%M:%SZ') if latest else None,
        'listPages': pages,
        'unindexed': len(unindexed),
        'unindexedSeen': None if seen is None else sum(1 for s in seen.values() if s),
        'inFeed': len(in_feed),  # URL 검사 sitemap에 rss.xml이 있는 글 (Google이 피드에서 본 글, 2026-11-05 회차부터)
        'unindexedInFeed': len(in_feed & unindexed),
    }


def position_move(now: dict | None, before: dict | None) -> dict | None:
    """두 기간 순위 비교 {pos, prevPos, imp, prevImp, delta}. delta = 직전 순위 - 최근 순위 (양수면 오름).
    한쪽 노출이 MOVE_MIN_IMP 미만이면 delta는 None"""
    if not now:
        return None
    move = {
        'pos': round(now['position'], 1), 'imp': int(now['impressions']),
        'prevPos': round(before['position'], 1) if before else None, 'prevImp': int(before['impressions']) if before else 0,
    }
    ok = before and move['imp'] >= MOVE_MIN_IMP and move['prevImp'] >= MOVE_MIN_IMP
    move['delta'] = round(before['position'] - now['position'], 1) if ok else None
    return move


def goal_number(text: str, ratio: bool) -> float | None:
    """목표 표 칸 → 숫자. 비율 지표는 0~1 ("80% 이상" 0.8, "17/32 (53%)" 0.53, "2/4" 0.5, "전부" 1)"""
    if ratio and '전부' in text:
        return 1.0
    if ratio and (m := re.search(r'(\d+(?:\.\d+)?)\s*%', text)):
        return float(m[1]) / 100
    if ratio and (m := re.search(r'(\d+)\s*/\s*(\d+)', text)):
        return int(m[1]) / int(m[2]) if int(m[2]) else None
    m = re.search(r'\d[\d,]*', text)
    return float(m[0].replace(',', '')) if m else None


def goals(current: dict[str, tuple[float, str] | None]) -> dict | None:
    """README `### 목표 지표` 표 → {baseDate, due, rows: [{label, baseText, targetText, check, current, currentText,
    progress, met, lowerBetter}]}. current = {키: (비교 값, 표시 문자열)}. 진행률은 기준일 값 → 목표 사이 위치 (0~1)"""
    text = (EXPERIMENT / 'README.md').read_text(encoding='utf-8')
    if '### 목표 지표' not in text:
        return None
    block = text.split('### 목표 지표', 1)[1].split('\n## ', 1)[0]
    year = re.match(r'\s*\((\d{4})-', block)
    head = re.search(r'^\|\s*지표\s*\|\s*현재 \((\d{2}-\d{2})\)\s*\|\s*목표 \((\d{2}-\d{2})\)', block, re.M)
    if not year or not head:
        return None
    rows = []
    for line in block.splitlines():
        if not line.lstrip().startswith('|'):  # 표 설명 문단 안의 `|`(열 형식 안내)를 행으로 읽지 않음
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) != 4 or cells[0] == '지표' or re.fullmatch(r':?-{3,}:?', cells[0]):
            continue
        label, base_text, target_text, check = cells
        key = next((k for word, k in GOAL_KEYS if word in label), None)
        ratio, lower = key in RATIO_GOALS, key in LOWER_BETTER
        base, target = goal_number(base_text, ratio), goal_number(target_text, ratio)
        value, value_text = current.get(key) or (None, None)
        progress = met = None
        if value is not None and target is not None:
            met = value <= target if lower else value >= target
            if met:
                progress = 1.0
            elif lower:
                progress = max(0.0, (base - value) / (base - target)) if base is not None and base > target else 0.0
            else:
                progress = max(0.0, value / target) if target else 1.0
            progress = round(progress, 3)
        rows.append({
            'label': label, 'baseText': base_text, 'targetText': target_text, 'check': check.replace('`', ''),
            'current': value, 'currentText': value_text, 'progress': progress, 'met': met, 'lowerBetter': lower,
        })
    return {'baseDate': f'{year[1]}-{head[1]}', 'due': f'{year[1]}-{head[2]}', 'rows': rows}


def knowhow() -> list[dict]:
    text = (EXPERIMENT / 'traffic-playbook.md').read_text(encoding='utf-8')
    block = text.split('## 노하우 상태', 1)[1].split('\n## ', 1)[0]
    rows = []
    for line in block.splitlines():
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) == 5 and cells[0].isdigit():
            rows.append({'num': int(cells[0]), 'title': cells[1], 'status': cells[2], 'record': cells[3], 'updated': cells[4]})
    return rows


def experiments() -> list[dict]:
    """traffic-playbook 검증 기록 표 (ID·노하우·대상 글·바꾼 내용·배포일·지표·판단 시점·판정·반영)."""
    text = (EXPERIMENT / 'traffic-playbook.md').read_text(encoding='utf-8')
    block = text.split('### 검증 기록', 1)[1].split('\n## ', 1)[0]
    keys = ['id', 'knowhow', 'target', 'change', 'deployed', 'metric', 'judgeAt', 'verdict', 'applied']
    rows = []
    for line in block.splitlines():
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) == 9 and re.fullmatch(r'V\d+', cells[0]):
            rows.append(dict(zip(keys, cells)))
    return rows


REPO_BLOB = 'https://github.com/jinhok96/jinho-blog/blob/main/'
USER_TODOS_FILE = EXPERIMENT / 'user-todos.md'


def md_segments(text: str) -> list[dict]:
    """표 칸의 마크다운 → [{text} | {text, url}] (굵게·백틱 기호는 떼고, 저장소 상대 링크는 GitHub 주소로)"""
    segments = []
    pos = 0
    for m in re.finditer(r'\[([^\]]+)\]\(([^)\s]+)\)', text):
        if m.start() > pos:
            segments.append({'text': text[pos:m.start()]})
        target = m.group(2)
        url = target if re.match(r'https?://', target) else REPO_BLOB + posixpath.normpath(f'apps/ad-blog/experiment/{target}')
        segments.append({'text': m.group(1), 'url': url})
        pos = m.end()
    if pos < len(text):
        segments.append({'text': text[pos:]})
    for s in segments:
        s['text'] = s['text'].replace('**', '').replace('`', '')
    return [s for s in segments if s['text']]


def user_todos(path: pathlib.Path = USER_TODOS_FILE) -> list[dict]:
    """user-todos.md '할 일' 표 (구분·할 일·방법·이유·올린 날·올린 세션) → 대시보드 맨 위 '내가 할 일' (2026-11-08 사용자 요청)"""
    if not path.exists():
        return []
    text = path.read_text(encoding='utf-8')
    if '\n## 할 일' not in text:
        return []
    block = text.split('\n## 할 일', 1)[1].split('\n## ', 1)[0]
    rows = []
    for line in block.splitlines():
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) != 5 or cells[0] in ('구분', '-') or set(cells[0]) <= {'-', ' ', ':'}:
            continue
        rows.append({'kind': cells[0], 'task': md_segments(cells[1]), 'how': md_segments(cells[2]), 'since': cells[3], 'session': cells[4]})
    return rows


def sessions() -> list[dict]:
    text = (EXPERIMENT / 'log.md').read_text(encoding='utf-8')
    rows = []
    for order, m in enumerate(reversed(list(re.finditer(r'^## (\d{4}-\d{2}-\d{2}) · (.+)$', text, re.M)))):
        title = m.group(2).strip()
        # 문서 ID는 날짜 + 제목 해시 (세션이 추가돼도 기존 ID가 바뀌지 않게)
        doc_id = f"{m.group(1)}-{hashlib.sha1(title.encode()).hexdigest()[:6]}"
        rows.append({'id': doc_id, 'date': m.group(1), 'title': title, 'order': order})
    return rows


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--site', default='sc-domain:tool-proof.com')
    ap.add_argument('--out', default='/tmp/dashboard')
    ap.add_argument('--no-inspect', action='store_true', help='URL 검사 생략 (하루 2,000회 할당량)')
    ap.add_argument('--prev', help='(선택) 이전 회차 posts DB 문서 JSON. 첫 관측값은 저장소 first-seen.json에서 읽음')
    ap.add_argument('--versions', help='기존 문서 버전 JSON (예: \'{"summary": 3, "posts": 3}\'). 빼면 experiment/dashboard/versions.json')
    args = ap.parse_args()
    prev_rows = load_prev(args.prev)
    run_at = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

    token = load_token()
    today = dt.date.today()
    start, end = str(LAUNCH), str(today)
    docs: dict[str, dict] = {}

    # 날짜별: 미확정 포함 값을 쓰고, 확정 데이터에 있는 날짜는 final로 표시. 달마다 문서 1개
    final_dates = {r['keys'][0] for r in search_analytics(token, args.site, start, end, ['date'], 1000, data_state='final')}
    site_days = search_analytics(token, args.site, start, end, ['date'], 1000)
    for r in site_days:
        d = r['keys'][0]
        docs.setdefault(f'daily-{d[:7]}', {'rows': []})['rows'].append({'date': d, **metrics(r), 'state': 'final' if d in final_dates else 'fresh'})
    # 마지막 집계일 (Search Console은 1~2일 늦게 채워져 오늘보다 이를 수 있음)
    last_day = max((dt.date.fromisoformat(r['keys'][0]) for r in site_days), default=today)

    # 글별: 최근 28일 지표 + 검색어 + 날짜별 추이 + 색인 상태
    since = str(today - dt.timedelta(days=28))
    by_page = {r['keys'][0]: r for r in search_analytics(token, args.site, since, end, ['page'], 1000)}
    queries: dict[str, list] = {}
    for r in search_analytics(token, args.site, since, end, ['page', 'query'], 5000):
        queries.setdefault(r['keys'][0], []).append({'query': r['keys'][1], **metrics(r)})
    # 페이지별 날짜 지표는 집계 시작일부터 받음: 상세 추이는 최근 28일만, 경과일별 누적 노출은 발행일부터
    page_dates: dict[str, dict[str, dict]] = {}
    for r in search_analytics(token, args.site, start, end, ['page', 'date'], 25000):
        page_dates.setdefault(r['keys'][0], {})[r['keys'][1]] = r
    page_daily = {
        url: [{'date': d, 'clicks': int(r['clicks']), 'impressions': int(r['impressions']), 'position': round(r['position'], 1)} for d, r in rows.items() if d >= since]
        for url, rows in page_dates.items()
    }
    # 실제 조회수 (Cloudflare Web Analytics, UTC 날짜): 환경변수가 있을 때만. 실패해도 나머지 갱신은 계속
    page_views: dict[str, dict[str, dict]] = {}
    if cf_analytics.available():
        try:
            page_views = {SITE_ORIGIN + path: days for path, days in cf_analytics.page_views(dt.date.fromisoformat(since), today).items()}
            docs['traffic'] = traffic_doc(page_views, dt.date.fromisoformat(since), today)
        except Exception as error:  # noqa: BLE001 - 조회수는 부가 지표라 대시보드 갱신을 막지 않음
            print(f'Cloudflare 조회수를 읽지 못함 (조회수 없이 진행): {error}', file=sys.stderr)
        # Core Web Vitals·방문 환경·제외 수·표본 간격 (2026-11-10 회차부터). 실패해도 나머지 갱신은 계속
        try:
            docs['vitals'] = cf_analytics.vitals_doc(dt.date.fromisoformat(since), today)
            if 'traffic' in docs:
                docs['traffic'].update(excluded=docs['vitals']['excluded'], sampleInterval=docs['vitals']['sampleInterval'])
        except Exception as error:  # noqa: BLE001
            print(f'Cloudflare Web Vitals를 읽지 못함: {error}', file=sys.stderr)
    # 참여 시간·90% 스크롤 (GA4, 속성 시간대 = 한국 날짜): 실패해도 나머지 갱신은 계속
    engagement: dict[str, dict] | None = None  # None = 이번 회차에 GA4를 읽지 못함 (글별 칸을 넣지 않음)
    ga_token: str | None = None  # 유입 경로(sources) 문서도 같은 토큰을 씀
    ga_since = dt.date.fromisoformat(since)
    if ga_analytics.available():
        try:
            ga_token = ga_analytics.load_token()
            engagement = {SITE_ORIGIN + path: v for path, v in ga_analytics.page_engagement(ga_token, ga_since, today).items()}
            docs['engagement'] = ga_analytics.site_doc(ga_token, ga_since, today)
        except Exception as error:  # noqa: BLE001 - 참여 시간은 부가 지표라 대시보드 갱신을 막지 않음
            engagement = None
            print(f'GA4 참여 시간을 읽지 못함 (참여 시간 없이 진행): {error}', file=sys.stderr)
        # 방문자·행동 (재방문·기기·국가·시간대·첫 페이지·스크롤 깊이·내부 이동·외부 클릭·광고, 2026-11-10 회차부터)
        if ga_token:
            try:
                docs['audience'] = ga_analytics.audience_doc(ga_token, ga_since, today)
            except Exception as error:  # noqa: BLE001
                print(f'GA4 방문자·행동을 읽지 못함: {error}', file=sys.stderr)
    for url, days in page_views.items():
        rows = {r['date']: r for r in page_daily.setdefault(url, [])}
        for d, v in days.items():
            if d < since:
                continue
            if d not in rows:
                rows[d] = {'date': d, 'clicks': 0, 'impressions': 0, 'position': None}
                page_daily[url].append(rows[d])
            rows[d].update(v)
    # 순위 변화: 마지막 집계일까지 최근 7일 vs 직전 7일 (기간 합산 = 노출 가중 평균 순위)
    recent = (last_day - dt.timedelta(days=6), last_day)
    prev = (recent[0] - dt.timedelta(days=7), recent[0] - dt.timedelta(days=1))

    def window(dims: list[str], w: tuple[dt.date, dt.date], limit: int = 1000) -> dict[str, dict]:
        return {r['keys'][0]: r for r in search_analytics(token, args.site, str(w[0]), str(w[1]), dims, limit)}

    page_now, page_prev = window(['page'], recent), window(['page'], prev)
    # 유입 경로: 검색 유형별 페이지 지표 (웹은 위 by_page 재사용)
    type_page = {'web': by_page}
    for t in SEARCH_TYPES[1:]:
        type_page[t] = {r['keys'][0]: r for r in search_analytics(token, args.site, since, end, ['page'], 1000, search_type=t)}

    def page_extra(url: str) -> dict:
        q = sorted(queries.get(url, []), key=lambda x: (-x['impressions'], -x['clicks']))[:10]
        sources = [{'key': t, 'clicks': int(rows[url]['clicks']), 'impressions': int(rows[url]['impressions'])} for t, rows in type_page.items() if rows.get(url, {}).get('impressions')]
        sources.sort(key=lambda x: (-x['impressions'], -x['clicks']))
        extra = {'queries': q, 'daily': sorted(page_daily.get(url, []), key=lambda x: x['date']), 'sources': sources}
        if page_views:  # 조회수를 읽은 회차만 (없으면 화면이 조회수 칸을 숨김)
            days = page_views.get(url, {}).values()
            extra.update(views=sum(v['views'] for v in days), visits=sum(v['visits'] for v in days))
        if engagement is not None:  # GA4를 읽은 회차만 (조회가 없는 글은 0)
            extra['engagement'] = engagement.get(url, ga_analytics.empty())
        return extra

    cluster_rows, error = parse_clusters(CLUSTERS_FILE)
    if error:
        print(f'클러스터 표를 읽지 못함: {error}', file=sys.stderr)
    clusters = cluster_map(cluster_rows)
    trends = keyword_trends.load()  # 글별 주 검색어 Trends 상대량 (가설 H6, 저장소 dashboard/keyword-trends.json)
    # 내부 링크: 글마다 받는 링크(링크하는 글 slug)와 link_audit.py 문제 목록
    linked = {path.stem: parse_post(path) for path in sorted(POSTS_DIR.glob('*.mdx'))}
    inbound = {slug: sorted(src for src, p in linked.items() if slug in p['links']) for slug in linked}
    problems = audit(linked, cluster_rows, lambda slug: f'`{slug}`')

    posts = []
    crawled: dict[str, dt.datetime] = {}  # 색인된 페이지 경로 → 마지막 크롤링 (Google이 본 링크 계산용)
    for path in sorted(POSTS_DIR.glob('*.mdx')):
        slug = path.stem
        url = f'{SITE_ORIGIN}/posts/{slug}'
        doc = {'slug': slug, **frontmatter(path), 'cluster': clusters.get(slug), 'inbound': inbound[slug], **metrics(by_page.get(url)), **page_extra(url)}
        doc['newsType'] = news_type(slug)
        if doc['newsType'] is None and doc.get('category') == 'news':
            print(f'뉴스 칼럼 유형(화제/영향)을 사실 확인표에서 찾지 못함: tests/{slug}/factcheck.md', file=sys.stderr)
        doc['verifyType'], doc['verifyTypeSince'] = verify_type(slug)
        if doc['verifyType'] is None:
            print(f'검증 유형(검증형/일부/조사형)을 사실 확인표에서 찾지 못함: tests/{slug}/factcheck.md', file=sys.stderr)
        doc['keyword'] = keyword_info(slug, trends)
        if doc['keyword'] is None:
            print(f'주 검색어 (가설 H6) 줄을 사실 확인표에서 찾지 못함: tests/{slug}/factcheck.md', file=sys.stderr)
        elif doc['keyword']['trend'] is None:
            print(f"주 검색어 Trends 값 없음: {doc['keyword']['query']} ({slug}) → keyword_trends.py 실행 후 커밋", file=sys.stderr)
        if doc.get('createdAt'):
            doc['firstDays'] = first_days(doc['createdAt'], page_dates.get(url, {}), last_day)
            doc['weeks'] = weekly_positions(doc['createdAt'], page_dates.get(url, {}), last_day)
        doc['move'] = position_move(page_now.get(url), page_prev.get(url))
        if not args.no_inspect:
            res = call('POST', f'{API}/v1/urlInspection/index:inspect', token, {'inspectionUrl': url, 'siteUrl': args.site})
            idx = res.get('inspectionResult', {}).get('indexStatusResult', {})
            google_canonical = idx.get('googleCanonical')
            doc['index'] = {
                'verdict': idx.get('verdict'), 'coverage': idx.get('coverageState'), 'lastCrawl': idx.get('lastCrawlTime'),
                'crawledAs': idx.get('crawledAs'), 'fetch': idx.get('pageFetchState'),
                'canonicalOk': None if not google_canonical else google_canonical == url,
                **index_refs(idx),  # sitemaps·referring: Google이 이 글을 본 사이트맵·피드와 링크 페이지 (2026-11-05 회차부터, V7 판정)
            }
            if when := link_seen.crawl_time(idx):
                crawled[f'/posts/{slug}'] = when
        doc.update(index_dates(prev_rows.get(slug, {}), doc.get('index'), run_at, first_impression(page_dates.get(url, {}))))
        doc.update(discovery_fields(prev_rows.get(slug, {}), doc.get('index'), run_at, doc.get('firstCrawlAt')))
        posts.append(doc)
    crawl = None if args.no_inspect else seen_link_fields(token, args.site, posts, crawled, prev_rows)
    if args.no_inspect:  # URL 검사를 건너뛰면 firstSeenLinkAt을 계산하지 않으므로 이전 값을 그대로 둠
        for p in posts:
            p['firstSeenLinkAt'] = prev_rows.get(p['slug'], {}).get('firstSeenLinkAt')
    # 발견 경로 첫 관측값을 처음 기록한 회차 (URL 검사를 한 회차부터. 이보다 이른 값은 상한, discovery_fields)
    discovery_since = load_discovery_since() or (None if args.no_inspect else run_at)
    save_first_seen(posts, run_at, discovery_since)
    # 글 외 페이지(홈·카테고리·목록 등): 글별 표 합계를 사이트 전체 KPI와 맞추기 위해 따로 표시
    post_urls = {f"{SITE_ORIGIN}/posts/{p['slug']}" for p in posts}
    other = [{'path': url.removeprefix(SITE_ORIGIN) or '/', **metrics(r), **page_extra(url)} for url, r in by_page.items() if url not in post_urls]
    other.sort(key=lambda o: (-o['clicks'], -o['impressions']))
    docs['posts'] = {'rows': posts, 'otherPages': other, 'discoverySince': discovery_since}

    # 기기·국가·검색 유형·사이트 검색어
    def dim(name: str, limit: int) -> list[dict]:
        rows = search_analytics(token, args.site, since, end, [name], limit)
        return sorted(({'key': r['keys'][0], **metrics(r)} for r in rows), key=lambda x: (-x['impressions'], -x['clicks']))[:limit]

    types = []
    for t in SEARCH_TYPES:
        rows = search_analytics(token, args.site, since, end, [], 1, search_type=t)
        types.append({'key': t, **metrics(rows[0] if rows else None)})
    site_queries = dim('query', 1000)  # 화면에는 상위 20개, 목표 지표(10위 안 검색어 수)는 전체로 셈

    # 검색어 순위 변화: 오른·내린 검색어(두 기간 모두 노출 MOVE_MIN_IMP 이상) + 최근 7일에 처음 노출된 검색어
    q_now, q_prev = window(['query'], recent), window(['query'], prev)
    top_page: dict[str, str] = {}  # 검색어 → 최근 7일 노출이 가장 많은 페이지 경로
    for r in sorted(search_analytics(token, args.site, str(recent[0]), str(recent[1]), ['query', 'page'], 5000), key=lambda r: -r['impressions']):
        top_page.setdefault(r['keys'][0], r['keys'][1].removeprefix(SITE_ORIGIN) or '/')
    moves = [{'key': q, 'page': top_page.get(q), **position_move(r, q_prev.get(q))} for q, r in q_now.items()]
    changed = [m for m in moves if m['delta'] is not None and abs(m['delta']) >= MOVE_MIN_DELTA]
    movers = {
        'recent': [str(d) for d in recent], 'prev': [str(d) for d in prev],
        'up': sorted((m for m in changed if m['delta'] > 0), key=lambda m: (-m['delta'], -m['imp']))[:10],
        'down': sorted((m for m in changed if m['delta'] < 0), key=lambda m: (m['delta'], -m['imp']))[:10],
        'new': sorted((m for m in moves if m['key'] not in q_prev), key=lambda m: (-m['imp'], m['pos']))[:10],
    }
    docs['breakdown'] = {
        'devices': dim('device', 5), 'countries': dim('country', 10), 'queries': site_queries[:20], 'searchTypes': types, 'movers': movers,
        # 순위 구간별 검색어 수 (공개된 검색어 전체, 2026-11-10 회차부터)
        'queryTotal': len(site_queries), 'positionBuckets': position_buckets(site_queries),
    }
    docs['experiments'] = {'rows': experiments()}
    docs['knowhow'] = {'rows': knowhow()}
    docs['sessions'] = {'rows': sessions()}

    total = search_analytics(token, args.site, since, end, [], 1)
    sitemaps = call('GET', f'{API}/webmasters/v3/sites/{site_path(args.site)}/sitemaps', token).get('sitemap', [])
    sm = main_sitemap(sitemaps)
    site = metrics(total[0] if total else None)

    # 목표 지표 현재 값 (README 표의 "확인" 방법과 같은 기준)
    indexed = sum(p['index']['verdict'] == 'PASS' for p in posts if 'index' in p)
    top10 = sum(1 for q in site_queries if q['position'] is not None and q['position'] <= 10 and not BRAND.search(q['key']))
    eligible = with_hub = 0  # 허브가 있거나 상시 글 3편 이상인 클러스터 (link_audit "허브 필요" 기준)
    for c in cluster_rows:
        hubs = [s for s in c['허브'] if s in inbound]
        if hubs or len([s for s in c['상시 글'] if s in inbound]) >= 3:
            eligible += 1
            with_hub += bool(hubs)
    weak = len(problems[SECTIONS[5]])  # 받는 링크 2개 미만
    current = {
        'indexRate': (indexed / len(posts), f'{indexed}/{len(posts)} ({round(indexed / len(posts) * 100)}%)') if posts and not args.no_inspect else None,
        'impressions': (site['impressions'], f"{site['impressions']:,}"),
        'top10Queries': (top10, f'{top10}개'),
        'hubClusters': (with_hub / eligible, f'{with_hub}/{eligible}') if eligible else None,
        'weakInbound': (weak, f'{weak}편'),
    }
    docs['summary'] = {
        'updatedAt': run_at,
        'range': {'start': since, 'end': end},
        **site,
        'sitemap': {'lastDownloaded': sm.get('lastDownloaded'), 'errors': int(sm.get('errors', 0)), 'warnings': int(sm.get('warnings', 0))},
        # 제출한 사이트맵·피드 전부 (2026-11-05 회차부터). 위 sitemap은 /sitemap.xml (11-04까지 회차는 API 첫 항목인 rss.xml 값: 10-19 피드 제출 뒤 경로순 첫 번째)
        'sitemaps': [{
            'path': s.get('path', '').removeprefix(SITE_ORIGIN), 'type': s.get('type'), 'lastSubmitted': s.get('lastSubmitted'),
            'lastDownloaded': s.get('lastDownloaded'), 'isPending': s.get('isPending', False),
            'errors': int(s.get('errors', 0)), 'warnings': int(s.get('warnings', 0)),
            'submitted': sum(int(c.get('submitted', 0)) for c in s.get('contents', [])),
        } for s in sitemaps],
        'linkAudit': {name: len(items) for name, items in problems.items() if items},
        'goals': goals(current),
        # AdSense 재신청 조건 (README 결정사항): 주간 클릭은 위 날짜별 행을 월~일로 묶어 확정 주만 판정 (2026-11-03 회차부터)
        'adsense': adsense_status(weekly_clicks(site_days, final_dates), None if args.no_inspect else indexed, len(posts)),
        # 사용자가 해야 할 일 (user-todos.md '할 일' 표, 2026-11-08 회차부터). 화면 맨 위 '내가 할 일'
        'userTodos': user_todos(),
    }
    if crawl:
        docs['summary']['crawl'] = crawl
    # 유입 경로: GA4 세션 소스 채널 + Cloudflare 리퍼러 호스트 + Search Console Google 검색 클릭 (2026-11-10 회차부터)
    if sources := sources_doc(ga_token, (ga_since, today), (dt.date.fromisoformat(since), today), site['clicks']):
        docs['sources'] = sources

    if args.versions:
        versions = json.loads(args.versions)
    else:
        versions = json.loads(VERSIONS_FILE.read_text(encoding='utf-8')) if VERSIONS_FILE.exists() else {}
    out = pathlib.Path(args.out) / 'stats'
    out.mkdir(parents=True, exist_ok=True)
    writes = []
    for doc_id, data in docs.items():
        f = out / f'{doc_id}.json'
        f.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
        w = {'op': 'set', 'collection': 'stats', 'doc_id': doc_id, 'file_path': str(f)}
        if doc_id in versions:
            w['if_version'] = int(versions[doc_id])
        writes.append(w)
    writes += history_writes(docs, pathlib.Path(args.out) / 'history')
    (out.parent / 'writes.json').write_text(json.dumps(writes, ensure_ascii=False), encoding='utf-8')
    # batch가 성공하면 문서마다 버전이 1씩 오름(새 문서는 1, 2026-11-04 확인) → 성공 뒤 이 파일을 versions.json으로 복사
    # 이번 회차에 쓰지 않은 문서(Cloudflare를 못 읽은 회차의 vitals 등)도 지난 버전을 그대로 남김
    # (2026-12-02 세션 108: 빠뜨리면 다음 회차가 그 문서를 새 문서로 보고 if_version 없이 보내 batch 전체가 거부됨)
    after = {k: int(v) for k, v in versions.items()}
    after.update({w['doc_id']: w.get('if_version', 0) + 1 for w in writes if w['collection'] == 'stats'})
    (out.parent / 'versions-after.json').write_text(json.dumps(after, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    # 비로그인 열람용 스냅숏 (아티팩트 DB는 로그인한 사람만 읽을 수 있음). 아티팩트 파일 data.js로 발행
    snapshot = json.dumps({'docs': docs}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    (out.parent / 'data.js').write_text(f'window.DASHBOARD_SNAPSHOT = {snapshot};\n', encoding='utf-8')
    new = [w['doc_id'] for w in writes if w['collection'] == 'stats' and 'if_version' not in w]
    recorded = sum(w['collection'] == 'history' for w in writes)
    print(f'stats {len(writes) - recorded}개 + history {recorded}개 → {out.parent}/writes.json' + (f' (새 stats 문서: {", ".join(new)})' if new else ''))
    print(f'첫 관측값 → {FIRST_SEEN_FILE} (커밋). batch가 성공하면 {out.parent}/versions-after.json을 {VERSIONS_FILE}로 복사 (batch 결과 버전과 같은지 확인, 커밋)')


def traffic_doc(page_views: dict[str, dict[str, dict]], since: dt.date, today: dt.date) -> dict:
    """사이트 전체 조회수 문서: 날짜별(빠진 날 0)·28일 합계·유입 사이트 상위 10 (유입 사이트 조회 실패는 빈 목록)"""
    by_date: dict[str, dict] = {}
    for days in page_views.values():
        for d, v in days.items():
            cell = by_date.setdefault(d, {'views': 0, 'visits': 0})
            cell['views'] += v['views']
            cell['visits'] += v['visits']
    daily = [{'date': str(since + dt.timedelta(days=i)), **by_date.get(str(since + dt.timedelta(days=i)), {'views': 0, 'visits': 0})} for i in range((today - since).days + 1)]
    try:
        refs = cf_analytics.referers(since, today)
    except Exception as error:  # noqa: BLE001
        print(f'Cloudflare 유입 사이트를 읽지 못함: {error}', file=sys.stderr)
        refs = []
    return {
        'range': {'start': str(since), 'end': str(today)},
        'views': sum(r['views'] for r in daily), 'visits': sum(r['visits'] for r in daily),
        'daily': daily, 'referers': refs,
    }


def sources_doc(ga_token: str | None, ga_range: tuple[dt.date, dt.date], cf_range: tuple[dt.date, dt.date], gsc_clicks: int) -> dict | None:
    """유입 경로 문서. GA4(세션 소스·매체 → 채널, utm까지 봄)와 Cloudflare(리퍼러 호스트, utm 못 봄)를 같은 채널 규칙으로 나눔.
    둘 다 읽지 못하면 None (문서를 만들지 않음). 실패는 대시보드 갱신을 막지 않음"""
    doc: dict = {'gscClicks': gsc_clicks}
    if ga_token:
        try:
            doc['ga'] = ga_analytics.traffic_sources(ga_token, *ga_range)
        except Exception as error:  # noqa: BLE001
            print(f'GA4 유입 경로를 읽지 못함: {error}', file=sys.stderr)
    if cf_analytics.available():
        try:
            hosts = cf_analytics.referers(*cf_range, limit=50)
            doc['cf'] = {
                'range': {'start': str(cf_range[0]), 'end': str(cf_range[1])},
                'hosts': [{**h, 'channel': ga_analytics.channel(h['key'], 'referral')} for h in hosts],
            }
        except Exception as error:  # noqa: BLE001
            print(f'Cloudflare 리퍼러를 읽지 못함: {error}', file=sys.stderr)
    return doc if ('ga' in doc or 'cf' in doc) else None


def history_writes(docs: dict[str, dict], out: pathlib.Path) -> list[dict]:
    """회차 기록: stats 문서마다 history 컬렉션에 `{갱신 시각}_{문서 ID}` 새 문서를 만드는 쓰기 목록.
    if_version 없이 만들므로 같은 ID가 이미 있으면 서버가 거부함 (기록은 덮어쓰거나 지우지 않음, 2026-10-23 사용자 결정)"""
    run_at = docs['summary']['updatedAt']
    out.mkdir(parents=True, exist_ok=True)
    writes = []
    for doc_id, data in docs.items():
        hid = f'{run_at}_{doc_id}'
        f = out / f"{hid.replace(':', '-')}.json"
        f.write_text(json.dumps({'runAt': run_at, 'doc': doc_id, 'data': data}, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
        writes.append({'op': 'set', 'collection': 'history', 'doc_id': hid, 'file_path': str(f)})
    return writes


if __name__ == '__main__':
    main()
