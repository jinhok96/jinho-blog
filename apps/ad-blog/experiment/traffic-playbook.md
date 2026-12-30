# 트래픽 노하우

대형 IT 블로그가 조회수를 모으는 방식을 분석해 ToolProof에 옮길 규칙으로 정리한 문서입니다. 글을 쓸 때마다 다른 블로그를 다시 찾아보지 않고 이 문서와 [writing-guide.md](writing-guide.md)를 따릅니다. 분석은 분기마다 다시 돌려 달라진 점만 고칩니다 ([재분석](#재분석)).

처음 노하우는 모두 외부 분석에서 나온 **가설**입니다. 우리 Search Console 데이터로 효과가 확인되면 **검증됨**으로 올리고, 효과가 없으면 고치거나 **기각**합니다 ([성과 검증](#성과-검증)). 외부 분석과 우리 데이터가 다르면 우리 데이터를 따릅니다.

## 노하우 상태

| #   | 노하우                                 | 상태 | 검증 기록 | 갱신일     |
| --- | -------------------------------------- | ---- | --------- | ---------- |
| 1   | 채널에 따라 제목을 다르게 쓴다         | 가설 | -         | 2026-10-22 |
| 2   | 직접 해 본 결과를 설명·첫 문단에서 내세운다 | 가설 | -         | 2026-10-22 |
| 3   | 상시 글·허브 글을 계속 갱신한다        | 가설 | -         | 2026-10-22 |
| 4   | 반복 수요를 일정표로 잡는다            | 가설 | -         | 2026-10-13 |
| 5   | 새 소식은 "그래서 내가 할 일"로 받는다 | 가설 | -         | 2026-10-22 |
| 6   | 모르던 기능·설정 모음                  | 가설 | -         | 2026-10-13 |
| 7   | 사용법 글은 짧고 이미지가 많다         | 가설 | -         | 2026-10-13 |
| 8   | 주 검색어는 가장 구체적인 롱테일로 잡는다 | 가설 | -         | 2026-10-22 |
| 9   | 클러스터 링크로 새 글을 빨리 발견시킨다 | 가설 | V7 차이 없음 · V9 색인 요청 효과 확인 안 됨 · V11 주제 통합 뒤 색인 변화 없음 | 2026-12-31 |

## 분석 방법 (2026-10-13)

| 자료              | 규모                                                                                                                                                    | 무엇을 봤나                                                                  |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| RSS 최근 글       | 12개 사이트 710편 (Tom's Guide, TechRadar, Windows Central, Laptop Mag, Lifehacker, PCWorld, Ars Technica, 9to5Google, 9to5Mac, PCMag, Engadget, Wired) | 글 유형 비율, 제목 특징 ([`tools/blog_patterns.py`](tools/blog_patterns.py)) |
| 본문 포함 피드    | 7개 사이트 333편                                                                                                                                        | 유형별 분량·소제목·이미지·표·링크·FAQ·요약 박스                              |
| PCMag How-To 피드 | 100편                                                                                                                                                   | 사용법 글만 모았을 때의 제목 방식                                            |
| 인기 글 목록      | Ars Most Read, The Verge Most Popular, 9to5 네트워크 Trending, How-To Geek 홈                                                                           | 실제로 많이 읽히는 글의 성격 (스냅숏)                                        |
| 댓글 수           | 9to5Google·9to5Mac 200편                                                                                                                                | 반응이 큰 글의 특징 (조회수 대리 지표)                                       |
| 상시 글 날짜      | Tom's Guide·TechRadar·PCMag·Zapier 대표 글                                                                                                              | 발행일과 수정일(JSON-LD)로 갱신 여부                                         |

한계: 본문까지 받을 수 있는 How-to 글은 8편뿐이라 How-to 구조 수치는 참고용입니다. 조회수 자체는 공개되지 않아 인기 목록·댓글·갱신 여부를 대리 지표로 씁니다. RSS는 최근 발행 글이라 뉴스·할인 비중이 높고, 유형 분류는 제목 정규식이라 오분류가 있습니다. How-To Geek·MakeUseOf·XDA는 컨테이너에서 접속이 막혀 WebFetch로 일부만 봤습니다.

## 노하우

### 1. 채널에 따라 제목을 다르게 쓴다

- **발견**: 오래 검색되는 사용법 글은 검색어 그대로의 짧은 제목입니다 (Tom's Guide `How to reset an iPhone`, 2021년 발행 후 수정 없이 유지). 새로 발행하는 글은 Discover·뉴스 피드에서 눈에 띄도록 독자의 상황을 말합니다. PCMag How-To 100편 중 `How to`로 시작하는 제목은 3%뿐이고, you/your 70%, 질문형 32%, 길이 중앙값 75자입니다 (예: `Your Internet Provider Is Secretly Tracking Everything You Do at Home. Here's How to Stop It`). 확인한 PCMag·Tom's Guide 글은 모두 `<title>`·`og:title`·H1이 같았습니다 (제목을 채널별로 따로 두지 않음)
- **적용**: 글마다 주 채널을 하나 정합니다
  - **검색형** (검색어가 분명한 How-to·Fix·비교, 상시 수요): 검색어 그대로, 60자 이내
  - **피드형** (출시·변경 직후 글, 측정 결과 자체가 흥미로운 글): 바뀐 사실이나 측정 결과를 한 문장으로 쓰고 75자까지 허용. 주 검색어는 앞 60자 안에 둠. 결과를 숨기는 제목은 쓰지 않음 (Google Discover 정책)
  - 두 채널 모두 제목은 주제만 씀. 콜론·대시 부제나 괄호 측정 규모 같은 꼬리표는 붙이지 않음 (2026-10-22 사용자 결정, [writing-guide.md](writing-guide.md#제목설명-클릭률))
  - 예: 검색형 `How to Transcribe Audio Offline for Free` / 피드형 `Parakeet Transcribes Audio About 5x Faster Than Whisper`

### 2. 직접 해 본 결과를 설명·첫 문단에서 내세운다

- **발견**: 뉴스·할인·반복형을 뺀 글 133편 중 18%가 제목에 test·tried, 28%가 1인칭입니다 (`We Tested Top VPNs on Starlink: How Much Speed Do You Actually Lose?` PCMag, `Best workstation laptops in 2025: 6 tested and reviewed` Laptop Mag). 체험형 글 본문은 중앙값 1,379단어, 이미지 16장
- **적용**: 측정 규모·결과는 제목이 아니라 설명(description)과 첫 문단에서 내세움. 제목에 `We Tested {N} …:`·`({N} Tools Tested)`를 붙이지 않음 (2026-10-22 사용자 결정). 1인칭 `I`와 "두 달 써 봤다" 같은 체험담은 쓰지 않음 (가상 체험 금지). 실제로 측정한 `we`만 씀. 그래프·실행 화면을 넉넉히 넣음

### 3. 돈 되는 상시 글은 계속 갱신하고 시점을 제목에 드러낸다

- **발견**: TechRadar `The best VPN service 2026`은 2023-08 발행 후 2026-10-07 수정, PCMag는 `The Best VPNs We've Tested (October 2026)`처럼 월까지 표기, Zapier 추천 글은 2018 발행 후 2026-04 갱신. 반면 단순 사용법 글(Tom's Guide 아이폰 초기화)은 2021년 이후 수정 기록이 없음. best 글 본문은 중앙값 5,736단어, h2 10·h3 12, 이미지 103장, 내부 링크 34개, FAQ 100%, 요약 박스 73%, 영상 67%
- **적용**
  - 같은 클러스터([clusters.md](clusters.md)) 상시 글이 3편 쌓이면 `Best Free {분야} Tools` 같은 **허브 글**을 만들어 개별 글로 모두 연결 (허브는 상위 검색어, 개별 글은 세부 검색어). 허브 작성·갱신은 개선 세션에서
  - 허브는 새 측정이 생길 때마다 갱신하고 `updatedAt`과 제목의 시점 표기(괄호 없이 `in 2026`)를 함께 바꿈. 단순 사용법 글은 메뉴·버전이 바뀔 때만 갱신
  - 분량 경쟁(5,000단어 이상)은 따라 하지 않음. 허브의 요약 표·평가 기준·도구별 섹션 구성만 따름

### 4. 예측 가능한 반복 수요를 일정표로 잡는다

- **발견**: Tom's Guide·TechRadar·PCMag 최근 글의 16%·8%·8%가 매일·매주 반복되는 검색(퍼즐 힌트, 이번 주 스트리밍 목록, 경기 시청 방법)을 노린 정기 글
- **적용**: IT 분야의 반복 일정을 backlog에 적어 두고, 발표 당일·다음 날 세션에서 우선 검토
  - Chrome 안정판: 약 2주 간격 (156: 10-20, 157: 11-03, 158: 11-17, 159: 12-08, 160: 2027-01-05). 일정은 `https://chromiumdash.appspot.com/fetch_milestone_schedule?offset=-1&n=5`로 확인
  - Windows: 월간 보안 업데이트 매월 둘째 화요일 10:00(태평양 시간), 선택적 미리 보기 넷째 주, 연간 기능 업데이트 하반기 ([Microsoft Learn](https://learn.microsoft.com/en-us/windows/deployment/update/release-cycle))
  - Microsoft Edge 안정판 (2026-11-07 추가, `turn-off-copilot-in-edge`): 약 2~3주 간격 (157: 11-05, 158: 11-19 주, 159: 12-10 주). 일정은 [Learn release schedule](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-release-schedule) 표의 Stable Channel 열, 출시 확인은 packages.microsoft.com 안정판 `Packages` 목록·[Stable 릴리스 노트](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-relnote-stable-channel)
  - Firefox 안정판 (2026-11-07 추가, `turn-off-ai-in-firefox`): 약 2주 간격 (159: 10-27, 160: 11-10 14:00 UTC, 161: 11-24). 일정은 Mozilla 릴리스 일정 API `https://whattrainisitnow.com/api/release/schedule/?version={버전}`의 `release`(159 실제 출시일 10-27과 일치 확인). product-details `NEXT_RELEASE_DATE`는 세션 84에 11-06, 세션 86에 11-20으로 실제 160 일정과 달라 날짜 판단에 쓰지 않고, 출시 여부만 `LATEST_FIREFOX_VERSION`으로 봄
  - 데스크톱 앱 (2026-11-08 추가): 일정 없이 나오는 새 판(GIMP·LibreOffice·PDFsam Basic·Sejda PDF Desktop·NAPS2·ExifCleaner 등)은 `tools/app_versions.py`가 글 본문의 시험 판과 공식 다운로드 페이지의 최신판을 비교해 찾음 (브라우저 4종도 함께, 주 버전 비교). 첫 실행(세션 89)에 GIMP 3.2.6 → 3.2.8(11-02)·LibreOffice 26.8.1 → 26.8.2·PDFsam 6.0.6 → 6.0.10·Sejda 7.9.10 → 7.9.12·NAPS2 8.5.1 → 8.6.0·ExifCleaner 4.6.0 → 4.7.0·Brave 1.98.63 → 1.99.55(11-05). 릴리스 노트는 GIMP 뉴스·NAPS2 `CHANGELOG.md`(raw.githubusercontent.com)·Sejda `desktop-release-notes`·brave.com/latest에서 열림, LibreOffice 위키는 Anubis 봇 확인이라 열지 않음
  - 새 버전마다 새 글을 쓰기보다, 바뀐 메뉴·기능을 기존 글에 반영하고 변화가 클 때만 새 글

### 5. 새 소식은 뉴스가 아니라 "그래서 내가 할 일"로 받는다

- **발견**: 최근 글의 55%가 뉴스지만, 9to5 댓글 상위 25% 글은 보도·루머·논쟁형 비율이 높고(22% vs 하위 25% 14%), 할인 글은 낮음(4% vs 38%). 인기 글은 사용자에게 직접 영향이 있는 소식입니다 (`These US states just said 'no' to Apple Wallet driver's licenses` 댓글 73개, The Verge `What to expect from Apple's 'Welcome Home' event`, `Learning to use local AI is exciting, overwhelming, and frustrating`)
- **적용**: 신규 도메인은 뉴스 속도로 경쟁할 수 없으므로, 소식 다음 날 생기는 검색(끄는 법·내 지역에서 되는지·나에게 달라지는 것)을 노림. 제목은 바뀐 사실 한 문장 (`{제품} {바뀐 것}`, `: What Changes for You` 같은 꼬리표 없이)

### 6. 이미 쓰는 기기·앱의 "모르던 기능·설정"이 많이 읽힌다

- **발견**: How-To Geek 홈의 최근 글 10편 중 4편이 이 형식입니다 (`Your Samsung Galaxy's side button can do a lot more than you think`, `4 new Waze features you probably haven't tried yet`, `A small key icon just appeared in your Android status bar`). Tom's Guide `3 hidden macOS security features you need to turn on right now`, PCMag `18 Handy Apple Messages Features You Should Already Be Using`
- **적용**: 큰 업데이트 직후 `{N} {제품} Settings to Change After the {버전} Update` 같은 설정 모음 글을 피드형으로 씀. 모든 설정은 실제 메뉴 이름을 1차 출처나 직접 실행으로 확인한 것만

### 7. 사용법 글은 짧고 이미지가 많다

- **발견** (유형별 본문 중앙값)

  | 유형       | 단어  | 첫 소제목 전 | h2  | 이미지 | 내부 링크 | FAQ  | 요약 박스 |
  | ---------- | ----- | ------------ | --- | ------ | --------- | ---- | --------- |
  | How-to     | 822   | 222          | 2   | 6      | 4         | 12%  | 0%        |
  | 비교(vs)   | 1,256 | 263          | 4   | 14     | 8         | 0%   | 14%       |
  | 체험·측정  | 1,379 | 276          | 4   | 16     | 6         | 29%  | 24%       |
  | 설명       | 735   | 221          | 1   | 2      | 3         | 0%   | 11%       |
  | best(허브) | 5,736 | 287          | 10  | 103    | 34        | 100% | 73%       |
  | 뉴스       | 552   | 236          | 1   | 2      | 3         | 4%   | 9%        |

- **적용**
  - 이미지: How-to 3장 이상, 측정·비교 글 5장 이상(그래프·실행 화면)을 목표로 함. 현재 ToolProof 글 5편은 모두 이미지가 0장이라 가장 큰 차이
    - 2026-10-22 사용자 결정으로 강화: 모든 글에 AI 생성 대표 이미지 + 본문 3장 이상 ([writing-guide.md](writing-guide.md#이미지))
  - 도입: 첫 2~3문장에 답, 이어서 측정 범위·대상까지 첫 소제목 전 100~250단어
  - 내부 링크: 관련 글이 있으면 How-to·측정 글 4개 이상, 허브는 모든 개별 글
  - FAQ·요약 박스는 허브(best)에서 거의 항상 쓰고 사용법 글에서는 드묾 → 사용법 글은 FAQ를 선택 사항으로 둠

### 8. 주 검색어는 가장 구체적인 롱테일로 잡는다

외부 분석이 아니라 **우리 Search Console 데이터**에서 나온 가설입니다 (2026-10-22, searchfit-seo `content-strategy`·`keyword-clustering` 기준 분석).

- **발견**: 2026-09-24 ~ 10-22 노출 325회 중 10위 안 비브랜드 검색어 11개는 모두 제품·기능에 동작·조건이 붙은 롱테일 (`chrome disable ai` 7위, `google ai gone` 3위, `offline ocr tools` 5위, `where did gems go in gemini` 6위). 사이트 노출 1위 `turn-off-ai-in-chrome`(103회, 13위)의 주 검색어는 Trends 상대량 0.0인데, 상대량이 큰 상위 검색어(`pdf to word` 23.2·`heic to jpg` 8.5)를 노린 글은 노출이 거의 없거나 색인 전. 상위 검색어 결과는 iLovePDF·Smallpdf 같은 도구 사이트가 차지
- **적용**: 주 검색어는 자동완성 3곳에 나오는 가장 구체적인 변형 (`turn off copilot in word`). Trends는 같은 클러스터 후보끼리 비교에만 씀. 상위 검색어는 허브가 맡고, 상시 글은 세부 검색어를 맡음 ([writing-guide.md](writing-guide.md#작성-전-브리프) 브리프)
- **검증**: README 가설 H6 (롱테일 vs 상위 검색어 글의 발행 28일 노출·순위)

### 9. 클러스터 링크로 새 글을 빨리 발견시킨다

- **발견**: 2026-10-22 발행 32편 중 15편이 `URL is unknown`. 홈은 12편씩 보여서 하루 4편 발행이면 사흘 만에 첫 페이지에서 밀려남. 받는 링크가 1개뿐인 글 7편은 모두 최근 칼럼·새 글. Google 지침: 모든 글이 다른 글에서 링크되어야 발견됨 ([Link best practices](https://developers.google.com/search/docs/crawling-indexing/links-crawlable))
- **적용**: 허브 ↔ 상시 글 ↔ 뉴스 칼럼 링크 규칙과 받는 링크 2개 이상 ([clusters.md](clusters.md#규칙)). 새 글은 이미 색인된 같은 클러스터 글에서 링크를 받음. 개선 세션은 `URL is unknown` 3일 넘은 글부터 연결. 점검은 `link_audit.py`
- **검증**: 개선 세션에서 링크를 보강한 글이 보강 후 7일 안에 색인되는 비율을 log.md에 기록. 같은 기간 보강하지 않은 글과 비교해 5편 이상 쌓이면 판정 (검증 기록에 행 추가, 지표는 색인 여부). 보강한 링크를 Google이 봤는지(링크한 글의 마지막 크롤링이 링크 배포 뒤인지)는 `tools/link_seen.py`로 구분 — 보지 못한 링크는 판정에서 뺌. 2026-10-26부터 대시보드 DB가 회차마다 글별 `seenLinks`·`firstSeenLinkAt`(Google이 링크를 처음 본 크롤링 시각)을 남기므로, 판정 때는 `history` 컬렉션의 `posts` 문서에서 `firstSeenLinkAt` → `indexedAt` 간격을 읽음
- **중간 관찰 (2026-10-26)**: 마지막 크롤링 10-21 08:37 UTC 이후 사이트 전체 크롤링 0. 미색인 26편 중 크롤링된 판에서 링크를 받은 글은 9편(홈 목록 7·`merge-pdf-files-free` 본문 4, 겹침 포함)뿐이고 이 9편도 5~6일째 `URL is unknown`. 나머지 17편은 링크를 단 글이 링크 뒤로 한 번도 크롤링되지 않음 → 지금 병목은 링크 경로가 아니라 크롤링 빈도 (log.md 2026-10-26 세션 52)
- **중간 관찰 (2026-10-29)**: 홈이 10-28 23:14 UTC에 다시 크롤링됨 (10-21 08:37 이후 7일 15시간 만, 그 사이 다른 페이지 크롤링 0). Google이 본 링크가 있는 미색인 글 10편 → 20편(홈 목록 11·홈 허브 고정 3·10-19~20 크롤링된 글 본문 등 6). 하지만 두 홈 크롤링 사이에 발행해 어느 크롤링에서도 홈 목록(최신 12편)에 걸리지 않은 글 10편(10-21 09:27 `gemini-free-flash-lite` ~ 10-24 04:18 `turn-off-ai-in-windows-11`)은 허브·다른 미색인 글에서만 링크를 받아 Google이 본 링크 0. 하루 2편이면 한 글이 홈 첫 페이지에 6일 머무는데 홈 재크롤링 간격이 그보다 길면 일부 글은 홈 경로를 놓침 → 홈 재크롤링 간격을 1~2회 더 보고 홈 목록 편수(12) 조정을 검토 (log.md 2026-10-29 세션 64)
- **중간 관찰 (2026-11-01)**: `rss.xml`이 11-01 08:38 UTC에 다시 다운로드됨(10-27 이후 처음, `sitemap.xml`은 10-27 그대로). URL 검사 `Discovered` 16편은 모두 그때 피드(발행순 최신 20편) 안 글이고 `sitemap` 칸에 `rss.xml`·`sitemap.xml`이 둘 다 찍힘. 반대로 10-22 23:03 sitemap 다운로드 전에 발행한 미색인 20편(PDF 4편·허브 `best-free-pdf-tools`·사진 3편·칼럼 등)은 sitemap에 계속 있었는데도 `URL is unknown`이고 `sitemap` 칸이 비어 있음(경계: 10-22 22:30 `gemini-connected-apps` unknown, 10-23 04:10 `turn-off-copilot-in-word` Discovered). 사이트 쪽 차단 요인 없음(200·자기 참조 canonical·index,follow·robots 허용) → 발견은 내부 링크보다 sitemap·피드에 처음 실린 회차에 좌우되는 것으로 보임(해석). 피드를 최근 변경순으로 바꿔(V7) 크게 고친 옛 글이 다시 피드에 오르게 하고 효과를 봄 (log.md 2026-11-01 세션 70)
- **중간 관찰 (2026-11-02)**: 홈이 11-01 22:38 UTC에 다시 크롤링됨 (10-21 08:37 → 10-28 23:14 → 11-01 22:38, 간격 약 7.6일 → 4일). 그 사이 다른 페이지 크롤링은 10-30 06:36 `image-to-text-offline-free` 1건. 하루 1편 미만(주 3편)이면 한 글이 홈 첫 페이지(12편)에 4주 가까이 머물러 4일 간격 재크롤링에 충분히 걸림 → 홈 목록 편수 조정은 필요 없어 보임(해석) (log.md 2026-11-02 세션 72)
- **중간 관찰 (2026-11-05)**: URL 검사 `sitemap` 칸(Google이 그 URL을 확인한 제출 사이트맵·피드)을 대시보드 DB에 회차별로 남기기 시작하고 미색인 36편을 발행·수정 시각과 맞대 봄. ① `Discovered` 19편 중 16편은 `rss.xml`·`sitemap.xml` 둘 다 — 모두 10-23 이후 발행·수정해 Google이 받아 간 옛 피드(10-27·11-01 08:38, 발행순 20편)에 있던 글 ② 3편은 `sitemap.xml`만 — `pixel-watch-safety-signal-ending`(수정 10-30)·`gemini-free-flash-lite`(수정 11-01)·`duckduckgo-no-ai`(발행 11-01): `lastmod`가 sitemap.xml 10-27 11:58 다운로드와 11-02 04:15 다운로드 사이 ③ `URL is unknown` 15편은 칸이 비어 있고 **모두 10-16~10-22 발행 뒤 `lastmod`가 그대로인 글**(sitemap.xml에는 10-22·10-27·11-02 다운로드 내내 있었고, 그중 6편은 10-19~20 크롤링된 글에서 링크도 받음). → 10-27 재제출 뒤 Google이 새로 발견한 URL은 '받아 간 피드에 있던 글'과 'sitemap에서 `lastmod`가 직전 다운로드 뒤로 바뀐 글'뿐이고, 오래전부터 sitemap에 있던 글은 링크가 있어도 발견되지 않음 (해석. 10-22 23:03 다운로드 때 새 `lastmod`였던 글도 발견되지 않아 규칙이 이것만은 아닐 수 있음). 남은 15편이 발견될 길은 사용자 색인 요청이나 **의미 있는 갱신(`updatedAt` → 피드 맨 앞 + `lastmod`)**. 날짜만 바꾸는 갱신은 하지 않음 (writing-guide `updatedAt` 규칙) (log.md 2026-11-05 세션 81)
- **중간 관찰 (2026-11-06)**: `rss.xml`이 11-06 04:28 UTC에 다시 다운로드됨 (10-27 → 11-01 08:38 → 11-06 04:28, 약 5일 간격. V7 최근 변경순 피드의 첫 다운로드). sitemap.xml은 11-02 04:15 뒤 다운로드가 없는데, 피드에만 새로 실린 미발견 글 2편(`turn-off-ai-in-brave` 11-03 발행, `turn-off-gemini-on-android-phone` 11-05 발행)이 이 다운로드로 `Discovered`가 되고 URL 검사 `sitemap` 칸에 rss.xml만 찍힘 → **피드가 sitemap과 별개로 새 URL 발견 경로**임을 처음 직접 확인. 같은 회차에 피드에서 빠진 6편은 칸에서 rss.xml이 사라짐. 발견에서 크롤링·색인으로 이어지는지는 V7 판정(11-13)에서 봄. 지금 피드 밖 `URL is unknown` 15편은 의미 있는 갱신(`updatedAt`)으로 피드 앞에 올려야 이 경로를 탐 (log.md 2026-11-06 세션 85)
- **중간 관찰 (2026-11-07)**: `sitemap.xml`이 11-06 22:41 UTC에 다시 다운로드됨 (10-22 23:03 → 10-27 11:58 → 11-02 04:15 → 11-06 22:41, 약 5일 간격. `rss.xml`은 11-06 04:28). 이 다운로드 뒤 11-05 발행 `turn-off-gemini-on-android-phone`의 URL 검사 `sitemap` 칸에 sitemap.xml이 더해졌고(직전 다운로드 뒤 생긴 URL), 10-16~10-22 발행 뒤 `lastmod`가 그대로인 `URL is unknown` 15편은 네 번째 다운로드 뒤에도 그대로 → 11-05 해석('오래전부터 sitemap에 있던 글은 다시 받아 가도 발견되지 않음')과 맞음. 판정을 위해 글별 발견 경로 첫 관측값(`discoveredAt` 처음 `URL is unknown`이 아닌 회차·`discoveredVia` 그때 사이트맵·피드 칸·`feedSeenAt`·`sitemapSeenAt`·`crawledAt` 처음 본 크롤링)을 `dashboard/first-seen.json`에 회차마다 고정하기 시작 → 11-13 뒤 15편을 실제 갱신으로 피드에 올릴 때 '갱신(`updatedAt`) → 발견 → 크롤링 → 색인' 간격을 글별로 바로 셀 수 있음 (log.md 2026-11-07 세션 88)
- **우리 데이터 (V7 판정, 2026-11-13)**: 최근 변경순 피드는 **새 URL 발견 경로로는 효과가 있음** — 피드 첫 다운로드(11-06 04:28) 뒤 미발견 글 4편이 피드로 `Discovered`가 됐고(그중 2편은 sitemap.xml 다운로드보다 먼저, rss.xml만으로), 피드 밖 `URL is unknown` 15편은 그대로. 하지만 **발견 → 크롤링으로는 이어지지 않음**: 7일 동안 미색인 글 크롤링 0(피드 안·밖 모두), 사이트 전체 새 크롤링은 이미 색인된 글 2건뿐. 지금 병목은 발견이 아니라 Google이 미색인 글을 크롤링할 만큼 사이트를 우선하지 않는 것(해석). 피드는 그대로 두고, 피드 밖 15편은 실제 갱신거리가 생길 때 `updatedAt`으로 피드에 올리며, 크롤링 신호는 콘텐츠 정리·품질 쪽에서 찾음

## 따르지 않는 것

> 2026-12-04: 블로그 강의 스킬 전면 적용(README 결정사항)으로 아래 중 FAQPage 구조화 데이터·키워드를 제목·alt에 넣는 것은 더 이상 '따르지 않는 것'이 아님. 충돌하면 README 그 행이 우선

대형 블로그는 하지만 ToolProof는 하지 않습니다.

- 결과를 숨겨 궁금증만 유발하는 제목 (Google Discover가 금지하는 방식)
- 제목 꼬리표: 콜론·대시로 붙이는 부제(`: What It Means for You`)·괄호 측정 규모(`(6 Tools Tested)`)·`We Tested {N} …:` 앞머리 (2026-10-22 사용자 결정. 제목은 주제만)
- 1인칭 체험담·사용 기간 주장 (가상 체험 금지. 실제 측정한 `we`만)
- 할인·제휴 글 (최근 글의 24%를 차지하지만, 수익 모델이 AdSense이고 제휴 링크 금지)
- 분량 경쟁 (Google은 선호 분량이 없다고 밝힘)
- SEO 스킬의 일반 조언 중 우리 근거와 다른 것 (2026-10-22 searchfit-seo 설치 후): FAQPage 구조화 데이터(리치 결과 종료), 키워드 3~5회 반복 목표, 결론 요약 문단 + CTA, llms.txt (Google이 쓰지 않음)

## 성과 검증

지표를 올리려고 한 작업(기존 글 수정, 노하우를 적용한 새 글)은 모두 기록하고, 판단 시점에 같은 기준으로 판정해 노하우에 반영합니다.

### 절차

1. **기록**: 작업을 배포한 세션에서 아래 [검증 기록](#검증-기록)에 행을 추가 (ID, 관련 노하우 번호, 대상 글, 바꾼 내용, 배포일, 판정 지표, 판단 시점). 변경 전 지표는 판정 때 도구가 다시 계산하므로 따로 적지 않아도 됨
2. **판정**: 매 세션 지표 확인 때 판단 시점이 지난 행을 판정
   - **기존 글 수정**: `/tmp/gsc/bin/python -I apps/ad-blog/experiment/tools/gsc_report.py --compare /posts/{slug} --changed {배포일} --metric {ctr|impressions|position}` (피드형은 `--type discover`도 실행). 배포일 전후 28일을 비교하고, 같은 기간 나머지 글(대조군)의 변화를 빼서 판정. 결과 표는 log.md에 붙임
   - **새 글에 적용한 노하우**: 적용한 글과 적용하지 않은 글을 각 3편 이상 모아, 각 글의 발행 후 28~56일 구간 평균(노출·CTR·순위)을 비교. 기준은 아래와 같음
   - `--compare`는 변경 후 28일이 모두 확정 데이터가 된 뒤(판단 시점 + 약 3일)에만 판정하고, 그 전에는 "판단 시점 전: {날짜} 이후 다시 실행"을 출력함 → 그 날짜 뒤 세션에서 판정 (2026-11-11 세션 94: V1 11-14, V2 11-15)
   - 노출 부족으로 `보류`면 28일 뒤 다시 판정, 최대 3번(약 12주)까지. 그래도 부족하면 `판단 불가`로 닫음
   - **변경 전 기간에 글이 거의 없던 행(발행 뒤 28일 안에 바꾼 글)은 `--compare`로 판정할 수 없음** (2026-11-16 세션 98: 전·후 기간이 `--changed`로 고정돼 다시 실행해도 전 기간 노출이 그대로 → V1·V2를 `판단 불가`로 닫음). 새 행은 발행 28일 뒤 변경만 기록하고, 그 전 변경은 노하우 판정 대신 새 글 비교(발행 후 28~56일 구간)로 봄
3. **반영**
   - 같은 노하우에서 서로 다른 글 2건 이상이 `효과 있음`(그리고 `역효과` 0건) → 상태를 **검증됨**으로 올리고, 확인한 수치를 해당 노하우의 **발견** 아래 "우리 데이터"로 추가, [writing-guide.md](writing-guide.md) 규칙을 더 구체적으로 고침
   - `역효과` 1건 또는 `차이 없음` 2건 이상 → 원인(주제·순위대·계절 등)을 적고 노하우를 고치거나 **기각**. 기각하면 writing-guide에서 해당 규칙을 뺌
   - 노하우 상태 표의 상태·검증 기록·갱신일을 고치고, log.md에 무엇을 왜 바꿨는지 기록
   - 작업 중 새로 효과를 확인한 방법은 새 노하우로 추가 (상태 `검증됨`, 근거는 검증 기록 ID)

### 판정 기준

`gsc_report.py`의 상수와 같게 유지합니다. 기준을 바꾸면 두 곳을 함께 고칩니다.

| 지표      | 쓰는 경우                                         | 효과 있음                 | 역효과        |
| --------- | ------------------------------------------------- | ------------------------- | ------------- |
| CTR       | 제목·설명 수정                                    | 대조군 대비 +1.0%p 이상   | -1.0%p 이하   |
| 노출      | 소제목·FAQ 보강, 새 검색어 대응, 피드형(Discover) | 대조군 대비 1.2배 이상    | 1/1.2배 이하  |
| 평균 순위 | 본문 보강·내부 링크                               | 대조군 대비 2위 이상 개선 | 2위 이상 하락 |

- 변경 전·후 기간 모두 대상 글 노출 100회 이상일 때만 판정 (미만이면 `보류`)
- 한 글에 여러 변경을 동시에 하지 않음 (어느 변경의 효과인지 알 수 없음). 같은 글은 이전 변경의 판정이 끝난 뒤 다음 변경
- Google 코어 업데이트 기간과 겹치면 판정을 한 번 미룸

### 검증 기록

| ID  | 노하우 | 대상 글   | 바꾼 내용 | 배포일 | 지표 | 판단 시점 | 판정 | 반영 |
| --- | ------ | --------- | --------- | ------ | ---- | --------- | ---- | ---- |
| V1  | 3      | `transcribe-audio-offline-free` (같이 바꾼 `free-offline-text-to-speech`·`remove-background-from-image-free-offline`은 2026-10-17 삭제) | 허브 글 `free-offline-ai-tools`로 역링크 1개씩 추가 | 2026-10-14 | position | 2026-11-11 | **판단 불가 (구조적, 2026-11-16 세션 98)** — 1차 보류(세션 97: 전 09-16~10-13 노출 10 / 후 10-15~11-11 68). `--compare`의 전·후 기간은 `--changed`로 고정되는데, 이 글은 10-11 발행이라 변경 전 28일 중 3일만 존재 → 다시 실행해도 전 기간 노출이 100회에 닿을 수 없음. 12-12 2차 판정을 기다리지 않고 닫음 | 노하우 3 상태 변화 없음(가설). 콘텐츠 정리 8번 `transcribe-audio-offline-free` 제목 정리를 다음 개선 세션부터 진행 가능 |
| V2  | 3      | `free-offline-ai-tools` | 허브에 OCR 섹션·요약 표 행 추가 (새 측정 글 `image-to-text-offline-free` 연결), `updatedAt` 2026-10-15. 2026-10-17 TTS·배경 제거 섹션과 명령줄 내용 삭제가 판단 기간에 겹침 → 판정 때 참고 | 2026-10-15 | impressions | 2026-11-12 | **판단 불가 (구조적, 2026-11-16 세션 98)** — `--compare`(전 09-17~10-14 / 후 10-16~11-12): 대상 노출 **0 → 80**, 평균 순위 - → 16.2, 대조군 57 → 1,128. 허브가 10-14 발행이고 변경이 다음 날이라 변경 전 기간에 글이 없음 → 다시 판정해도 전 기간 노출 0. 후 기간 검색어: `offline ai assistant for pc free download` 9회·10위, `free offline llm` 3회·77.7위, `best offline ai` 2회·84위 | 노하우 3 상태 변화 없음(가설). 콘텐츠 정리 8번 `free-offline-ai-tools` 제목(`(2026, Tested)` 꼬리표) 정리를 다음 개선 세션부터 진행 가능 |
| V3  | 4      | `turn-off-ai-in-chrome` | Chrome 156 재검증 반영: 설명·첫 문단의 현재 버전 155 → 156, 재검증 문단 1개(메뉴·정책 변화 없음), How we checked에 156 비교 추가, 이미지 0 → 4장(그래픽 3 + chrome://policy 캡처, `thumbnail` 지정. 노하우 7과 겹침 → 판정 때 두 변경을 구분할 수 없음을 적음). 반복 일정(Chrome 안정판) 대응의 첫 사례 | 2026-10-21 | position | 2026-11-18 | **판단 불가 (구조적, 2026-11-22 세션 102)** — `--compare`(전 09-23~10-20 / 후 10-22~11-18): 대상 노출 **94 → 165**, 평균 순위 13.4 → 34.1, CTR 2.1% → 1.8%, 대조군 노출 163 → 950·순위 28.4 → 25.2 → `보류`(노출 부족). 이 글은 10-11 발행이라 변경 전 28일 중 10일만 존재하고 전 기간이 `--changed`로 고정돼, 다시 실행해도 전 기간 노출 94가 100회에 닿을 수 없음(V1·V2와 같은 구조) → 2차 판정을 기다리지 않고 닫음. 참고: 후 기간 검색어가 넓은 'AI Mode 끄기'(`disable ai mode chrome` 85위 등 60~100위)로 늘어 순위 하락은 검색어 구성 변화가 큼(해석, 11-15 주간 점검) | 노하우 4 상태 변화 없음(가설). 판정 대기로 미뤘던 `turn-off-ai-in-chrome` → 허브 링크(link_audit)를 같은 세션에 넣음, AI Mode 절 보강·Chrome 158 재확인은 다음 개선 세션부터 가능 |
| V4  | 1      | `spotify-family-qr-code-verification` | 제목·설명만 교체 (CTR): 노출 164·클릭 0, 상위 검색어(다른 매체 기사 제목형 3개, 4.8~5.6위)에서 클릭 0 → `seo-audit` Weak click-through. 제목 `Spotify Family QR Code Check and 12-Month Lockout: What It Means for You` → `Spotify Family Plan QR Code Verification Gives Members 7 Days to Scan`(검색어의 `family plan`·`qr code verification`을 앞쪽에, 꼬리표 제거), 설명 교체. 본문·`updatedAt` 그대로 | 2026-10-25 | ctr | 2026-11-22 | **판단 불가 (구조적, 2026-11-26 세션 105)** — `--compare`(전 09-27~10-24 / 후 10-26~11-22): 대상 노출 **189 → 40**, CTR 0.0% → 0.0%, 평균 순위 14.7 → 43.5, 대조군 노출 452 → 787·CTR 2.2% → 1.7% → `보류`(노출 부족). 글이 10-19 발행·10-25 변경이라 발행 뒤 28일 안 변경(절차 2): 전 기간 189는 발행 직후 6일 동안의 뉴스 관심(다른 매체 기사 제목형 검색어 4.5~5.7위)이고, 후 기간도 `--changed`로 고정돼 다시 실행해도 40 그대로 → 2차 판정을 기다리지 않고 닫음. 후 기간 검색어는 `spotify qr code` 14회·67.8위 같은 넓은 검색어뿐 | 노하우 1 상태 변화 없음(가설). 판정 대기로 미뤘던 link_audit '칼럼 → 상시 글'을 같은 세션에 해결(마지막 문단에 `iphone-duo-sold-out` 1문장). 대표 이미지·약관 주소(Paid Subscription Terms로 이동)는 다음 개선 세션부터 가능 |
| V5  | 2      | `image-to-text-offline-free` | `seo-audit` rankings-push: NAPS2 8.5.1 GUI 직접 측정(50장·설정 3가지) 섹션 추가 — 사용 단계, 유형별 정확도 표, Best·노이즈 제거 비교, How we tested, 둘째 문단을 측정 결과로 교체. 이미지 0 → 대표 + 본문 3장(노하우 7과 겹침 → 판정 때 구분 불가로 적음), `updatedAt` 2026-10-25. 마지막 크롤링 10-15라 10-17 명령줄 내용 삭제판도 아직 Google이 못 봄 → 판정은 '10-15판 → 10-25판' 비교. 변경 전 28일 노출 74(100 미만이면 보류). **2026-10-30 06:36 UTC 재크롤링**(URL 검사 lastCrawl, 세션 68) → Google이 10-25판을 본 시점은 배포 5일 뒤. 판정 때 변경 후 기간을 10-30부터로도 함께 계산해 비교 | 2026-10-25 | position | 2026-11-22 | **판단 불가 (구조적, 2026-11-26 세션 105)** — `--compare`(전 09-27~10-24 / 후 10-26~11-22): 대상 노출 **74 → 64**, 클릭 1 → 2, 평균 순위 14.4 → 20.3, 대조군 노출 567 → 763·순위 23.5 → 28.6 → `보류`(노출 부족). 글이 10-14 발행·10-25 변경(발행 11일 뒤)이라 전 기간에 글이 11일만 있어 74가 고정 → 다시 실행해도 같음(V1~V3와 같은 구조). 후 기간 검색어 `offline ocr` 5회·46.2위, `image to text converter offline` 1회·5위 | 노하우 2 상태 변화 없음(가설). 이 글의 다음 변경(캡처 도구 문서 주소 이동 등)은 다음 개선 세션부터 가능 |
| V6  | 7      | `check-if-image-is-ai-generated` | 본문 이미지 0 → 4장(Adobe Inspect·CAI Verify 직접 업로드 캡처 그래픽 3 + 10-11 편집 측정 결과 그래픽 1). 같은 확인으로 2단계·FAQ의 Inspect 문구를 직접 본 문구로 정정(노하우 2와 겹침 → 판정 때 구분 불가로 적음), `updatedAt` 2026-10-29. 10-28 대표 이미지(V 대상 아님) 다음 변경. 마지막 크롤링 10-11이라 10-17·10-28판도 아직 Google이 못 봄 → 판정은 '10-11판 → 10-29판' 비교. 변경 전 28일 노출 42(100 미만이면 보류) | 2026-10-29 | position | 2026-11-26 | **판단 불가 (구조적, 2026-11-26 세션 105)** — 판단 시점 당일이라 28일 창은 11-29 뒤에야 확정되지만, 확정 데이터 24일 창(`--window 24`, 전 10-05~10-28 / 후 10-30~11-22)으로 미리 계산: 대상 노출 **42 → 0**, 대조군 806 → 666. 글이 10-11 발행이라 전 기간 노출 42는 28일 창에서도 같고 100회에 닿을 수 없음(V1~V5와 같은 구조) → 닫음. **후 기간 노출 0**: 색인 상태는 그대로(마지막 크롤링 10-11, 10-29판을 Google이 아직 못 봄)인데 10-30 이후 검색 노출이 없음 | 노하우 7 상태 변화 없음(가설). 색인됐는데 노출 0인 원인 찾기를 backlog·다음 개선 세션 후보로 |
| V7  | 9      | 사이트 전체 RSS 피드 `/rss.xml` (sitemap으로 제출된 피드) | 피드 항목을 발행순 최신 20개 → **최근 변경순(`updatedAt`) 20개**, `pubDate` 발행 시각 → 마지막 의미 있는 수정 시각(`updatedAt`, sitemap `lastmod`와 같은 값). 근거: Google Search Central "Best practices for XML sitemaps and RSS/Atom feeds"(피드 = 최근 변경, RSS는 `pubDate`로 마지막 수정 시각) + 10-27 이후 `Discovered` 16편이 모두 피드 안 글이었고 10-22 23:03 sitemap 다운로드 전 발행한 미색인 20편은 sitemap에 있어도 `URL is unknown`(log.md 세션 70). 배포 때 피드에 새로 들어가는 글: 미색인 `gemini-free-flash-lite`(11-01 갱신)·`pixel-watch-safety-signal-ending`(10-30 갱신) + 색인된 `check-if-image-is-ai-generated`(V6)·`windows-11-24h2-end-of-support`·`iphone-duo-sold-out`·`image-to-text-offline-free`(V5). 빠지는 글: `google-phone-number-verification`·`turn-off-meta-ai-instagram`·`google-gmail-photos-ads`·`turn-off-ai-in-windows-11`·`turn-off-copilot-in-word`(Discovered)·`gemini-connected-apps`(unknown). 2026-11-02 세션 72: `google-phone-number-verification`은 콘텐츠 정리로 `remove-phone-number-from-google-account`에 통합·308 → 빠지는 글 관찰에서 제외(남은 5편). 남긴 글은 이미 피드 20편 안이라 `updatedAt` 갱신으로 순서만 맨 앞, 피드 구성은 그대로. 2026-11-04 세션 78: 콘텐츠 정리 1번으로 피드 안 칼럼 `chrome-enhanced-autofill-gmail`(Discovered)을 `chrome-autofill-settings`(Discovered, `updatedAt` 11-03T21:53Z → 피드 맨 앞)에 통합·308 → 피드에서 빠지고 20번째로 **`arc-browser-shutting-down`(Discovered) 새로 들어옴**. 판정 때 이 두 글은 '배포 때 들어간 글'과 따로 봄. 2026-11-05 세션 80: 색인된 `gemini-gems-to-skills` 사실 갱신(`updatedAt` 11-04T15:40Z, V8)으로 피드 맨 앞에 들어가고 `arc-browser-shutting-down`(Discovered)이 다시 빠짐 → arc는 Google이 피드에서 본 적 없이 들어왔다 나간 글이라 판정 대상에서 뺌. 2026-11-05 세션 81: V7 머지는 11-01 11:28 UTC라 11-01 08:38 다운로드는 **옛 피드(발행순)** → 11-05까지 Google은 V7 피드를 받아 가지 않음. 배포 때 새로 들어간 미색인 2편(`gemini-free-flash-lite`·`pixel-watch-safety-signal-ending`)은 그 전에 **sitemap.xml(11-02 04:15)로 `Discovered`**가 됨(URL 검사 `sitemap` 칸에 sitemap.xml만) → 피드 효과로 셀 수 없음. 판정은 글별 URL 검사 `sitemap` 칸에 `/rss.xml`이 새로 생기는지로 구분 (대시보드 `posts` `index.sitemaps`, `summary.sitemaps`의 rss.xml `lastDownloaded`, `summary.crawl.inFeed`: 11-05 회차부터 history에 남음). 2026-11-05 세션 82: 같은 세션 10분 간격 대시보드 두 회차(09:34Z·09:44Z)가 `Discovered` 20·15, `inFeed` 17·12로 흔들림(`customize-right-click-menu-windows-11`·`google-gmail-photos-ads`·`remove-phone-number-from-google-account`·`turn-off-copilot-in-edge`·`turn-off-copilot-in-word`가 둘째 회차에 unknown·칸 없음, 새 크롤링 없음) → 회차 하나의 `inFeed`로 판정하지 않고, history 전체에서 **글별로 `/rss.xml`이 처음 찍힌 회차**를 찾아 rss.xml 다운로드 시각과 비교. 2026-11-06 세션 85: **V7 피드 첫 다운로드 2026-11-06 04:28:29 UTC** (배포 4일 17시간 뒤, 그 사이 sitemap.xml 다운로드는 11-02 04:15뿐) → 판단 시점 11-13으로 확정. 그때 배포판(main `7cd97f2`) 피드 20편이 URL 검사 `sitemap` 칸에 rss.xml (`gsc_report.py` 회차 19편 — 색인된 `iphone-duo-sold-out`만 칸 비어 있음, 대시보드 회차 09:44Z 19편 — `iphone-duo-sold-out`은 찍히고 `iphone-duo-cracked-screen`이 unknown으로 흔들림 → 두 회차를 합치면 20편 모두). ① `URL is unknown`이던 `turn-off-ai-in-brave`(11-03 발행)·`turn-off-gemini-on-android-phone`(11-05 16:40Z 발행, 다운로드 12시간 전)이 **rss.xml만으로 `Discovered`** ② sitemap.xml만이던 `pixel-watch-safety-signal-ending`·`gemini-free-flash-lite`·`duckduckgo-no-ai`에 rss.xml이 더해짐 ③ 11-05까지 rss.xml·sitemap.xml 둘 다였다가 지금 피드에 없는 6편(`turn-off-meta-ai-instagram`·`turn-off-copilot-in-word`·`turn-off-ai-in-windows-11`·`google-gmail-photos-ads`·`free-image-converter-photo-tools`·`arc-browser-shutting-down`)은 sitemap.xml만 남음 → `sitemap` 칸은 '마지막으로 받은 사이트맵·피드 중 지금 그 URL이 든 것'으로 보임(해석) ④ 피드 밖 `URL is unknown` 15편은 그대로. 발견은 됐지만 새 크롤링·색인은 아직 0 → 판정 지표(색인 상태)는 11-13에. 2026-11-07 세션 88: **sitemap.xml 11-06 22:41 UTC 다운로드**(11-02 04:15 뒤 처음) 뒤 `turn-off-gemini-on-android-phone` 칸에 sitemap.xml이 더해짐(rss.xml만 → 둘 다), 피드 밖 15편은 네 번째 sitemap.xml 다운로드 뒤에도 `URL is unknown`, 새 크롤링 0(가장 최근 11-06 08:36 `image-to-text-offline-free`). 판정용 값을 `dashboard/first-seen.json`의 글별 발견 경로 첫 관측값(`discoveredAt`·`discoveredVia`·`feedSeenAt`·`sitemapSeenAt`·`crawledAt`, 대시보드 `posts`)으로 고정 — 회차마다 흔들리는 상태를 history 문서(`posts` 약 111 KiB × 회차)에서 읽지 않고, 피드 첫 다운로드(11-06 04:28) 뒤 `feedSeenAt`·`discoveredAt`이 생긴 글이 그 뒤 크롤링(`crawledAt`)·색인(`indexedAt`)됐는지를 피드 밖 15편과 비교. 기록 시작(`discoverySince`) 전 값은 세션 81 회차(2026-11-04T21:54:53Z, 미색인 20편이 이미 `Discovered`)·세션 85 회차(2026-11-06T09:44:48Z, 피드로 발견 2편·피드 첫 확인 3편) 기록으로 소급한 상한 | 2026-11-01 | 색인 상태 (URL 검사 `coverageState`·`sitemap`·`lastCrawlTime`, 회차별 `history`) | 2026-11-13 (배포 뒤 첫 `rss.xml` 다운로드 11-06 04:28 UTC + 7일) | **차이 없음 (발견만 앞당김)** — 2026-11-13 세션 96 (`dashboard/first-seen.json` 11-12T20:11Z 회차 + 같은 날 `gsc_report.py`·`link_seen.py`). **발견**: 피드 첫 다운로드 뒤 `URL is unknown` → `Discovered`가 된 글 4편 모두 피드 안 글(`turn-off-ai-in-brave`·`turn-off-gemini-on-android-phone`은 11-06 회차 `discoveredVia` rss.xml만, sitemap.xml 다운로드 11-06 22:41 전. `convert-iphone-video-to-mp4`·`trim-video-without-losing-quality`는 11-11 다운로드 뒤 rss.xml·sitemap.xml), 피드 밖 `URL is unknown` 15편은 7일 내내 그대로. **판정 지표(크롤링·색인)**: 피드 안 미색인 글 0편 / 피드 밖 0편 — 11-06 뒤 사이트 전체 새 크롤링은 이미 색인된 2건(`image-to-text-offline-free` 11-06 08:36, `turn-off-ai-in-chrome` 11-11 06:53)뿐이고 `crawledAt`이 생긴 미색인 글 없음, 색인 17편 그대로 | 피드 구성(최근 변경순 20편)은 Google 지침과 같고 발견 경로가 됨을 확인했으므로 **유지**. 노하우 9는 '가설' 유지(차이 없음 1건) + 우리 데이터 추가. 색인 병목은 발견이 아니라 크롤링 우선순위로 봄(해석) → 새 URL을 늘리기보다 기존 글 통합·품질(콘텐츠 정리) 우선 유지. **판정이 끝나 RSS 피드 구성을 묶어 둘 필요 없음**: 피드 밖 글도 실제 갱신이 있으면 `updatedAt`으로 피드에 올림(콘텐츠 정리 4번부터, 세션 96) |
| V8  | 3      | `gemini-gems-to-skills` | 1차 출처 재확인 갱신(`copy-editing` content refresh): Google FAQ 11-05판의 개인 계정 11-17 읽기 전용·12-17 삭제·18세 미만 나중, 업무·학교 계정 11-17 Settings 이동(구분), 자동 이전에서 빠지는 파일(오디오·영상·옛 Office·압축·GitHub, 100MB 초과 시 큰 파일부터), .docx·.xlsx·.pptx 지원, Drive 파일 출처끼리 다름, 경로 Customize > Skills·Add 버튼. 첫 문단·일정 표·'What doesn't carry over' 표·직접 이전 단계·'Should you move'·FAQ 2개 갱신, 소제목 2곳 첫 문장을 떼어 읽어도 되는 답으로. 예시 Gem 변환을 11-05 규칙으로 다시 실행(.docx 유지, 3/4, 37 KB, skills-ref 0.1.1 Valid) → 그림 2장 교체(일정·변환 결과). 역링크 12개 몰린 문단을 문장·링크 그대로 3문단으로 나눔. 제목·설명 그대로, `updatedAt` 2026-11-04T15:40Z. 변경 전 28일(10-08~11-04) 웹 노출 49·클릭 1·평균 8.4위, 검색어 `where did gems go in gemini` 3회·6.0위, 마지막 크롤링 10-14. **11월은 개인 계정 Gems 종료로 수요가 늘 시기라 노출은 수요 변화와 섞임** → 순위로 판정하고 Trends 상대량을 함께 적음 (기준 11-05, US, 최근 3개월 두 키워드끼리: `gemini gems` 평균 12.6·최근 7개 지점 21.3, `gemini skills` 23.9·39.7. `remove background` 기준으로는 0.2·0.4라 판정 때도 두 키워드끼리 비교). 판정 전 11-17·12-17 일정이 바뀌면 정확성 우선으로 고치고 판정에 표시 | 2026-11-05 | position | 2026-12-03 | **판단 불가 (구조적, 2026-12-07 세션 115)** — `--compare` 결과 노출 부족: 전 10-08~11-04 노출 50·평균 8.4위 / 후 11-06~12-03 노출 11·7.4위 (기준 100회 이상, 대조군 순위 24.0 → 31.4). 이 글은 10-13 발행이라 전 기간 28일 중 22일만 있고, 전·후 기간은 `--changed`로 고정돼 28일 뒤 다시 실행해도 전 기간 노출 50이 그대로(V1·V2와 같은 이유) → 2·3차 판정을 기다리지 않고 닫음. 후 기간 노출은 개인 계정 Gems 종료(11-17 읽기 전용) 시기인데도 줄었음 | 노하우 3 상태 변화 없음(가설) |
| V9  | 9      | 허브 4편 `turn-off-ai-features`·`best-free-pdf-tools`·`free-image-converter-photo-tools`·`microsoft-end-of-support-dates` | **사용자가 Search Console URL 검사 → 색인 생성 요청** (2026-11-17 KST, 원인 진단 실험). 배경: 10-11~10-19 발행 22편 중 17편은 발행 0~4일 안에 크롤링·크롤링 1~2일 안에 색인(크롤링된 글은 17/17 색인)인데, 10-20 이후 발행 36편은 크롤링 0편 — 사이트 쪽 차단 요인 없음(Googlebot UA 200·0.3~0.5초, `index, follow`, 자기 참조 canonical, sitemap·RSS 약 5일마다 다운로드, 색인된 글 재크롤링 SUCCESSFUL). 요청 직후 기준값(11-17 03:17 UTC URL 검사): `best-free-pdf-tools` Discovered(rss.xml·sitemap.xml), 나머지 3편 URL is unknown, 4편 모두 `lastCrawlTime` 없음 | 2026-11-17 | 색인 상태 (URL 검사 `coverageState`·`lastCrawlTime`, `gsc_report.py`·대시보드 회차) | 2026-11-24 (요청 + 7일) | **요청 효과 확인 안 됨 — 4편 중 1편만 ①, 3편은 ③ (2026-11-26 세션 105)**: 요청 + 7일(11-17 → 11-24) URL 검사에서 `microsoft-end-of-support-dates`만 11-22 00:35 UTC 크롤링 → 색인. `turn-off-ai-features`·`best-free-pdf-tools`·`free-image-converter-photo-tools`는 크롤링 기록 없음(11-25 회차도 `Discovered`). 같은 크롤링 묶음(11-21 18:04 ~ 11-22 03:40 UTC, 홈·카테고리 2·글 4)에서 **요청하지 않은 `convert-publisher-file-to-pdf`(11-18 발행)도 11-22 02:34 크롤링 → 색인** — 두 글 모두 11-18 17:16 회차에 RSS·sitemap으로 처음 발견, 11-19 21:36 크롤링에서 링크 처음 보임(대시보드 `first-seen.json`) → 크롤링된 허브 1편도 요청 덕분이라고 볼 수 없음. 크롤링된 새 글은 2/2 색인 → 글 품질이 색인을 막는 신호는 아님(①쪽). 다만 같은 묶음에서 10-12부터 색인돼 있던 `windows-10-esu-extended`가 11-21 20:22 다시 크롤링된 뒤 `Crawled - currently not indexed`로 빠짐(글 1편의 ② 신호) | **결론**: 색인 정체의 주원인은 크롤링 수요 — 새로 발견된 글은 며칠 안에 크롤링되기도 하지만(11-16~11-25 새 글 5편 중 2편), 오래전에 발견된 글은 요청해도 크롤링되지 않음. 색인 요청의 효과는 확인되지 않아 **요청을 늘리지 않음**(README 결정사항 '색인 요청' 그대로 — 바꾸려면 사용자 결정). 외부 신호는 2026-11-09 사용자 결정(외부 홍보 안 함)으로 제외 → 사이트 안 개선만: 허브 갱신 재개(V9 대기 해제), 색인에서 빠진 `windows-10-esu-extended`를 [콘텐츠 정리](clusters.md#콘텐츠-정리-2026-11-01) 9번으로. 판정 규칙:  ① 크롤링되고 색인 → **크롤링 수요 문제 확정**(글 품질은 통과) → 색인 요청을 늘릴지·외부 신호를 만들지 사용자 결정으로 ② 크롤링됐는데 `Crawled - currently not indexed` → **품질 문제** → 콘텐츠 정리·통합 강화 ③ 7일 안에 4편 모두 크롤링 안 됨 → 요청까지 무시되는 상태 → Bing 색인 확인·새 글 중단·주소 수 줄이기 (2026-11-17 사용자 확인: 직접 조치 없음·크롤링 통계 호스트 상태·실제 URL 테스트·Vercel Firewall 모두 문제없음 → 기술 차단·수동 조치는 이미 제외) |
| V10 | 3      | `windows-10-esu-extended` | **색인에서 빠진 글을 '지금 할 일' 상시 글로 전환** ([콘텐츠 정리](clusters.md#콘텐츠-정리-2026-11-01) 9번): 10-12 색인 → 11-21 20:22 UTC 재크롤링 뒤 `Crawled - currently not indexed`. 소식 중심 제목·첫 문단·절 → 등록 확인·Enroll now 누락·등록 방법 중심, 제목·설명 교체, 빌드 표 11월 기준, 본문 그래픽 0 → 3장, `updatedAt` 2026-11-25T19:00Z(RSS 맨 앞·sitemap lastmod). 발행 46일 뒤 변경이라 절차 2의 구조 문제 없음. 변경 전 28일(10-26~11-22) 웹 노출 24·클릭 2·평균 12.7위 → 노출로는 판정 불가(100 미만), 색인 상태로 판정 | 2026-11-26 | 색인 상태 (URL 검사 `coverageState`·`lastCrawlTime`, 대시보드 회차) + 참고로 노출 | 2026-12-24 (배포 + 28일) | 판단 불가 (2026-12-03 주제 통합으로 글 삭제) | 판정 규칙: ① 다시 크롤링되고 색인 → 날짜가 지난 소식형 글은 상시 글로 바꾸면 색인이 돌아옴 → 노하우 3·5 근거, 콘텐츠 정리 7번 전환에도 같은 방식 ② 다시 크롤링됐는데 그대로 미색인 → 글 하나의 문제가 아니라 사이트 신호이거나 허브 `microsoft-end-of-support-dates`와 겹침 → 허브 통합 검토 ③ 28일 안에 다시 크롤링 안 됨 → 판단 불가, 한 번 연장(+28일) |
| V11 | 9      | 사이트 전체 (남긴 23편) | **주제 통합**: AI 통제·프라이버시 밖 39편 삭제(404), 클러스터 2개(`ai-settings`·`offline-ai`)만 남김, 사이트 설명·카테고리 이름 변경, 새 글 주 2편 → 1편, `turn-off-ai-in-chrome`(노출 1위·색인)에서 미색인 브라우저·Android 글 6편으로 본문 링크 추가 ([README 주제 통합](README.md#주제-통합-2026-12-03)). 변경 전: 10-31~12-01 하루 크롤링 요청 평균 약 8건, 색인 25(사이트 전체), 남긴 23편 중 실적 노출이 있는 글 6편, 6개월 노출 918·클릭 19 | 2026-12-03 | Search Console 크롤링 통계(하루 요청 수, 사용자 내보내기) + URL 검사 색인 수(남긴 23편) + 주간 검색 클릭 | 2026-12-31 (배포 + 28일) | **효과 없음 — ① 기각, ②·③ 구분은 크롤링 통계 대기 (2026-12-31 세션 139)**: 남긴 23편 색인 **6 → 6**(같은 6편, 나머지 17편 크롤링 0). 통합 뒤 쓴 새 글 26편은 크롤링 0·색인 0(Discovered 13·unknown 13). 색인된 6편 재크롤링(URL 검사 `lastCrawlTime`, 회차 관측)은 변경 전 11-18~12-02 3회(하루 0.20) → 변경 뒤 12-03~12-30 5회(하루 0.18)로 같음. 확정 4주 클릭 12(11-02~11-29) → 7(11-30~12-27). 크롤링 요청 수는 사용자 내보내기가 있어야 봄 → [user-todos.md](user-todos.md). 한계: 12-04 결정으로 다시 하루 1편이 돼 '발행 감속'은 하루만 적용됨 → 주제 통합의 효과만 본 것 | 관측된 재크롤링이 그대로라 ③(사이트 신뢰·크롤링 수요 문제)에 가까움(해석) → 사용자와 다음 단계 결정. 노하우 9 가설 유지. 판정 규칙: ① 크롤링 요청 증가 + 남긴 글 색인 증가 → 주제 집중·발행 감속이 크롤링 수요를 되살림 → 노하우 9·README 발행 속도 근거 ② 크롤링만 늘고 색인 그대로 → 글 품질·중복 문제 → 개선 세션이 미색인 글을 통합 ③ 둘 다 그대로 → 도메인 신뢰 문제로 보고 사용자와 다음 단계 결정 |

## 재분석

- 분기마다 `python3 -I apps/ad-blog/experiment/tools/blog_patterns.py --cache /tmp/blog-patterns` 실행. 수치가 크게 달라진 항목만 이 문서를 고침
- 재분석 결과가 우리 데이터로 검증된 노하우와 다르면 우리 데이터를 유지하고, 차이를 이 항목에 적음
- README [가설](README.md#가설) H1~H3의 판정 결과도 관련 노하우에 반영

## 근거

| 출처                                                                                                                                                                                                                                                                                                                                                                                                   | 반영한 내용                                                                                                                      |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------- |
| Google [Creating helpful content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)                                                                                                                                                                                                                                                                                     | 과장 없는 제목, 원본 정보·분석, 선호 분량 없음, 날짜만 바꾸는 갱신은 경고 신호                                                   |
| Google [Write high quality reviews](https://developers.google.com/search/docs/specialty/ecommerce/write-high-quality-reviews)                                                                                                                                                                                                                                                                          | 정량 측정, 선택 기준, 대안 비교, 근거 있는 추천                                                                                  |
| Google [Title links](https://developers.google.com/search/docs/appearance/title-link)·[Snippets](https://developers.google.com/search/docs/appearance/snippet)                                                                                                                                                                                                                                         | 제목 재작성 사유, 스니펫은 주로 본문에서 뽑음                                                                                    |
| Google [Discover](https://developers.google.com/search/docs/appearance/google-discover)·[Image SEO](https://developers.google.com/search/docs/appearance/google-images)                                                                                                                                                                                                                                | 가로 1200px 이상 대표 이미지, 글자 위주 이미지와 핵심을 숨기는 제목 금지                                                         |
| Google [Link best practices](https://developers.google.com/search/docs/crawling-indexing/links-crawlable)                                                                                                                                                                                                                                                                                              | 설명형 앵커 텍스트, 모든 글이 다른 글에서 링크되게                                                                               |
| Google [Search Central 변경 기록](https://developers.google.com/search/updates)                                                                                                                                                                                                                                                                                                                        | FAQ 리치 결과는 2026-05-07부터 표시 안 됨                                                                                        |
| [Zyppy 제목 재작성 연구](https://zyppy.com/seo/google-title-rewrites/) (2022, title 80,959개)                                                                                                                                                                                                                                                                                                          | 51~60자 재작성 최소, 60자 초과 76% 이상 재작성, 대괄호 77.6% 재작성                                                              |
| [Backlinko CTR 연구](https://backlinko.com/google-ctr-stats)                                                                                                                                                                                                                                                                                                                                           | 40~60자 제목 CTR 최고, URL과 검색어 일치 시 CTR 45% 높음, 2페이지 이하 클릭 0.63%                                                |
| Google [AI features](https://developers.google.com/search/docs/appearance/ai-features)                                                                                                                                                                                                                                                                                                                 | AI Overviews용 별도 최적화는 필요 없음, 중요한 내용은 텍스트로, 내부 링크                                                        |
| 구성 사례: Zapier [추천 글](https://zapier.com/blog/best-transcription-apps/)·[앱 선정 방식](https://zapier.com/blog/selecting-apps/), How-To Geek [Disable Recall](https://www.howtogeek.com/how-to-disable-recall/), Tom's Guide [iPhone SOS fix](https://www.tomsguide.com/phones/iphones/my-iphone-kept-getting-stuck-in-sos-mode-heres-how-i-finally-fixed-it), [RTINGS](https://www.rtings.com/) | 첫 문장에 테스트 규모와 요약 표, 방법별 소제목과 쉬운 방법 먼저, 지워지는 설정 경고, 같은 조건(test bench) 측정과 방법 변경 표시 |
| [Chromium Dash](https://chromiumdash.appspot.com/schedule)·[Microsoft Learn](https://learn.microsoft.com/en-us/windows/deployment/update/release-cycle)                                                                                                                                                                                                                                                | Chrome·Windows 반복 일정                                                                                                         |
| searchfit-seo 플러그인 스킬 (`content-strategy`·`keyword-clustering`·`internal-linking`·`technical-seo`·`ai-visibility`·`content-brief`) + 우리 Search Console (2026-09-24 ~ 10-22) | 노하우 8·9, 클러스터 맵·우선순위 매트릭스, 브리프 형식, AI 답변 인용 규칙, 개선 세션·주간 SEO 점검 (2026-10-22) |
