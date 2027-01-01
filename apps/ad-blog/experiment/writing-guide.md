# ToolProof 글쓰기 가이드

글 작성·수정 시 이 기준을 따릅니다. 새로 알게 된 규칙(성과 데이터로 확인된 것 포함)은 이 문서에 추가합니다. 대형 블로그 분석에서 뽑은 트래픽 노하우(채널별 제목, 허브 글, 반복 일정, 이미지 수 등)와 근거는 [traffic-playbook.md](traffic-playbook.md)에 있습니다.

## 블로그 강의 스킬 규칙 (2026-12-04, 우선 적용)

사용자 결정("빼지 말고 있는 대로")으로 `blog-revenue-playbook` 스킬 방법을 Google·Bing 기준으로 전부 씁니다. **아래 규칙이 이 문서의 다른 규칙과 충돌하면 아래가 우선**입니다 (README 결정사항 '블로그 강의 스킬 전면 적용', 분류 근거 [adsense-audit-2026-12.md](adsense-audit-2026-12.md#블로그-강의-스킬-팁-분류)).

- **분량·공개 시각**: 하루 1편 (매일 02시 일반 세션). `createdAt`은 `session_start.py`가 출력한 값(그날 07:00~22:59 KST 임의 시각)을 그대로 씀 → 빌드는 지난 `createdAt`만 내보내고, 매시간 `scheduled-publish.yml`이 재배포해 그 시각 뒤 1시간 안에 공개. 매일 공개 시각이 달라야 함(사용자 결정). `updatedAt`도 같은 값
- **주제 (AdSense 승인 전)**: 상업적인 글보다 **전문 정보 글** 우선 — AI 기능·앱이 데이터를 어떻게 다루는지, 설정이 실제로 무엇을 바꾸는지, 방식 간 차이(온디바이스·클라우드 등)를 1차 문서로 설명. 행동 유발형(다운로드·바로가기·가입)·오타·사이트 주소 키워드 글은 승인 뒤 (2026-12-04 사용자 결정)
- **제목**: 주 검색어(자동완성·연관 검색어 조합) 그대로. 포커스 키워드 = 제목. 사이트 주소 키워드면 `Google My Activity https://myactivity.google.com/` 형식
- **행동 링크**: 공식 신청·다운로드·설정 페이지 링크를 첫 소제목 전에 굵게 한 줄(`**Open the setting: [myactivity.google.com/product/gemini](…)**`). 링크 주소는 직접 열어 확인. 광고 문구·광고처럼 보이는 모양은 쓰지 않음(AdSense 정책)
- **이미지**: 공식 페이지·설정 화면 캡처 3장 정도. alt는 `{주 검색어} image 1`, `{주 검색어} image 2` … (영어). 대표 이미지는 AI 생성(1장 약 47분), 공개 시각 전에 못 만들면 frontmatter 없이 제목 자동 썸네일 (발행 전 점검은 `prepublish_check.py --slug {slug} --build --no-hero`)
- **스키마**: `## FAQ` 절이 있으면 FAQPage JSON-LD가 자동으로 붙음 → 모든 글에 실제 하위 검색어로 FAQ 2~5개. Article은 `BlogPosting`으로 이미 붙음. Review 스키마는 실제로 평가한 글이 아니면 넣지 않음
- **AI 글쓰기**: 초안은 AI로 빠르게 쓰되 메뉴 이름·주소·날짜는 1차 출처로 확인(스킬도 "내용이 틀리면 직접 고침", "홈페이지 주소는 직접 들어가 확인"). 남의 기사 문장을 재각색·번역해 붙이지 않음(저작권)
- **시험·캡처 (2026-12-04 사용자 결정)**: 클라우드 세션에서 `agent-browser` 스킬로 공개 페이지·로그인 없는 설정 화면·웹 도구를 직접 실행하고 캡처. 개인 계정·Windows 앱·iPhone 화면은 1차 문서 기준이라고 본문에 밝힘. 작성자는 `ToolProof`
- **변하지 않는 것**: 비개발자 방법만, 가상 체험담·지어낸 수치 금지, "we tested"는 직접 실행한 것만

## 작성 전 브리프

쓰기 전에 `tests/{slug}/factcheck.md` 맨 위에 아래 브리프를 씁니다 (2026-10-22, searchfit-seo `content-brief` 형식을 우리 규칙에 맞춰 줄임). 발행 후 Search Console의 실제 검색어·순위와 비교하는 기준이 됩니다.

| 항목 | 정하는 법 |
| --- | --- |
| 클러스터·역할 | [clusters.md](clusters.md)의 클러스터 ID와 역할(허브·상시 글·뉴스 칼럼). 어디에도 안 맞으면 README 주제 선정 기준 7번 |
| 주 검색어 | `demand_check.py suggest` 결과 중 자동완성 3곳(Google·Bing·YouTube)에 나오는 **가장 구체적인 변형** (`turn off copilot`보다 `turn off copilot in word`). 근거(자동완성 출처, Trends 상대량)를 함께 적음 |
| 하위 검색어 | 3~8개. 소제목·FAQ로 다룰 것 |
| 키워드 6종 | (2026-12-04 사용자 결정, 블로그 강의 스킬 전면 적용 → README 결정사항) 주제마다 **메인·서브(자동완성·연관 아래쪽)·오타·동의어(turn off·disable·remove·get rid of)·사이트 주소(`https://www.…/` 형식, 설정 주소 `myactivity.google.com/product/gemini` 등)·미래(다음 판 iOS 27.3·Chrome 160)** + 관련 질문(Google·Bing 'People also ask')을 `demand_check.py suggest`로 찾아 **각각 따로 글로** 씀. 브리프에 이 글이 몇 번째 변형인지 적음 |
| 검색 의도 | 정보형(How-to·Fix·설명) / 비교형(vs·best·alternative) / 뉴스. 의도에 맞는 글 유형([글 유형](#글-유형))을 고름 |
| 채널 | 검색형 / 피드형 ([traffic-playbook.md](traffic-playbook.md) 1번). 뉴스 칼럼은 피드형 |
| 상위 결과 | WebSearch로 주 검색어 상위 5개의 유형(도구 사이트·대형 매체·공식 문서·포럼·작은 블로그)과 공통으로 다루는 것·빠진 것. 5개가 모두 도구 사이트·공식 문서면 더 구체적인 변형으로 바꿈 |
| 차별점 | 1가지 이상: 직접 측정값, 최신 버전의 실제 메뉴 이름, 해 봤지만 안 된 방법, 무료·유료 경계. 뉴스 칼럼은 독창 요소. 차별점이 없으면 다른 주제로 바꿈 |
| 내부 링크 계획 | 나가는 링크: 허브(있으면) + 같은 클러스터 글. 받는 링크: 이미 색인된 같은 클러스터 글 1개 이상에서 어느 문단에 링크할지 ([링크](#링크)) |
| 개요 | `##` 소제목 목록 (소제목마다 첫 문장이 답이 되게) |
| 이미지 | 대표 이미지 장면 + 본문 이미지 3장 이상 계획 |

- **검증 유형** (2026-11-06, README 가설 H3): 브리프 바로 위(제목 다음 줄)에 `- 검증 유형 (가설 H3): **검증형** — 근거 한 줄`. 값은 셋 중 하나 — **검증형**: 글의 핵심 답(측정값·비교·단계)을 컨테이너에서 독자의 방법(앱·웹 서비스·설정 화면)을 직접 실행해 얻음, 본문에 `How we tested`/`What we tested` / **일부**: 핵심은 1차 출처 문서 대조이고 직접 실행 결과는 일부(메뉴 이름 확인 한 화면 등) / **조사형**: 문서 대조만 (도움말 페이지 렌더링·캡처는 실행으로 치지 않음). 발행 뒤 직접 측정을 더하거나 빼서 유형이 바뀌면 값을 고치고 같은 줄에 `YYYY-MM-DD부터`를 적음 (예: `image-to-text-offline-free`). `dashboard_data.py`가 이 줄을 읽어 글별 `verifyType`·`verifyTypeSince`로 쌓음. 근거 문장에는 콜론과 다른 굵은 글씨를 쓰지 않음 (같은 파일의 뉴스 유형 줄 읽기와 섞이지 않게)
- **주 검색어 줄** (2026-11-06, README 가설 H6): 검증 유형 줄 바로 아래에 ``- 주 검색어 (가설 H6): `turn off gemini on android phone` — 브리프 주 검색어``. 백틱 안은 브리프 표의 주 검색어와 같은 문자열 하나 (하위 검색어·괄호 설명은 넣지 않음). 발행 세션은 이 줄을 쓴 뒤 `python3 -I apps/ad-blog/experiment/tools/keyword_trends.py`를 실행해 그 검색어의 Trends 상대량(미국 최근 3개월, 기준 `remove background` 최고점 = 100)을 `dashboard/keyword-trends.json`에 더하고 같은 PR에 커밋 → `dashboard_data.py`가 글별 `keyword`(롱테일 5 미만·상위 5 이상)로 쌓음. 발행 뒤 제목·주 검색어를 바꿔도 이 줄은 발행 때 값으로 둠 (H6은 발행 4주 노출로 판정)

## 독자와 문체

- 독자: 기술에 익숙하지 않은 일반 사용자 (개발자 아님). 미국 영어 철자·날짜 표기
- **비개발자가 쓸 수 있는 방법만 씀** (2026-10-17 사용자 결정): OS 내장 기능, 설정 메뉴, 무료 GUI 앱(설치 파일·앱 스토어로 설치), 웹 서비스. 아래 방법은 본문·요약 표·FAQ 어디에도 쓰지 않음 ("고급 사용자용" 섹션으로도 넣지 않음)
  - 명령줄: 터미널·명령 프롬프트·PowerShell에 입력하는 명령, 명령어 코드 블록
  - 코드: Python 등 프로그래밍 언어, 라이브러리
  - 개발자용 설치: 패키지 관리자(Homebrew·pip·npm·winget·apt), 소스 빌드, 환경 변수·PATH 설정
  - 명령줄로만 쓰는 도구 (예: FFmpeg·Ghostscript·qpdf·pdftoppm·img2pdf·OCRmyPDF 명령)
- 레지스트리 편집기·그룹 정책 편집기처럼 OS에 내장된 GUI 도구는 화면 단계로 따라 할 수 있을 때만 쓰고, 영향이 큰 방법이므로 뒤쪽에 경고와 함께 둠. 명령 입력이 필요하면 쓰지 않음
- 전문 용어(DPI, bitrate, OCR, 색 프로필 등)는 처음 나올 때 쉬운 말로 한 번 풀이. 독자가 고르거나 따라 하는 데 필요 없는 용어·도구 버전 목록은 `How we tested`에만 둠
- 2인칭(you)으로 바로 할 일을 말함. 브랜드 1인칭은 `we`
- 첫 2~3문장 안에 답을 줌 (검색 의도를 바로 충족). 배경 설명은 뒤로
- 짧은 문장, 단계는 번호 목록, 메뉴 경로는 **Settings > Personalization > Memory**처럼 굵게
- 금지: 과장·낚시 제목, 이모지, 군더더기 도입("In today's fast-paced world…"), "In conclusion", "delve", "game-changer", 같은 말 반복, 키워드 반복 삽입

## 정확성 (가장 중요)

- 모든 사실(기능, 메뉴 경로, 가격, 한도, 출시일, 지원 국가)은 **이번 세션에서 직접 연 1차 출처**로 확인. 기억에 의존하지 않음
- 확인한 출처는 본문에 링크 (공식 문서·릴리스 노트·가격 페이지 우선, 언론 기사는 보조)
- 직접 실행한 내용만 "we tested / we ran"으로 표현하고, 환경(OS·버전·날짜)을 적음
- 직접 확인하지 못한 단계는 "According to [공식 문서]"처럼 출처를 밝힘
- 가상 인물·경력·사용 기간·체험담·인용문을 만들지 않음 ("I've used it for months" 금지)
- 가격·한도·지역처럼 자주 바뀌는 정보는 "as of {Month YYYY}"로 시점 표시
- 확인되지 않은 루머·유출 정보는 쓰지 않음
- 연 1차 출처는 `tests/{slug}/source-*.txt`로 원문을 저장하고, 본문이 인용한 문장이 파일 안에 있는지 확인 (접힌 단락·동적 로딩으로 빠지기 쉬움). 다음 세션이 같은 URL을 다시 받아 diff하면 바뀐 문장만 찾을 수 있음 (2026-10-27 세션 56·57: Apple·Microsoft 문서 개정 확인). 파일 첫 두 줄에 `# 가져온 시각: {ISO 시각}`·`# 원본: {URL}` 머리말을 넣고 Chromium으로 렌더링한 본문을 저장해야 `tools/source_diff.cjs`가 자동으로 다시 비교함 (`tests/turn-off-gemini-apps-activity/render.cjs` 형식. curl로 받은 HTML 추출본은 메뉴·스크립트 글자가 섞여 비교가 흔들림, 2026-11-08 세션 90)
- Microsoft Learn·Microsoft Support 문서는 `render.cjs`(첫 `article` 선택)로 받으면 상단 배너만 저장되고 표의 버전별 기록은 접힌 `details` 안에 있음 → `main`을 고르고 `details`를 펼치는 `tests/windows-11-24h2-end-of-support/render-main.cjs`로 받고, 저장한 사본 크기(수백 자면 실패)를 확인 (2026-11-11 세션 94)
- 순차 배포(progressive rollout) 기능은 직접 실행한 사본에 없을 수 있음: 화면에 없으면 "우리 사본에는 없었다"고 쓰고, 그 기능의 메뉴·단계는 직접 본 근거(확인 창 목록 등)나 1차 출처 문장으로만 쓰고 화면으로 확인한 것처럼 쓰지 않음 (2026-10-28 세션 62: Firefox 159 Smart Window는 새 프로필에서 꺼져 있어 AI controls에 행이 없었지만 차단 확인 창 목록에는 있었음)
- 웹 도구의 화면 문구는 문서(GitHub 문서·도움말)에 적힌 문구보다 직접 올려 본 결과를 씀: 서비스가 바뀌어도 문서는 남아 있음 (2026-10-29 세션 65: Inspect 문서의 "No Content Credential"이 지금 화면에서는 "We couldn't verify how this was made", 테스트 인증서 경고 문구는 Inspect가 아니라 Verify 문구였음)
- Windows 월간 업데이트 기능은 버전별 KB 문서를 각각 열어 대조: 같은 날 같은 "preview"라도 버전마다 KB가 다르고 기능 목록이 다름 (2026-10-30 세션 67: 25H2·26H2 KB5127936에는 새 오른쪽 클릭 메뉴가 있고 26H1 KB5127653에는 없음). 새 기능이 "Gradual rollout" 단락에 있으면 설치해도 바로 안 보일 수 있다고 씀
- 설정 스위치 글은 스위치 이름만 믿지 않고, 같은 시험 페이지에서 진입점(툴바 버튼·오른쪽 클릭 메뉴·텍스트 선택 메뉴·단축키·글 입력 칸 메뉴)을 끄기 전후로 비교해 실제로 사라지는 것과 남는 것을 씀. 설정을 바꾼 뒤 브라우저를 다시 열어 유지되는지도 확인 (2026-10-30 세션 69: Edge 156의 "Show Copilot button in toolbar"는 메뉴 항목·미니 메뉴 아이콘·단축키까지 숨겼고, "Use writing assistance"를 꺼도 Help me rewrite는 남음)
- 웹 서비스 설정 글은 설정이 **어디에 저장되는지**(계정·쿠키·브라우저 저장소) 확인하고, 쿠키가 없는 새 프로필에서 설정이 남는지 봄. 쿠키에 저장되면 쿠키 삭제·비공개 창·다른 기기에서 기본값으로 돌아간다고 쓰고, 남는 방법(전용 주소·확장·브라우저 기본 검색 등)을 먼저 둠 (2026-11-02 세션 71: DuckDuckGo AI 설정 4개는 1년짜리 쿠키라 새 프로필에서 모두 기본값으로 돌아옴, 홈 창의 Search Only는 토글만 숨김). 서비스가 자동화 브라우저를 막으면(418 등) 우회하지 않고 그 화면은 1차 출처 문장으로만 쓰며 How we tested에 밝힘
- 도구가 "화질 손실 없음"·"재인코딩 없음"을 내세우면 문구를 옮기지 말고 결과 파일을 원본과 비교해 확인: 디코딩한 프레임의 MD5가 원본과 같은 비율, 다르면 PSNR·SSIM (`tests/trim-video-without-losing-quality/analyze.py`). 2026-11-09 세션 91: "no re-encoding"을 내세운 Storrito가 우리 시험에서 같은 프레임 0%, 가장 많이 쓰이는 123apps는 기본값이 재인코딩. 시험한 브라우저·버전을 함께 쓰고 다른 환경에서 다를 수 있으면 단정하지 않음
- **지원 종료 뒤 '정말 업데이트가 끊겼는지'는 공지가 아니라 업데이트 기록으로 확인** (2026-11-14 세션 96): Microsoft의 Office 2021 지원 종료 공지는 "no security fixes"인데, 종료 다음 달 [Office 보안 릴리스 노트](https://learn.microsoft.com/en-us/officeupdates/microsoft365-apps-security-updates)에 Office 2021 Retail·LTSC 2021 빌드가 있었고 MSRC 월간 데이터(`api.msrc.microsoft.com/cvrf/v3.0/cvrf/{YYYY-Mon}`, JSON, curl로 열림)에도 수정 빌드가 있었음. 같은 노트의 과거 달을 보면 Office 2019 소매판은 종료 직후 빠졌고 볼륨 라이선스판은 13개월째 계속('sole discretion') → 종료 글·전환 글은 공지 문장만 옮기지 말고 종료일 뒤 첫 월간 기록(Windows는 KB 'Applies To', Office는 보안 릴리스 노트·MSRC 제품 목록)을 열어 실제로 빠졌는지 확인하고, 다른 결과면 두 사실을 나란히 씀 (`tests/office-2021-end-of-support/security_notes_presence.py`·`msrc_cvrf_office.py`)
- **지원 종료 날짜는 연도별 목록이 아니라 판별 페이지로 확인하고, Microsoft 문서끼리 대조** (2026-11-17 세션 99, 허브 `microsoft-end-of-support-dates`): Microsoft "Ending Support in 2027" 목록에는 Enterprise·Education 24H2만 있고 같은 날(2027-10-12) 끝나는 Windows 11 Home·Pro 25H2·소비자 Windows 10 ESU가 없었음. 같은 26H2 Home·Pro 종료일도 수명 주기 제품 페이지는 Oct 9, 2028(월), Windows 11 release information은 2028-10-10(둘째 화요일)로 하루 다름 → 날짜는 판별 제품 페이지·release information·ESU 페이지에서 읽고, 둘이 다르면 월간 업데이트가 나오는 둘째 화요일 쪽을 쓰고 차이를 본문 How we checked에 밝힘. '마감 뒤 정말 끊겼는지'는 다음 달 업데이트 KB의 Applies To 줄로 확인 (KB5132061은 '24H2 Enterprise and Education'만 적어 Home·Pro가 빠진 것을 바로 보여 줌)
- **목록 개수는 스크립트로 머리글·빈 줄을 빼고 셈** (2026-11-15 세션 97): 렌더링 본문 줄 수를 그대로 세면 지역 머리글(Americas 등)이 섞임 — 2026-10-24 글의 'Personal Intelligence 지원 194개국'은 머리글 3줄을 함께 센 값이었고 실제 191곳(통합 때 본문 정정). 개수를 본문에 쓰면 세는 스크립트와 결과를 사실 확인표에 남김
- **렌더링 본문에 없는 문단은 원문 HTML로 다시 확인** (2026-11-15 세션 97): Google 블로그 2017 Gmail 글의 'Update, October 16, 2026' 문단은 `render.cjs` 본문에서 빠지고 curl 원문 HTML에만 있었음. 접힌 갱신 문단·각주가 렌더링에서 빠질 수 있으므로 '문단이 사라졌다'고 쓰기 전에 원문을 grep. 같은 회사 도움말끼리도 바뀌는 시기가 달라(Gemini 연결 도움말은 웹 메뉴 **Settings**, 같은 날 Gemini Apps Activity 도움말은 **Settings & help**) 경로가 엇갈리면 바뀌지 않는 주소(예: myactivity.google.com/product/gemini)로 안내
- **종료·이전된 서비스는 옛 주소가 어디로 가는지와 새 운영사 문서로 다시 확인** (2026-12-03 세션 109): remove.bg는 종료 뒤 FAQ가 사라지고 `/faq`가 Canva 도움말로 301 → 옛 FAQ에만 있던 문장(Photoshop 플러그인·Affinity)은 다시 확인할 수 없어 뺐고, 리디렉트는 curl 헤더(`location`)로 기록. 같은 회사 문서끼리 무료 조건이 다르면(Canva 기능 페이지 'limited number of free high-resolution downloads' vs 도움말 'included with paid plans') 둘을 출처와 함께 나란히 쓰고, 자동화 브라우저에서 결과가 안 뜬 도구는 점수 대신 그 사실만 씀
- **기기가 없을 때 최신 설정 화면 문구는 통신사 기기 도움말의 단계 그림으로 확인할 수 있음** (2026-12-05 세션 113): AT&T device-support(`att.com/device-support/article/{id}/samsung/{기종}/`)는 기종별로 실제 설정 화면 그림을 단계마다 보여 줌(Galaxy S26 Ultra Galaxy AI 화면의 'Process data only on device' 설명·꺼진 기본값). 그림이라 HTML 글자가 없으므로 Playwright 3배 캡처로 판독하고 사실 확인표에 '판독'으로 적으며, 본문에는 "AT&T's step-by-step help shows"처럼 출처를 밝힘. 캡처를 본문에 쓸 때는 AT&T 로고 머리글을 잘라 냄. news.samsung.com은 Chromium이 막혀(upstream request failed) curl 추출(`tests/galaxy-ai-process-data-on-device/curl_text.py`)로 사본을 저장
- **Samsung 도움말은 지역판마다 다루는 절차가 다름** (2026-12-10 세션 118): 'Now brief를 잠금 화면에서 빼기' 절차는 Samsung Colombia(스페인어)에만 있고 같은 주소의 영어판은 미국·영국·캐나다 등 9개 지역 모두 404였음 → 미국판에 없으면 지역판을 찾고 본문에 'Samsung's Colombia support page (in Spanish)'처럼 지역·언어를 밝힘. 뉴스룸 기사도 같은 제목의 US·global 주소가 404이고 Canada판만 열린 경우가 있음. Samsung 문서끼리 범위가 엇갈리면(2025 뉴스룸 각주 'Personal Data Engine은 Samsung 기본 앱 전용' vs 2026 Now nudge 도움말 'Samsung and third-party apps') 두 문장을 나란히 씀. US 도움말의 접힌 절은 `h2`의 `.article-accordian-main-split` 단위로, 고정 위치 요소(배경막)를 숨긴 뒤 2배 캡처 (`tests/turn-off-galaxy-ai/capture.cjs`)
- **브라우저 확장의 설정 이름·기본값은 확장 패키지의 설정 파일로 확인할 수 있음** (2026-12-07 세션 115): Chrome Web Store 업데이트 서버에서 받은 CRX를 풀면 Adobe Acrobat 확장 26.11.2.0은 `dist/preferences-config.json`에 탭·항목·저장 키·기본값·보이는 조건을, `_locales/en/messages.json`에 화면 문구를 담고 있었음(`tests/turn-off-ai-assistant-adobe-acrobat/extension_prefs.py`). 확장을 Chromium에서 실행하는 명령은 자동 권한 검사에 거부됐으므로 우회하지 않고, 본문에는 "read from the extension's settings file, didn't run it"과 '계정·지역에 따라 일부 항목만 보임'을 밝힘. 받은 CRX의 판·SHA-256을 기록
- **Adobe 도움말(helpx.adobe.com)·adobe.com은 브라우저 User-Agent에 Akamai 'Access Denied'** (2026-12-07 세션 115): headless Chromium과 Chrome UA를 붙인 curl은 403, 기본 curl은 200 → `tests/turn-off-ai-assistant-adobe-acrobat/curl_text.py`(h1부터 본문, 접힌 질문 `spectrum-accordion-item data-label` 포함)로 사본 저장. `extlink_check.py`는 브라우저 UA라 Adobe 링크를 '확인 불가 403'으로 보여 주므로 기본 curl 상태 코드를 따로 확인. 도움말 그림(설정 화면)은 판독에만 쓰고 사실 확인표에 '판독'으로 적음
- **Claude 도움말(support.claude.com)·Privacy Center(privacy.claude.com)·claude.com 변경 기록은 Playwright Chromium으로 열리고, claude.ai 설정 주소는 403** (2026-12-08 세션 116): 사본은 `render.cjs`로 저장하고, 행동 링크는 도움말 원문이 'Settings > Your Claude'에 건 href(`claude.ai/settings/personalization`)를 그대로 씀. 옛 주소(privacy.anthropic.com·support.anthropic.com·anthropic.com/news/memory)는 claude.com 쪽으로 이동. 변경 기록 목록의 필터는 자동으로 못 누르므로 항목 주소(`claude.com/changelog/{slug}`)를 HTML에서 찾아 따로 렌더링(`tests/turn-off-claude-memory/changelog.cjs`·`render-page.cjs`). 메모리처럼 저장 방식이 바뀐 기능은 삭제 규칙도 바뀔 수 있음(매일 요약 시절엔 채팅을 지우면 메모리에서도 빠졌지만 2026-07-10 항목형부터는 남음) → 도움말의 새·옛 절을 모두 읽고 변경 기록 날짜로 '언제부터'를 씀. 2026-12-09 세션 117: 시크릿 도움말의 **단축키(Use incognito ⇧⌘I)는 그림 속 툴팁에만** 있었음 → 'shortcut' 하위 검색어는 도움말 그림을 2배 캡처로 판독해 답하고 사실 확인표에 '판독', 그림이 Mac 키만 보여 주면 Windows 키를 짐작해 쓰지 않음. 보관·학습 예외는 **소비자·업무용 Privacy Center 문서를 함께** 열어 대조(소비자 보관 문서는 시크릿을 플래그 예외에서 따로 언급하지 않고, 업무용 문서는 'deleted within 30 days unless flagged'로 명시) — 한쪽에만 있는 예외는 두 문장을 나란히 쓰고 '적지 않음'으로만 씀
- **Microsoft Copilot 문서는 개인 계정·업무 계정·옛 앱·관리자 문서를 함께 읽음** (2026-12-11 세션 119): 소비자 Copilot 메모리 도움말의 옛 topic 주소가 업무 계정 쪽 'Microsoft Copilot'(옛 Microsoft 365 Copilot) 문서로 합쳐졌고, 개인 계정 경로(Settings > Personalization)는 'Microsoft Copilot for individuals' 묶음 문서에만 있음. 2026-08-18 새 앱 전의 문서는 '옛 앱 전용' 배너를 달고 그대로 검색되며 내용이 반대일 수 있음(옛 앱: 메모리를 끄면 잊음, 새 앱: 끄면 남음). 보관·삭제 시점(채팅 모두 삭제 7일·Chat history 끄기 30일·Purview 보관 정책 미적용)은 사용자 도움말이 아니라 Microsoft Learn 관리자 문서에만 있었음 → 메모리·기록 글은 묶음 문서의 왼쪽 목차(overview·privacy controls·activity history)를 모두 열고 관리자 문서까지 대조. 12-04 `opt-out-of-ai-training`은 privacy controls만 읽어 activity history의 '기초 모델 학습에 안 씀' 문장을 놓쳤음(세션 119 정정). Support·Learn 절 캡처는 `article`이 아니라 `main` 폭으로 (`tests/microsoft-copilot-memory/capture.cjs`)
- **이름을 바꾼 기능은 제목·첫 문장에 옛 이름(검색어), 단계에는 지금 화면 이름** (2026-12-12 세션 120): Zoom은 2026-06 AI Companion 이름을 없애(블로그 06-24·개발자 변경 기록 07-02) 웹 포털 탭이 **Zoom AI**, 회의 버튼이 **Start/Stop Zoom AI**로 바뀌었지만 검색어는 여전히 'zoom ai companion'이고 상위 결과(Zoom Community 포럼)는 옛 탭 이름을 안내함. 바뀐 근거는 날짜가 있는 1차 문서 2개 이상 + 회사 기술 문서의 '(previously named …)' 같은 문장으로 확인하고, 옛 이름이 남은 곳(설정 주소 `tab=aicompanion`)도 적음. 개인정보 문장의 예외(`unless authorized through your account settings`)는 링크를 따라가 실제 범위를 확인(Zoom은 Contact Center·Virtual Agent 전용 관리자 스위치). support.zoom.com(ServiceNow)은 Playwright `render.cjs`로 열리고, library.zoom.com은 펼치기 클릭이 옆 메뉴를 눌러 다른 쪽으로 이동하므로 클릭 없는 `tests/turn-off-zoom-ai-companion/render-lib.cjs`로 저장(쪽 주소 끝에 `.md`를 붙이면 마크다운 원문도 curl로 받음). `extlink_check.py`는 ServiceNow 문서 제목을 다른 글 제목으로 읽을 때가 있어(KB0077463 → 'Joining a Zoom meeting') 제목은 렌더링 사본으로 확인
- **제3자 회의 봇(AI 노트 앱) 글은 '누가 데려왔나'로 나눠 쓰고, 봇 회사 문서와 회의 앱 문서를 함께 대조** (2026-12-13 세션 121): Otter Notetaker는 주인의 설정(자동 참여·자동 공유)을 따르므로 참가자·호스트의 Otter 설정으로는 막을 수 없고, 막는 지점은 회의 앱 쪽(대기실·녹화 요청·로그인 필요)에 있음. 봇 회사의 '설정 안내' 문서가 오히려 차단 방법을 알려 줌 — Otter Zoom 설정 문서는 호스트가 Zoom을 Otter에 연결하고 외부 참가자 녹화 요청 '자동 승인'을 켜면 **다른 사람의 Notetaker도 묻지 않고 녹음**한다고 적었고, 문제 해결 문서는 호스트가 거절하면 'Host denied recording access'로 즉시 퇴장한다고 적음 → 차단 글은 봇 회사의 설치·문제 해결 문서를 거꾸로 읽고, 설정 이름은 회의 앱 지원 문서(Zoom KB0063640)로 확인. Zendesk 기반 도움말(help.otter.ai 등)이 봇 확인 화면이면 같은 도메인의 공개 Help Center API(`/api/v2/help_center/en-us/articles/{id}.json`)로 본문·갱신일을 받아 사본으로 저장하고(`tests/remove-otter-ai-from-zoom/otter_help.py`), 도움말 그림은 본문에 쓰지 않음. 본문 링크는 `html_url`을 쓰되 `extlink_check.py`에는 '확인 불가 403'으로 나옴
- **Google 도움말은 플랫폼 탭마다 메뉴 이름이 다를 수 있으니 탭끼리 diff** (2026-12-14 세션 122): Google Photos 'Use Ask Photos'(15318661)의 Android 탭은 **Photos settings**, iPhone 탭은 **Google Photos settings**로 시작하고, Computer 탭은 'Ask Photos isn't available on web'뿐이었음 → `&co=GENIE.Platform%3DAndroid`·`%3DiOS` 사본을 따로 저장해 diff하고 다른 이름은 본문에 둘 다 씀. 'AI 끄기' 글의 차별점은 개인정보 허브의 '추론'·'피드백에 붙는 정보' 문장(Photos 허브: 상위 얼굴 그룹의 나이·장소 추정, 피드백에 사진 시각·위치·얼굴·AI 설명 목록)에서 나옴. 마스터 스위치가 덮는 범위는 기능별 도움말에서 Gemini 요구 문장이 어느 절에 있는지로 가름(편집 도움말은 'Make edits with Ask Photos' 절에만 → Magic Eraser·Auto frame은 별도). 도움말 캡처의 앱 아이콘(로고)은 가림 (`tests/turn-off-gemini-in-google-photos/charts.py` `mask_app_icons`, 접힌 절은 `capture.cjs`가 `a.zippy`를 펼침)
- **같은 이름의 기능이 다른 제품군에도 있으면 그 기기 판 1차 문서도 열어 나눠 씀** (2026-12-15 세션 123): 'Now brief'는 Galaxy 폰의 Galaxy AI 기능이면서 Samsung TV·모니터의 화면 꺼짐 정보 화면(사람 감지·'Hi Bixby'로 켜짐)이기도 했고, 같은 TV 기능이 2024 TV·영국 2025 TV 문서에서는 'Daily Board'였음. 자동완성 하위 검색어에 다른 기기(`now brief samsung tv` 3곳)가 나오면 그 기기의 지원 문서를 지역판까지 찾아 설정 경로·트리거·보여 주는 정보를 따로 절로 쓰고, '같은 이름이지만 설정은 따로'를 FAQ로 밝힘. 도움말 단계 그림에 영화 포스터·스트리밍 로고 같은 남의 저작물이 섞이면 글자 부분만 잘라 씀(`tests/turn-off-now-brief/charts.py` `stack`). Samsung 지역판의 옛 아코디언(캐나다·영국)은 `render.cjs` 본문에 접힌 절이 안 나와 `curl_text.py`(시작·끝 표식)로, US 아코디언 캡처는 `capture-section.cjs`(h2 절 펼침)로
- **'끌 수 없는' AI는 '누가 무엇을 읽나'를 경로별로 나누고, 한 문서의 예외 문장을 다른 문서에서 찾음** (2026-12-16 세션 124): WhatsApp Help Center의 Meta AI 문서들은 같은 문장('Meta는 @Meta AI 언급·공유한 메시지만 읽음')을 되풀이하지만, 그룹 추가 문서에만 'Meta can read new messages sent in the group'(멤버로 추가되면 새 메시지 전부)이, 비즈니스 메시징 문서에만 'AI from Meta'가 고객 채팅을 받고 종단 간 암호화로 보지 않는다는 문장이 있었음 → 개인정보 글은 대표 문서의 안심 문장만 옮기지 말고 같은 Help Center의 그룹·비즈니스·검색 문서를 모두 열어 예외를 표로 나눔. faq.whatsapp.com은 Playwright `render.cjs`로 열리고(`extlink_check.py`는 400 '확인 불가'), 문서 번호는 왼쪽 목차를 누르는 `navlinks.cjs`·본문 링크·Help Center 검색(`/search/?query=`)으로 찾으며, 플랫폼 탭은 `?cms_platform=android`·`iphone`·`web`·`windows`를 따로 저장해 diff(Restricted chat 1:1 경로가 Android '⋮ > View contact', iPhone '이름 탭'으로 다름). 설정 화면 그림이 도움말에 있으면 2배 캡처로 판독해 쓰고 사실 확인표에 '판독'. about.fb.com 뉴스룸은 Chromium 렌더링이 메뉴 클릭으로 다른 사이트로 이동해 WordPress 공개 API(`/wp-json/wp/v2/posts/{번호}`, 응답 헤더 `link`에 번호)로 받음 (`tests/turn-off-meta-ai-whatsapp/wp_post.py`·`capture.cjs`)
- **AI 기능을 '끄는' 글은 그 기능이 켜 놓은 다른 설정이 끈 뒤에도 남는지 찾음** (2026-12-17 세션 125): Amazon은 Alexa+에 가입할 때 Follow-Up Mode(응답 뒤 약 8초 더 듣고 클라우드로 보냄)를 켜는데, 취소 문서는 'goes back to the original Alexa with Follow Up Mode turned on', 기기 FAQ는 'If you leave Alexa+, Follow Up Mode will remain on'이라고 따로 적었음. 상위 결과(2026-01 자동 업그레이드 기사)는 되돌리는 명령 한 줄만 다룸 → 끄기 글은 '가입·켜기 때 바뀌는 것' 문장(설정 도움말·개인정보 FAQ)을 먼저 모으고, 끄기 문서와 대조해 '돌아오는 것·켜진 채 남는 것·저장된 채 남는 것'으로 나눔. 같은 회사 문서끼리 무료 범위가 엇갈리면(Alexa+ 설정 도움말 'no free experience … (Echo and Fire TV)' vs 2026-08-19 발표·요금 페이지 'Fire TV 무료') 두 문장을 나란히 쓰고, 되돌리는 방법이 문서에 없는 기기(Fire TV 자동 업그레이드)는 '찾지 못함'으로만 씀. amazon.com 고객센터(`/gp/help/customer/display.html?nodeId=…`)는 Playwright Chromium으로 열리지만 **같은 브라우저로 연달아 열면 두 번째부터 'Page Not Found'** → 문서마다 브라우저를 새로 띄우고 몇 초 쉼(`tests/turn-off-alexa-plus/render-amz.cjs`, 본문 `.help-service-content`). 캡처는 `article.help-content`만 2배로 찍어 머리글 Amazon 로고를 빼고, 단계 속 Alexa 앱 아이콘은 가리고, 문서 안 동영상 썸네일(광고 차량·로고)은 잘라 냄(`capture-amz.cjs`·`charts.py`)
- **'회사도 못 본다'는 개인정보 기술 설명 글은 회사 기술 백서에서 '밖으로 나가는 것'과 '범위 밖' 문장을 찾고, 외부 감사 보고서의 결과 표를 스크립트로 셈** (2026-12-18 세션 126): WhatsApp Help Center는 Private Processing을 'no one, not even Meta or WhatsApp, can read'로만 설명하지만, Meta 백서 V4 38쪽은 웹 검색 질의를 'sends it in plaintext to Meta infrastructure outside of the TEE'(100자·질문당 5개, 기본 켜짐)라고 적었고 31쪽 위협 모델은 하드웨어 업체 공모를 'out of scope'로 둠. 회사가 맡긴 감사(Trail of Bits)의 'Summary of Findings' 표는 심각도·상태별로 스크립트로 세어(`tests/whatsapp-private-processing/count_findings.py`) 블로그 숫자와 맞는지 확인하고, 감사 범위(요약 앱만)와 시점(이후 출시 기능은 범위 밖)을 함께 씀. 두 단 PDF 백서는 `pdftotext` 기본 출력이 두 단을 줄마다 섞으므로 쪽마다 왼쪽·오른쪽 단을 잘라 추출(`pdf_columns.sh`), 표가 있는 쪽은 `-layout`으로 따로. 감사 PDF는 github.com 주소 대신 raw.githubusercontent.com으로 받음. 백서 쪽 캡처는 표만 잘라 회사 로고·쪽 번호를 뺌
- **AI 기능 '끄기' 글은 회사 도움말의 '검색엔진 결과에 나올 수 있음'·'끌 수 없음' 문장을 기능마다 찾음** (2026-12-19 세션 127): Facebook은 AI 게시물 제목(Page·프로 모드, 기본 켜짐)·공개 그룹 글 댓글 요약·동영상 AI 제목과 요약을 검색엔진 결과에도 내보내고, 제목 문서는 'personal or sensitive information … could appear in search engine results', 그룹 요약 문서는 'You can't turn off Meta AI comment summaries for posts in Facebook groups'라고 적었음. 상위 결과는 댓글 요약 끄기 한 줄만 다룸 → '끄기' 글은 기능별 도움말을 Page·개인·그룹 범위로 나눠 읽고 '스위치 있음 / 하나씩 제거 / 못 끔'으로 표를 만듦. 회사 Help Center 검색의 AI 지원 답은 달마다 바뀌므로(Facebook 10-24 '직접 끄는 옵션 없음' → 12-18 4가지 나열) 날짜를 붙여 '바뀌었다'로만 쓰고, 나열 항목은 해당 문서로 다시 확인. facebook.com/help는 기기 탭 문서의 기본 주소 본문이 'Select a device'뿐이라 `?cms_platform=iphone-app`·`android-app`·`www`를 따로 저장(`tests/turn-off-meta-ai-facebook/batch.sh`), 본문이 내부 스크롤 영역이라 캡처는 뷰포트를 3,600px로 키워 절만 자름(`capture.cjs`)
- **같은 회사의 AI 대화 기능은 기능마다 보관 규칙이 다르므로 기능별 도움말의 '데이터' FAQ를 모두 열어 표로 나눔** (2026-12-20 세션 128): YouTube의 Ask YouTube는 시청 중(14110396)이면 계정에 연결된 대화를 45일 뒤 자동 삭제하지만, 검색(16943763)은 My Activity에서 지우게 하고 검색창 기록 삭제는 '최근 대화만' 지우며, YouTube Music의 Ask Music(17090260)은 'YouTube Search History 설정을 따름' — 세 문서 모두 사람 검토본은 계정과 분리해 최대 3년. '끌 수 없음'은 도움말 FAQ의 'Can I turn off …? No.' 답을 그대로 인용하고, 접힌 FAQ는 질문을 눌러 펼친 뒤 캡처(`tests/turn-off-ai-in-youtube/capture-faq.cjs`). 사이트 화면이 봇 확인(`google.com/sorry`)으로 막히면 우회하지 않고 조사형으로 쓰며, 검색 결과에 남은 도움말이 지워졌으면('Sorry, this page can't be found') How we checked에 밝힘
- **시청자 설정이 '끄기'가 아니라 '이 언어는 그대로' 규칙이면, 기본값이 정해지는 방식을 크리에이터 문서·출시 블로그에서 찾음** (2026-12-21 세션 129): YouTube 자동 더빙은 시청자 끄기 스위치가 없고, Preferred languages는 '원래 오디오가 기본 언어면 번역 안 함'(13339776)이라 목록에 없는 언어의 영상은 계속 더빙됨. '설정하지 않으면 시청 기록으로 기본 언어를 정함'은 시청자 도움말에는 없고 크리에이터용 다국어 오디오 도움말(13338784 'determined by their watch history')과 2026-02-04 블로그('we already default language selection based on your watch history')에만 있었음 → '끄기' 검색어 글은 설정 문서의 규칙 문장을 그대로 옮기고(무엇이 끄기가 아닌지), 같은 기능의 크리에이터 문서와 출시·변경 블로그까지 열어 '기본값이 어떻게 정해지나'를 찾음. 도움말 표의 개수는 블로그 숫자와 다를 수 있으므로(블로그 '27 languages' vs 도움말 표 30행) 표를 스크립트로 세어 날짜와 함께 쓰고 차이를 밝힘(`tests/turn-off-auto-dubbing-youtube/count_languages.py`). Google 도움말 문서 번호는 Help Center 검색 화면을 Chromium으로 열어 찾음(`search.cjs`)
- **AI 학습 끄기 설정은 설정 이름이 가리키는 모델과 회사의 '모델 공개' 문단을 대조하고, 도움말이 빠뜨린 목록은 뉴스룸 갱신 문단에서 찾음** (2026-12-22 세션 130): Pinterest의 학습 끄기 체크박스는 이름이 **Use your data to train Pinterest Canvas**(이미지 생성 모델 하나)인데, 같은 회사 'AI at Pinterest' 도움말의 모델 공개 절은 두 번째 모델 Navigator-1도 '플랫폼 공개 콘텐츠'(2010년부터)와 AI 기능 사용 데이터로 학습한다고 적었고, 개인정보처리방침은 'Pins, regardless of when they were posted'로 ML·생성형 AI 모델 학습을 넓게 적었음 → 학습 끄기 글은 설정 이름이 덮는 범위를 그대로 쓰고, 공개된 다른 모델·정책 문장을 나란히 두며 '설정이 그 모델도 덮는지는 문서에 없음'으로만 씀(끈 뒤 이미 학습한 데이터도 같음). 모델 공개 절의 수치·기간(데이터 수·수집 시작 해·처음 쓴 달)은 '전문 정보' 글의 차별점이 됨. 도움말이 'the above categories'라고 하면서 목록을 싣지 않으면(see-fewer-ai-pins) 뉴스룸 글 맨 위 'Update on …' 문단에서 지금 목록을 찾음(2025-12-12 food and drink 추가). help.pinterest.com은 Playwright를 `networkidle`로 기다리면 일부 글이 도움말 홈으로 넘어가 본문이 비므로 사본은 curl 원문의 `<article>`을 추출하고(`tests/pinterest-turn-off-ai/curl_text.py`, `--compressed`, 본문 링크는 `<pin-link linkUrl>`), 캡처는 `domcontentloaded`로 열어 절 단위로(`capture.cjs`, 기기 탭은 `pin-device-specific` shadow root의 `data-device`)
- **'유료 구독자만 된다'는 상위 결과 주장은 같은 회사 도움말의 단계 글·기능 목록·개요를 편집일과 함께 나란히 대조** (2026-12-23 세션 131): Snapchat My AI 상위 결과(2023 기사 대부분)는 'Snapchat+만 My AI를 없앨 수 있다'고 하지만, 지금 도움말의 고정 해제·지우기 단계 글(2025-09-03 편집)은 구독을 언급하지 않고, 고정 글(2026-06-10)은 Snapchat+ 배너의 'Pin My AI?' 스위치, 개요 글은 아직 'unpin/remove it with Snapchat+', Snapchat+ 기능 목록(2026-07-24)은 'Create a Bio for My AI'만 → 한 문장을 골라 단정하지 않고 네 문장을 편집일과 함께 쓰고 '모든 사람에게 적힌 방법'(Clear from Chat Feed)을 먼저 안내. 같은 날(2026-09-15) 고친 두 글이 iPhone 메뉴 이름을 다르게 적으면(**Clear Data > Clear My AI Data** vs **Delete Data > Delete My AI Data**) 둘 다 쓰고 '둘 중 하나를 찾으라'고 씀. Zendesk 도움말은 절 목록 API로 한 기능의 글을 빠짐없이 모아 '절 전체를 읽었다'를 근거 있게 씀(`tests/turn-off-my-ai-snapchat/snap_help.py`). '지우기' 글은 지우기가 덮지 않는 대화(그룹 채팅·공식 계정 AI 답장·제3자 챗봇)를 같은 도움말의 데이터 절에서 찾아 따로 적음
- **'AI가 나를 어떻게 판정하나' 글은 발표·제품 도움말·계정 도움말이 적은 신호 목록과 대응 방법 목록을 문서별로 나란히 대조** (2026-12-24 세션 132): YouTube AI 나이 추정의 신호는 YouTube 블로그(검색 종류·시청 범주·계정 기간), Google 블로그(검색 정보·YouTube 시청 범주), Google 계정 도움말(계정 기간·계정 활동·**결제 수단 등록 여부**)이 서로 달랐고, 인증 방법은 YouTube 도움말 2곳·Google 블로그 2편이 '셀카'를 말하지만 실제 단계가 있는 Google 계정 인증 도움말(10071085)은 신분증·카드·디지털 ID(Android)만이었음(지역 설정 US·GB·AU·CA 4개 + 기본, curl로 'selfie' 0건) → 한 문서의 목록을 전체로 쓰지 않고 '어느 문서에만 있다'로 씀. 상위 결과가 '데이터를 어떻게 보관하나 밝히지 않았다'고 하면 그 회사의 계정·결제 도움말에서 방법별 보관 문장(신분증 확인 뒤 삭제·카드 '법적 필요만큼 보관'·생년월일은 결제 프로필에 저장)을 찾음. support.google.com은 Playwright로 연달아 8쪽쯤 열면 google.com/sorry('unusual traffic')로 막힘 → 우회하지 않고 기본 curl 원문 HTML의 `article-content-container`를 추출(`tests/youtube-ai-age-verification/curl_help.py`, 접힌 절 포함). 몇 분 뒤 Chromium 캡처는 다시 됨
- **같은 회사의 앱마다 Help Center가 따로면, '끌 수 없음' 답은 그 앱의 Help Center에서 다시 찾음** (2026-12-25 세션 133): Facebook Help Center의 Meta AI 문서에는 Messenger에서 Meta AI를 막는 방법이 없었지만(12-19 Facebook 글 FAQ), Messenger Help Center(`facebook.com/help/messenger-app/…`)에는 채팅마다 **Information > Message permissions > Allow message sharing**(1:1은 둘 다·그룹은 관리자만, 끄면 요약·남의 사진 편집·사진 자동 저장이 막힘)이 따로 있었음 → 앱별 Help Center가 있는 회사(Meta: Facebook·Messenger·Instagram·WhatsApp)는 그 앱의 Help Center 검색(`/help/messenger-app/search/?query=`)으로 다시 모음. 스위치 문서의 '그래도 되는 것' 문장(전달·신고·'forwarding to Meta AI')을 함께 옮기고, 문서가 말하지 않는 경우(스위치를 끈 뒤 @Meta AI 질문 자체가 되는지)는 '문서에 없음'으로만 씀. 도움말 본문의 양식 링크(학습 이의 제기 `help/contact/…`)는 직접 열어 로그인 요구 여부를 확인해 본문에 밝힘. Messenger Help Center는 Facebook 것과 같은 `render.cjs`로 열리지만 `aria-expanded` 요소를 누르면 왼쪽 메뉴가 눌려 다른 문서(Messenger Kids)로 이동하므로 펼치기 클릭을 뺀 판(`tests/turn-off-meta-ai-messenger/render.cjs`)으로 저장
- **'AI 라벨' 글은 라벨이 읽는 표준 필드의 어휘를 표준 기관 원본에서 받아 세고, 독자가 쓸 확인 도구는 태그만 다른 시험 파일로 직접 돌림** (2026-12-26 세션 134): Pinterest는 'IPTC Metadata Standard를 따라 메타데이터를 분석한다'고만 하고 어느 값으로 'AI modified'를 붙이는지 밝히지 않음 → IPTC Digital Source Type 어휘(cv.iptc.org `?format=json`, 20개, CC BY 4.0)를 스크립트로 받아 이름에 Generative AI가 든 값(생성·편집·합성 3개)을 표로 쓰고, 생성과 편집이 다른 값인데 라벨은 하나라는 점을 차별점으로. 같은 그림에 exiftool로 값만 다르게 넣은 3장을 IPTC Get Photo Metadata(getpmd.iptc.org Option B, Playwright `setInputFiles`)에 올리면 값이 있는 파일만 'Digital Source Type {XMP}' 줄(URI 그대로)이 나왔고, Apple 확인 페이지(machinelearning.apple.com)는 IPTC 태그 파일도 'No metadata detected'(Apple 서명 메타데이터만 읽음) → 확인 도구 이름만 옮기지 말고 시험 파일로 '무엇을 보여 주고 무엇은 못 보나'를 확인해 씀(`tests/pinterest-ai-modified-label/make_fixtures.py`·`getpmd.cjs`·`apple-viewer.cjs`). 앱별 AI 표시는 회사마다 방식이 다름(Google Photos IPTC + Content Credentials, Apple SynthID 27.2 + 서명 메타데이터 27.3 'in addition to IPTC', Samsung 보이는 워터마크 + S25 Content Credentials) → 라벨 회사가 밝힌 방식(IPTC)과 겹치는 것만 '라벨을 부를 수 있음'으로, 나머지는 '문서에 없음'. 회사 포럼(Discourse)의 오탐 보고는 공개 JSON(`/t/{id}.json`)으로 글쓴이 역할(운영자·사용자)과 함께 저장하고 '사용자 보고'로만 씀. 이의 제기 양식은 로그인 없이 열어 첫 절만 저장(입력·제출 안 함). 같은 도움말의 지역판(en-gb)은 문단이 옛 문구로 남아 있을 수 있어 diff
- **얼굴·목소리·사진을 맡기는 AI 기능 글은 도움말의 '지우기' 단계와 그 기능 전용 약관을 함께 읽고, '지울 수 있는 것 / 문서가 답하지 않는 것'으로 나눔** (2026-12-28 세션 136): Snapchat 도움말은 My Selfie를 'Clear Selfie'로 지운다고만 적지만, 전용 약관(snap.com/terms/my-selfie)은 생성된 이미지에 'irrevocable and perpetual' 사용권을 주고(2b) 그 절이 종료 뒤에도 유지된다고 적음(7c). 사용권이 '올린 원본'인지 '생성된 이미지'인지 문장의 목적어를 그대로 옮기고, 학습 끄기 스위치가 있으면 대상(공개 콘텐츠만인지)을 확인함. 생체 정보 보관 기간은 기능 도움말이 아니라 카메라 정보 문서에 있었음(3년, 콜로라도 2년) → 그 문서가 기능 이름을 적지 않으면 본문에 밝힘. 회사 도움말 전체 목록은 Zendesk `articles.json?per_page=100&page=N`으로 받아 단어로 거르면 빠짐없이 찾음(search.json은 검색어에 따라 빈 응답)
- **'끌 수 있다'는 문장은 그 문서가 어느 제품을 말하는 절인지까지 읽고, 스위치의 '적용되지 않는 것' 목록을 언론 인용과 대조함** (2026-12-29 세션 137): Meta의 음성 고지(2026-12-16 시행)에는 'You can turn voice storage off'가 있어 검색 요약이 AI 안경의 답으로 옮겼지만, 그 문장은 옛 Ray-Ban Stories 절에만 있고 AI 안경의 Meta AI 절에는 '접근·삭제'만 있었음(영국판은 저장을 고를 수 있음 → 지역판도 함께 저장해 비교). 새 시각 데이터 스위치는 언론 인용으로는 'then it's gone'이지만 도움말의 예외 목록에는 'AI-generated textual descriptions of an image'가 들어 있음 → 두 문장을 나란히 씀. 방침에 개정 예고(`Read the new policy`)가 있으면 새 판 주소를 링크에서 찾아 현재 판과 전문 diff하고 '무엇이 바뀌나'를 FAQ로 답함. 같은 기기에 AI 비서가 둘(Meta AI·Muse)이면 학습 스위치가 앱마다 따로인지 확인. meta.com 도움말·약관은 `render.cjs`(Chromium)로 열리고 curl은 400(`extlink_check.py` '확인 불가'), 접힌 문답은 `tests/meta-ai-glasses-privacy/render-faq.cjs`로 펼침, 도움말 문서 번호는 분류 쪽 링크에서 모으되 새 문서(시각 데이터·Muse)는 분류 목록에 없어 WebSearch로 찾음
- **보관 기간 'up to N days'는 도움말 한 문장으로 끝내지 않고 개인정보처리방침의 예외 문장까지 읽고, 예전 글에 저장한 사본과 비교해 '최근에 새로 생긴 문장'을 찾음** (2026-12-30 세션 138): OpenAI 임시 채팅 도움말은 'up to 30 days for safety purposes'라고만 적지만, 미국 방침은 'within 30 days (unless we have to retain them for safety or legal reasons …)'로 예외를 두고 이유(정책 위반·소환장)를 나열함. 실제로 2025년 법원 명령 때 예외가 쓰였음. 같은 도움말을 12-05 사본과 diff하니 그날 갱신으로 들어간 문장 3개(표시 확인, Unpersonalized에서도 웹 검색에 위치·메시지 반영, 클라우드 브라우저 자동 전환 안 함)가 나왔고 상위 결과에는 없었음 → 같은 회사의 옛 글 사본이 있으면 새 글을 쓰기 전에 먼저 diff함. 일반 규칙 문서(사람 검토·검색 제공사)가 그 기능을 언급하지 않으면 '예외가 적혀 있지 않다'로만 씀. help.openai.com은 curl(브라우저 UA)로 본문이 열리고, chatgpt.com은 Playwright에 403 확인 화면이라 화면 캡처 대신 그래픽. 커뮤니티 버그 글에 세션 토큰을 읽는 스크립트가 있으면 본문에 링크하지 않음
- **'이 스위치를 끄면 공유가 멈춘다'는 설정은 같은 회사 도움말에서 'regardless of whether'·'does not otherwise affect' 문장을 찾고, 지역판 방침과 비교함** (2027-01-01 세션 140): Meta Muse의 Interests Connector를 끊는 방법은 12월 기사 대부분이 다뤘지만, 같은 회사의 보안 도움말에는 'Regardless of whether Interests Connector is connected … we'll use information from Muse to personalize content and recommendations across those accounts', 커넥터 도움말에는 'Doing so does not otherwise affect how your information is used across accounts'가 있었음 → 스위치가 멈추는 것(요약 파일)과 계속되는 것(계정 결합 추천)을 나누고, 후자를 멈추는 방법(별도 계정)과 그 한계('이미 결합된 정보는 그대로')까지 씀. 날짜가 붙은 약속('3월 31일 전에는 광고에 안 씀')은 어느 쓰임에만 붙었는지 목적어를 확인. 유럽판 방침(`/privacy-eu`)을 함께 열면 다른 지역에는 없는 제한(사적 대화·민감 정보는 학습 제외)이 보임. 출시 여부가 문서끼리 다르면(방침 'In the future' vs 도움말 전환 방법) 시행일·갱신일과 함께 나란히 씀. muse.ai·meta.com 도움말은 curl 400이라 `render.cjs`(Chromium)로, 접힌 FAQ는 `tests/muse-ai-privacy/faq.cjs`로, `/help/superintelligence/` 캡처는 `article`이 없어 `--root 'main .x1yc453h'`로. axios.com은 Cloudflare 확인 화면 → 우회하지 않고 요약 기사로만 쓰고 본문에 밝힘
- **도움말에 없는 절차는 회사 공식 포럼의 직원 답변에서 찾되, 직원 표시와 그 사람이 처한 조건을 함께 확인함** (2027-01-02 세션 141): ChatGPT 잠긴 채팅 도움말은 PIN 변경·재설정만 적고 '없애기'는 적지 않지만, 포럼에서 user_title이 'OpenAI Staff'인 계정이 '잠긴 채팅을 먼저 풀고 재설정한 뒤 새 PIN 창을 닫으면 PIN이 없는 상태'라고 답했고 질문자가 확인함 → 본문에는 '직원 답변'이라고 밝히고, 확인한 사람은 잠긴 채팅이 없었다는 조건까지 씀. Discourse JSON의 `staff`는 직원 계정에도 false일 수 있어 `user_title`을 봄(`tests/chatgpt-locked-chats/community.py`). 한 기능의 규칙은 같은 도움말 사본 전체를 기능 이름으로 grep해 모음(알림·미리 보기 숨김은 Data controls 도움말에만 있었고, 내보내기 도움말에는 언급이 없었음 → '적혀 있지 않다'로만 씀)
- 버전별 설명서(Apple 사용 설명서 등)는 인용한 쪽이 **최신 OS판에도 있는지** 확인: 버전 없는 주소가 어디로 가는지와 쪽의 버전 선택 목록을 봄. 새 판에서 쪽이 빠지거나(세션 58: Mac "Delete Siri and Dictation history"는 macOS 27판 없음) 개인정보 페이지와 메뉴 이름이 다르면 그 차이를 본문에 밝히고 한 문서만 골라 단정하지 않음
- **설정 이름이 바뀌면 새 이름을 본문 단계로, 옛 이름은 '업데이트 전 계정' 한 문장으로 함께 씀** (2026-11-22 세션 102): Google이 11-16 블로그에서 Gemini 'Keep Activity'를 'History'로 바꾸며 "rolling out … in the coming weeks"라고 했고, 같은 날 도움말도 History(활동 관리·Privacy Hub)와 Keep Activity(Memory·skills·임시 채팅)가 섞여 있었음. 독자 계정은 어느 쪽일 수도 있으므로 옛 경로를 지우지 말고 짧게 남기고, 배포 문장의 출처를 밝힘. 언론이 전한 세부(예: 기존 설정을 이어받음)는 1차 출처에 없으면 쓰지 않음. 도움말 목차에만 있고 본문이 비어 있던 절(16938321 'Switch from Gemini to Google Assistant')은 2주 뒤 한 문장으로 채워졌음 → 문서의 빈 곳을 근거로 쓴 문장은 다음 재확인에서 먼저 봄

## 글 유형

| 유형       | 검색 의도 예                                  | 제목 패턴                              | 핵심 구성                                                          |
| ---------- | --------------------------------------------- | -------------------------------------- | ------------------------------------------------------------------ |
| How-to     | how to use / turn on / set up X               | `How to {동작} {제품}`                 | 짧은 답 → 요구 조건 → 방법별 단계 → 문제 해결 → FAQ                |
| Fix        | X not working / error message                 | `How to Fix {증상·오류 메시지 그대로}` | 원인 요약 → 빠른 해결 → 원인별 해결 → 그래도 안 될 때 → FAQ        |
| Comparison | X vs Y / best X for Y                         | `{A} vs {B}` · `Best Free {X}`         | 결론 먼저 → 요약 표 → 평가 기준 → 도구별 결과 → 상황별 추천        |
| Explainer  | what is X / is X free / is X safe             | `Is {X} Free?` · `What Is {X}`         | 한 문단 정의 → 무엇을 할 수 있나 → 가격·한도 → 주의점              |
| 뉴스 칼럼  | X price increase / X shutting down / X update | `{바뀐 것}` (한 문장)                  | 결론 → What happened → Who is affected → What to do now → Our take |

## 제목·설명 (클릭률)

검색 결과에서 클릭 여부는 제목·설명·URL로 정해집니다.

- **제목은 주제만** (2026-10-22 사용자 결정): 제목은 글의 주제를 한 문장(구)으로 쓰고 끝냄. 뒤에 꼬리표를 붙이지 않음. 2026-11-01 AdSense 거절 대응으로 기존 글 중 같은 틀이 반복되던 11편도 정리 (나머지 기존 글의 괄호 꼬리표는 그 글을 고칠 때 함께 정리)
  - 금지: 콜론·대시로 붙이는 부제·정형 문구(`: What It Means for You`, `: What Changes for You and How to …`, `— What to Check`), 괄호 덧붙임(`(6 Tools Tested)`, `(2026, Tested)`, `(and Delete What It Saved)`), `We Tested {N} …:` 같은 앞머리
  - **같은 틀 반복 금지** (2026-11-01): 여러 글의 제목이 같은 문구로 끝나거나 시작하지 않게 함 (사이트 전체가 틀로 찍어 낸 글처럼 보임). 새 제목은 최근 글 제목 목록과 비교해 정함
  - 꼬리표를 떼서 정리할 때는 뗀 뒤의 제목끼리도 비교: 꼬리표만 떼면 같은 분야 글이 `How to {동작} … for Free`처럼 같은 끝맺음으로 모임 (2026-11-02 세션 73: PDF·사진 글 8편). 꼬리표 자리에 그 글 첫 문단의 결론이나 범위를 넣어 끝을 다르게 함 (`How to Compress an Image to 100KB by Resizing It First`, `Convert PDF to JPG for Free, One Sharp Image per Page`, `How to Merge PDF Files for Free With No Page Limits`). `Without …` 같은 연결어도 한두 편에만
  - 예: `iPhone Handoff Costs $10 a Month on Verizon: What It Means for You` → `iPhone Handoff Costs $10 a Month on Verizon`, `How to Merge PDF Files for Free (3 Apps Tested)` → `How to Merge PDF Files for Free With No Page Limits`
- **길이**: 검색형은 40~55자 권장, 최대 60자. 페이지 `<title>`에는 ` | ToolProof`(12자)가 붙음. 너무 짧거나 긴 제목은 Google이 고쳐 씀 (title 60자 초과는 76% 이상, 70자 초과는 거의 전부 재작성). 피드형은 75자까지 허용하되 주 검색어는 앞 60자 안에 둠
- **피드형 제목**: 바뀐 사실이나 측정 결과를 독자 입장의 한 문장으로 씀 (예: `Microsoft 365 Family Storage Drops to 2TB Shared`)
- **검색어 그대로, 앞쪽에**: 주 검색어의 단어를 동의어로 바꾸지 않고 제목 앞부분에 둠. slug도 같은 단어로 (URL이 검색어와 일치하면 CTR이 높음)
- **차별점은 설명·첫 문단에**: 직접 측정한 규모·방식(8개 모델 측정 등)은 제목에 붙이지 않고 설명(description)과 첫 문단에 씀. 제목에 숫자가 들어가면 본문과 일치해야 함 (제목이 곧 H1)
- **기호**: 대괄호 `[ ]`·괄호 `( )`를 쓰지 않음 (대괄호 부분은 Google이 자주 지움)
- **답을 숨기지 않음**: "Here's what it means"처럼 핵심을 감춰 클릭을 유도하는 제목 금지 (Google Discover가 금지하는 방식). 무엇을 알려 주는 글인지 제목에서 드러나게
- 질문형 제목은 CTR 차이가 거의 없으므로 고집하지 않음. 문제를 강조하기보다 해결을 말하는 표현을 우선
- **연도**: 목록·가격이 해마다 바뀌는 글에만 괄호 없이 문장 안에 넣음 (`Best Free PDF Editors in 2026`). 넣었다면 매년 내용을 재검증하고 연도와 `updatedAt`을 함께 갱신 (지난 연도가 남은 제목은 Google이 고쳐 씀)
- **설명(description)**: 140~160자. 글 전체를 요약하고 구체 정보(측정 규모·핵심 결과·대상 버전·무료 여부)를 넣음. 키워드 나열, 다른 글과 같은 문장 금지
- Google은 스니펫을 주로 본문에서 뽑고, 설명이 더 정확할 때만 설명을 씀 → 첫 문단과 각 소제목의 첫 문장도 그대로 스니펫이 될 수 있게 씀

## 구조

- **도입**: 본문은 대표 이미지로 시작하고([이미지](#대표-이미지)), 그 아래 첫 2~3문장에서 답을 줌. 답은 독자가 바로 쓸 수 있는 방법을 이미 가진 기능(OS 내장·설정 메뉴) → 무료 GUI 앱 순으로. 측정 글은 첫 문단에 결론과 함께 무엇을 몇 개, 어떤 조건에서 테스트했는지 씀 (예: `transcribe-audio-offline-free` 첫 문단 — "by installing a desktop app such as Vibe or Buzz… In our test on a real 22-minute conference call…"). 첫 소제목 전까지 100~250단어 (답·측정 범위를 다 담는 분량. 광고 위치는 AdSense 자동 광고가 정하므로 광고를 의식해 늘리지 않음)
- **요약 표**: 방법이나 도구가 3개 이상이면 도입 바로 다음에 한눈에 보는 표를 둠. How-to는 방법·대상·되돌릴 수 있는지, 비교는 추천 상황(Best for)·핵심 측정값·가격(무료 여부)
- **소제목**: `##`부터 시작 (본문 `#` 금지). 목차(TOC)에 그대로 나오므로 짧고 내용이 드러나게, 검색 질문 형태 권장. 소제목 바로 아래 첫 문장은 그 소제목의 답
- **방법이 여러 개일 때**: 방법별로 `##`를 나누고, 쉽고 되돌릴 수 있는 방법을 먼저 둠. 데이터 삭제·초기화·레지스트리·정책처럼 영향이 큰 방법은 뒤에 두고 무엇이 지워지는지 경고
- **플랫폼별 단계**: Windows·Mac·Android·iPhone·웹의 단계가 다르면 소제목을 나눔
- **단계**: 번호 목록, 한 단계에 한 동작. 버튼·메뉴 이름은 화면 표기 그대로 굵게
- **검증 정보**: 직접 실행한 글은 `## What we tested` 또는 해당 단계 안에 환경·날짜·결과를 기록
- **FAQ**: 본문에서 답하지 않은 실제 하위 검색어(자동완성·커뮤니티 질문)가 있을 때만 `## FAQ` 아래 `###`로 2~5개. 본문 내용 반복 금지. Google FAQ 리치 결과는 2026-05-07부터 표시되지 않으므로 FAQPage 구조화 데이터는 넣지 않음
- **마무리**: 요약 문단 대신 상황별 추천("Which one should you use?")이나 다음에 할 일로 끝냄
- **출처**: 본문 링크로 충분하면 생략, 많으면 `## Sources` 목록
- **길이**: Google은 선호하는 분량이 없다고 밝힘. 검색 의도를 다 채우는 만큼만 씀 (단순 질문 600~1,000단어, 측정·비교 글 1,200~2,500단어가 보통). 분량 채우기용 문단 금지

### AI 답변 인용

AI Overviews·ChatGPT 검색 같은 AI 답변이 우리 글을 출처로 인용하기 쉽게 씁니다 (2026-10-22, searchfit-seo `ai-visibility`). Google은 AI 기능용 별도 최적화가 필요 없다고 밝혔으므로([AI features](https://developers.google.com/search/docs/appearance/ai-features)), 사람이 읽기 좋은 구조를 지키는 범위에서만 적용합니다.

- 소제목 바로 아래 첫 문장은 그 질문의 답을 완결된 한 문장으로 (앞 문맥 없이 떼어 읽어도 뜻이 통하게)
- 측정 결과는 조건과 함께 한 문장으로: `In our October 2026 test, ExifCleaner 4.6.0 removed GPS data from all 8 test photos.` (도구 이름·버전·날짜·표본 수)
- 비교는 표로. 표 위 문장에 결론을 먼저
- 제품·기능 이름은 공식 표기 그대로 (버전 포함), 대명사로 줄이지 않음
- 하지 않는 것: llms.txt 같은 AI 전용 파일, AI용 요약 문단 추가, 키워드 반복 (효과 근거가 없고 Google 지침과 다름)

## 비교·측정 글

- **비교 대상**: 독자가 설치·사용할 수 있는 GUI 앱·OS 내장 기능·웹 서비스만. 명령줄 도구·라이브러리는 비교 대상에 넣지 않음. 앱이 내부에서 쓰는 엔진은 필요할 때 앱 설명 안에서 한 문장으로만 언급
- **측정 보조 도구**: 측정에 쓴 명령줄 도구(화질 점수·OCR 판독률 계산 등)는 `How we tested`에 무엇을 쟀는지 쉬운 말로만 쓰고, 독자에게 설치·실행을 권하지 않음
- **평가 기준을 먼저**: 결과 표 위나 `## How we tested`에 선택을 가르는 기준 3~5개(정확도·속도·사용 편의·가격 등)와 그 기준을 고른 이유를 씀
- **측정값은 표로**, 바로 아래에 조건(하드웨어·버전·입력 파일·반복 횟수·중앙값 여부)을 적음
- **같은 조건 재사용**: 같은 분야 글은 같은 입력 파일·스크립트로 측정해 글끼리 결과를 비교할 수 있게 함. 측정 방법이 바뀌면 이전 결과와 직접 비교할 수 없다고 글에 밝힘
- **도구별 섹션**: `### {도구}: best for {상황}` + 측정값 요약 + 장점·단점(직접 확인한 것만) + 가격·라이선스(as of {Month YYYY})
- **추천에는 근거를**: "best"·"we recommend"를 쓰면 같은 문단에 측정값이나 직접 확인한 근거를 붙임
- **제외한 도구**: 검토했지만 뺀 도구와 이유를 `## Other tools we looked at`에 짧게 씀 (독자가 찾는 이름이 들어가 하위 검색어도 다룸)
- 이전 버전과 달라진 점이 결과에 영향을 주면 적음
- **변환 도구는 화질 말고도 네 가지를 함께 봄** (2026-11-10 세션 93): 소리가 실제로 재생되는지(Chromium `webkitAudioDecodedByteCount`), 프레임 수·속도(24 → 25fps처럼 프레임을 반복하는지), 회전 표시 행렬(각도만 보지 말고 반전 포함 행렬 전체 — VLC 3.0.20은 각도는 같고 좌우 반전이 섞인 행렬을 저장), 촬영 날짜·위치 태그(지워지는지, 변환 시각으로 바뀌는지). iPhone 영상처럼 세로 영상은 프리셋의 해상도 한도가 높이에 걸리는지도 봄(HandBrake Fast 1080p30은 1920×1080 한도를 방향 구분 없이 적용해 세로 1,920줄을 1,080줄로 줄임)
- **브라우저 새 판은 사용자용 New 목록과 개발자 절(Web Platform)을 함께 읽음**: Firefox 160의 웹 음성 인식은 개발자 절에만 있었지만 AI controls 'Speech recognition' 스위치가 웹사이트의 음성 입력까지 막게 됨. 기능을 부르는 로컬 시험 페이지를 만들어 설정 전후 화면(안내 창·거부)을 비교 (`tests/turn-off-ai-in-firefox/speech-test-page.html`, 2026-11-11 세션 94)
- **OCR로 '검색 가능한 PDF'를 만드는 도구는 Chrome PDF 엔진으로 채점하고 쪽 그림까지 봄** (2026-11-13 세션 95): 글자 층은 PDFium(Chrome·Edge PDF 보기 엔진, pypdfium2)으로 읽음 — pdftotext는 기울어진 스캔에서 단어를 다른 줄로 옮겨 읽어 실제 검색과 다름(NAPS2 결과 한 쪽 구절 15/20 vs PDFium 20/20). 단어 비율만 보지 말고 ① 같은 구절이 두 번 잡히는지(Sejda는 1~5쪽에 글자 층을 두 번 넣어 Chrome 찾기가 '1/2') ② 쪽 그림 해상도·화질(iLovePDF는 300 → 150 ppi로 줄이면서 파일은 2배) ③ 원래 글자가 있는 쪽·링크를 그대로 두는지(iLovePDF만 그림으로 바꾸고 링크를 지움)를 함께 봄. 시험 파일은 정답 텍스트가 있게 만들고(`tests/make-pdf-searchable-free/gen_pdf.py`), 글자 쪽이 섞인 PDF를 따로 넣음
- **AI로 '만들어 내는' 도구(업스케일·복원 등)는 화소 정확도와 지각 점수를 함께 보고, 글자·얼굴을 확대해서 봄** (2026-11-16 세션 98): 정답 원본을 줄였다가 다시 키우는 방식으로 PSNR(화소)·LPIPS(지각)를 같이 쟀더니 둘이 엇갈림 — Img.Upscaler 4x는 LPIPS가 가장 낮았지만(0.30, 선명해 보임) PSNR은 보통 확대보다 낮았고 확대해 보니 작은 글씨의 날짜 '12'를 '17'처럼, 흑백 사진 눈동자에 색을 만들어 냄. 지각 점수만으로 '가장 좋다'고 쓰지 않고, 두 점수가 모두 기준선(보통 확대)보다 나은 도구를 추천하며, 글자·숫자·얼굴 확대 그림으로 근거를 보임 (`tests/upscale-image-without-losing-quality/evaluate.py`·`crops.py`). 무료 웹 도구는 받은 파일 자체(크기·형식)를 확인: Pixelcut은 '무료·로그인 없음' 안내와 달리 로그인 없이 1080×810 미리보기만, Img.Upscaler는 이름이 .png인 JPEG
- **온라인 변환기는 받은 파일의 속성으로 실제 엔진을 확인하고 엔진별로 묶어 씀** (2026-11-18 세션 100): PDF의 Producer·Creator와 들어 있는 글꼴(`pdfinfo`·`pdffonts`)을 보면 Zamzar는 Microsoft Publisher 2010으로, CloudConvert·FreeConvert는 LibreOffice 26.8.0·26.2.5로 .pub를 바꿨음. 같은 엔진을 쓰는 사이트는 결과도 같았으므로(뉴스레터 반복 단어 셋 다 2,460) '사이트 N곳 비교'가 아니라 '엔진 N가지'로 결론을 쓰고, 같은 엔진·다른 글꼴(FreeConvert는 원래 Office 글꼴)로 원인(가져오기 문제 vs 글꼴)을 가름. 정답은 원본 파일 안에서 꺼낸 텍스트(`tests/convert-publisher-file-to-pdf/scripts/pub_text.py`)처럼 변환 도구와 독립적으로 만듦
- **부분 재인코딩 기능은 프레임 대응까지 봄** (2026-11-09 세션 92): '스마트 컷'처럼 앞부분만 다시 인코딩하고 나머지를 복사하는 기능은 "같은 프레임 N%"만으로는 부족함. 출력 프레임마다 원본 몇 번 프레임인지 대응표를 만들어 이음매에서 빠지거나 겹친 프레임이 있는지 확인 (LosslessCut 3.69.0 Smart cut은 두 클립 모두 이음매에서 원본 1프레임이 빠짐). 정렬이 밀리면 파일 전체 PSNR이 실제보다 크게 낮게 나오므로(26.5 dB) 재인코딩 프레임만 따로 잼
- **회전·방향을 바꾸는 도구는 결과 파일의 회전 표시 행렬을 읽고 플레이어 3곳에서 재생해 봄** (2026-11-22 세션 103): VLC 3.0.20으로 '영구 회전'해 저장한 파일은 VLC에서만 바로 섰고 Chromium은 좌우 반전, Firefox 160.0.1은 옆으로 누운 채 보였음 — VLC가 순수 회전이 아니라 전치 행렬 `[0 1; 1 0]`(회전 + 반전)을 써서 플레이어마다 해석이 갈림. ffprobe의 'rotation' 값만 보면 정상처럼 나오므로 `displaymatrix` 원값을 보고, 브라우저 2곳 + 앱 1곳에서 같은 장면을 캡처해 비교 (`tests/rotate-video-without-losing-quality/frame_shot.cjs`·`screens/play-*.webp`). 설정 이름도 결과 파일로 확인: ezgif 회전의 'Copy original'은 이름과 달리 다시 인코딩(−53.57%), 같은 사이트 Video cutter의 'Copy original'은 실제 복사였음. 프레임 수·시간 표시가 고르지 않은 출력은 프레임마다 원본 짝을 찾아(`align_psnr.py`) PSNR을 잼
- **편집기형 웹 도구(타임라인 편집기)는 세로(회전 표시) 파일을 함께 넣어 시험** (2026-11-24 세션 104): 123apps 'Change Video Volume'은 회전 표시가 붙은 iPhone식 세로 .mov를 저장 프레임 모양(가로) 프로젝트로 열고, 바로 선 그림을 1728×720 가로 틀에 늘려 내보냈음(늘린 원본과 PSNR 35.1, 편집기 미리보기부터 같은 모양). 가로 파일만 시험하면 보이지 않음. 소리만 빼는 기능도 7가지 설정 중 4가지가 영상을 다시 인코딩했고 VLC 'Keep original video track'은 복사 모드인데 끝 프레임 3개를 잘랐음 → 복사 여부는 크기 변화(소리 트랙 크기만큼인지)·프레임 MD5·프레임 수로 확인 (`tests/remove-audio-from-video/analyze.py`·`frame_map.py`)
- **소리 뽑기·오디오 변환 도구는 패킷·샘플·시작 지연·태그를 함께 봄** (2026-11-29 세션 107): 'M4A'라도 다시 압축할 수 있음(123apps m4a는 128 kbps AAC로 다시 인코딩, CloudConvert MP4 to M4A는 패킷 1,293/1,293 그대로). 같은지 여부는 패킷 MD5(`-c copy -f framemd5`)와 디코딩 샘플로 보고, 컨테이너가 바뀌면(ADTS .aac) 패킷 해시는 달라도 샘플이 같을 수 있으니 교차 상관으로 지연을 맞춘 뒤 비교(LosslessCut .aac는 +23 ms 인코더 패딩, VLC Audio - MP3는 앞 47 ms 잘림 — 2초 구간마다 같은 지연인지 `lag_windows.py`). **웹 MP3 변환기 4곳이 영상의 위치·날짜·제조사 태그를 ID3 TXXX로 옮겼음** → 영상에서 다른 형식을 만드는 도구는 결과 파일의 태그를 반드시 열어 봄(Kid3 화면으로 독자에게 보여 줌). SNR 같은 파형 차이는 귀로 듣는 음질과 달라 글에는 비트레이트·16 kHz 위 차단으로만 씀 (`tests/extract-audio-from-video/analyze.py`)
- **합치기(이어 붙이기) 도구는 클립마다 소리 시작을 그 클립 첫 프레임과 맞대어 보고, 업로드 뒤 순서를 캡처함** (2026-12-01 세션 108): LosslessCut 3.70.0 Merge files는 960/960프레임이 그대로였지만 클립마다 AAC 앞 인코더 지연(23 ms)을 이어 붙여 소리가 이음매마다 늦어졌음(10개면 마지막 클립 +233 ms) — 프레임 MD5만 보면 놓침. 기준은 결과 파일에서 그 클립 첫 프레임의 표시 시각(ffprobe best_effort_timestamp)과 그 클립 처음 2초 소리를 교차 상관으로 찾은 시각의 차이이고, 원본 클립 하나를 자기 자신과 비교해 0 ms가 나오는지 먼저 확인(`tests/combine-videos-into-one/analyze.py`). ezgif Merge videos는 clip1·2·3을 1·3·2로 표시해(3회 모두) 그대로 합치면 순서가 바뀌었음 → 순서가 결과인 도구는 업로드 뒤 목록을 화면으로 남기고, 시험은 사용자가 하듯 끌어서 고친 뒤 함. 가로·세로를 섞은 경우도 함께 시험(늘림·잘림·검은 띠·화면 빠짐이 도구마다 다름)

## 뉴스 칼럼

제품·서비스 뉴스를 독자 영향 중심으로 분석하고 ToolProof의 견해를 담는 글 (2026-10-17 사용자 결정). 2026-11-01부터 **주 1편 이내, 영향이 오래 가는 뉴스만** (화제 뉴스 칼럼 중단, AdSense 거절 대응). 소식만 옮기거나 다른 매체 기사를 요약한 글(카피캣)은 쓰지 않음. 뉴스 선정 기준은 [README.md](README.md) 참고.

- **독자**: 바뀐 제품·서비스를 쓰는 비개발자. 업계 동향이 아니라 "나에게 무슨 뜻이고 지금 무엇을 하면 되는지"를 씀. 따라 할 단계는 독자와 문체 섹션의 비개발자 기준을 따름
- **구성**: 아래 순서로 씀
  1. 첫 문단: 무엇이 바뀌었고 독자에게 무슨 뜻인지 결론
  2. `## What happened`: 공식 출처 기반 3~5문장, 발표일·시행일 포함
  3. `## Who is affected`: 사용자 유형별 표 (무료/유료·기기·지역 등)
  4. `## What changes for you`: 독자가 겪을 변화
  5. `## What to do now`: 비개발자가 따라 할 단계 (번호 목록)
  6. `## Our take`: 견해 (아래 규칙)
  7. `## What to watch next`: 다음 날짜·이벤트
- **독창 요소 1개 이상 필수** (카피캣 방지): 사용자 유형별 영향 표, 비용 계산, 정책·약관 문구 변경 전후 비교, 일정 타임라인, 직접 확인한 화면·설정
- **견해 (`Our take`)**:
  - `Our take`에만 씀. 나머지 섹션은 사실만 씀
  - 분명한 입장 1개를 사실 → 근거 → 판단 순서로 쓰고, 반대 관점 1개를 함께 적음
  - 근거 없는 단정 금지. 예측은 근거와 함께 "likely"로 씀
  - 체험("we tried")은 실제로 해 본 경우만 씀 (정확성 섹션의 가상 체험담 금지와 같음)
- **출처**:
  - 사실은 공식 발표·문서·릴리스 노트로 확인하고 링크 (정확성 섹션 기준)
  - 언론 단독 보도에만 있는 내용은 "{매체} reported"로 출처를 밝히고 확정 사실처럼 쓰지 않음. 익명 소식통·유출에 기댄 보도는 루머로 보고 쓰지 않음
  - 다른 매체 기사의 문장·구성을 따라 쓰지 않음
- **제목**: 피드형 기준(75자 이내, 주 검색어는 앞 60자 안). 바뀐 것을 한 문장으로만 씀 (`: What It Means for You` 같은 꼬리표 금지). 금액·날짜·기능 같은 구체 내용을 넣어 결론이 제목에 드러나게 함 (예: `Pixel Watch Safety Signal Ends December 12`. 답을 숨기는 제목 금지는 제목·설명 섹션 기준)
- **이미지**: 대표 이미지 + 본문 3장 이상 (이미지 섹션)
- **길이**: 800~1,500단어
- **시점 표시**: 날짜까지 "as of {Month D, YYYY}" (예: as of October 17, 2026). `this week`·`this month`·`next week`처럼 쓴 날에 기대는 표현은 쓰지 않고 날짜·월을 씀 (`this week's post` → `Google's October 21 post`). 글은 몇 달 읽히는데 상대 시점은 일주일이면 틀린 말이 됨 (2026-11-05 세션 81 `stale_check.py`: 칼럼 3편에서 4문장)
- **What to watch next**: 지난 일정은 다음 갱신 때 빼거나 과거형으로 바꿈. 일정이 지난 뒤 개선 세션이 `tools/stale_check.py`로 찾음
- **후속 갱신**: 시행일 변경·연기·철회 같은 후속 변화는 새 글을 쓰지 않고 같은 글에 반영한 뒤 `updatedAt` 갱신
- **사실 확인표**: `tests/{slug}/factcheck.md`에 기존 항목에 더해 뉴스 유형(화제/영향), 화제성 신호(선정 때 확인한 값), 출처를 기록 (README 가설 H5 비교용). 유형은 `뉴스 유형: **영향**`처럼 '유형'이 들어간 줄에 굵게 씀 — 대시보드 `dashboard_data.py`가 그 줄을 읽어 글별 `newsType`으로 쌓고, 콘텐츠 정리로 전환·통합할 때도 그 줄은 지우지 않음 (2026-11-05)

## 이미지

모든 글은 **본문 맨 앞 대표 이미지 1장 + 본문 이미지 3장 이상**입니다 (2026-10-22 사용자 결정, 글 유형과 무관).

### 대표 이미지

- **위치**: 본문 첫 줄 (frontmatter 바로 다음, 첫 문단 위). 글 내용을 대표하는 AI 생성 그림 1장
- **썸네일·OG 이미지**: frontmatter `thumbnail`은 쓰지 않음 → 본문 첫 이미지인 대표 이미지가 목록 썸네일·OG 이미지가 됨. 측정 그래프를 `thumbnail`로 지정하거나, 제목 글자로 만드는 자동 썸네일(`@jinho-blog/thumbnail-generator`)에 맡기지 않음
- **만드는 법**: 비용 없이 컨테이너에서 생성 (2026-10-22 사용자 결정: 이미지 생성에 비용을 쓰지 않음). [tools/hero_image.py](tools/hero_image.py)가 무료 오픈 모델 Z-Image-Turbo(Apache-2.0)를 stable-diffusion.cpp로 CPU에서 돌려 1280×720 WebP로 `content/posts/images/{slug}/`에 저장하고, 모델·시드·장면·소요 시간을 `tests/{slug}/hero-image.md`에 기록함

  ```bash
  # 세션 초반에 백그라운드로: 엔진 빌드 + 모델 다운로드(약 10GB)
  python3 -I apps/ad-blog/experiment/tools/hero_image.py --setup
  # 생성 (4코어 기준 1장 약 47분, 백그라운드로)
  python3 -I apps/ad-blog/experiment/tools/hero_image.py {slug} {내용}-hero "장면 설명(영어)"
  ```

  - 생성 중에는 CPU를 전부 쓰므로 속도를 재는 측정(변환 시간 등)과 동시에 돌리지 않음. 측정이 끝난 뒤나 문서 조사·글쓰기 중에 돌림
  - **생성 중에는 메모리를 크게 쓰는 작업을 함께 돌리지 않음** (2026-11-10 세션 93): 생성 프로세스(sd-cli)가 약 10 GB를 상주하므로 남는 메모리는 4~5 GB뿐. 측정 스크립트가 영상 프레임 1,440장을 한꺼번에 메모리에 올렸다가 컨테이너 메모리 한도를 넘겨 **생성이 63분째에 강제 종료**됨(처음부터 다시 생성). 영상·이미지 비교는 프레임을 흘려 읽는 방식으로(`tests/convert-iphone-video-to-mp4/align_psnr.py`)
  - 기존 글 여러 편에 넣을 때는 한 번에 1장씩 차례로 돌림 (2026-10-26 세션 53: 4코어에서 1장 54분, 백그라운드 명령은 최대 2시간. 2026-10-28 세션 60: 1장 67~70분까지 걸림 → 한 명령에 1장씩 돌리고 끝나면 다음 장)
  - 생성이 끝나기를 기다릴 때는 턴을 끝내지 말고 전면 명령으로 기다림: 응답을 끝내고 쉬는 동안에는 컨테이너가 멈춰 생성도 멈춤 (2026-10-29 세션 65: 모니터 30분 동안 컨테이너 시계 약 1분). `timeout 580 bash -c 'while kill -0 {PID}; do sleep 15; done'`를 이어서 실행. `pgrep -f sd-cli`는 자기 명령줄도 잡으므로 쓰지 않음
  - 사용자가 직접 만들어 준 그림 파일은 `--from-file 파일`로 같은 규격으로 변환·기록
  - Gemini·OpenAI 이미지 API는 무료 등급이 없어 쓰지 않음 (2026-10-22 가격표 확인)
- **화풍**: 모든 글 공통 **2.5D 일러스트**, 같은 사람이 그린 것처럼 (2026-10-22 사용자 결정). 화풍은 그리는 방식만 뜻하고 색·구도는 화풍이 아님 (예: "파스텔 톤 배경"은 화풍, "연노란 배경"은 특정 색 지정이라 화풍이 아님)
  - 고정 (스크립트 `STYLE`이 장면 설명 뒤에 자동으로 붙임): 2.5D 일러스트, 둥근 무광 3D 도형, 부드러운 빛과 그림자, 은은한 그라데이션, 파스텔 톤, 단순한 배경, 여백 있는 구도. `STYLE`을 바꾸면 이후 모든 글의 화풍이 바뀌므로 사용자 결정 없이 고치지 않음. `STYLE`에 특정 색을 넣지 않음
  - 글마다 다르게 (장면 설명에 직접 씀): 배경색과 강조색 1~2개(파스텔 계열에서 글 주제·분위기에 맞게), 시점(아이소메트릭·3/4 시점·정면), 사물 배치. 최근 대표 이미지 3장(`tests/*/hero-image.md`의 장면 기록)과 색 조합·시점이 겹치지 않게 고름
- **장면**: 이 글의 주제(어떤 기기·앱 종류에서 무엇이 바뀌고 독자가 무엇을 하는지)가 한눈에 보이는 사물 2~3개의 배치 + 이 글의 색 조합·시점 (예: `... on a soft mint background with coral and lavender accents, three-quarter view`). 어느 글에나 쓸 수 있는 흔한 그림(노트북 한 대, 추상 배경) 금지 (Google Discover는 일반 이미지를 og:image로 쓰지 말라고 함). 중요한 대상은 가운데에 둠 (OG 이미지 1200×630·Discover가 가장자리를 자름)
- **금지** (스크립트가 프롬프트 끝에 금지 조건을 자동으로 붙임)
  - 글자·숫자. 달력·화면 속 문서·표지판·동전처럼 글자나 기호가 생기기 쉬운 물건은 프롬프트에 넣지 않음 (로컬 시험에서 "no text"를 넣어도 달력에 깨진 숫자가 생김, 세션 53에서 "plain blank coins"라고 써도 동전에 비트코인 기호 같은 문자가 새겨짐). 날짜·수치는 본문 그래픽으로, 돈은 동전 없는 돼지 저금통·지갑 같은 물건으로 보여 줌
  - 기업 로고·상표, 특정 제품의 알아볼 수 있는 모양(Windows 로고 같은 4칸 창, iPhone 카메라 배치 등), 실존 인물, 실제 앱·웹 화면을 흉내 낸 그림 → 일반 기기·기호로 표현
  - 측정 그래프·실제 화면처럼 보이는 그림 (직접 측정한 결과로 오해할 수 있음)
  - 저작권 캐릭터, 생존 작가 이름이나 화풍 지정
- **확인**: 저장된 그림을 직접 열어 판단 (2026-10-22 사용자 결정: 큰 문제가 아니면 그대로 씀)
  - 그대로 씀: 주제와 화풍이 맞으면 장면 설명과 조금 다른 점(사물 하나가 빠짐·모양이나 개수가 다름·배치가 다름)은 넘어감 (예: PDF→Word 예시에서 표 격자가 빠졌지만 주제·화풍이 맞아 사용 가능)
  - 다시 생성: 금지 사항이 보일 때(깨진 글자·숫자·로고·실존 인물·실제 화면처럼 보이는 그림), 주제를 알아볼 수 없을 때, 화풍이 다를 때(실사·평면 등), 형태가 눈에 띄게 깨졌을 때. 장면 설명을 고치거나 `--seed`를 바꿔 1회까지 (1회 약 47분, 모든 시도가 `hero-image.md`에 남음)
- **alt 텍스트**: 그림 장면을 구체적으로 (`Illustration of …`)
- **메타데이터**: Google은 AI 생성 이미지 IPTC 표시를 전자상거래 상품 이미지에만 요구 (2026-10-22 확인) → 따로 넣지 않음
- **생성 실패 시**: 엔진 빌드·다운로드·생성이 실패하면 대표 이미지 없이 발행하고 `thumbnail`에 본문 그래픽을 임시로 지정. log.md '다음 할 일'에 기록해 다음 세션에서 대표 이미지를 넣고 `thumbnail`을 지움 (글 발행은 막지 않음)

### 본문 이미지

- **수량**: 대표 이미지를 빼고 3장 이상 (모든 유형, 예외 없음). 측정·비교 글은 5장 이상 목표. 대형 블로그 중앙값은 How-to 6장, 체험·측정 글 16장
- **종류**: 직접 찍은 스크린샷(컨테이너의 Chromium·Playwright나 Xvfb에서 실행한 GUI 앱 화면), 측정 그래프, 직접 만든 그래픽(일정 타임라인·영향 표·요금 비교 차트·확대 비교)을 우선. 개념 설명이나 장면이 필요하면 AI 생성 그림도 재량껏 넣고 3장에 셈 (대표 이미지와 같은 금지 사항)
- 터미널 화면 금지. 기업 로고·보도자료 이미지·남의 사진 금지 (저작권)
- **뉴스 칼럼**: 본문 3장 중 1장 이상은 직접 만든 그래픽(일정 타임라인·영향 표·요금 비교 차트)이나 직접 찍은 화면

### 공통

- 파일: `content/posts/images/{slug}/{내용}.webp` (예: `tts-speed-chart.webp`). `image1`·`screenshot`처럼 의미 없는 이름 금지. 본문에서는 `![구체적인 대체 텍스트](./images/{slug}/file.webp)`
- alt 텍스트: 이미지가 보여주는 내용이나 그 단계의 동작을 구체적으로 씀. 키워드 나열 금지. 이미지는 관련 문단 바로 옆에 둠
- 스크린샷에는 클릭할 위치를 표시하면 좋음. 계정 이름·이메일 같은 개인 정보는 가림
- **디자인**: 직접 만드는 그래픽(차트·타임라인·비교 그래픽·스크린샷 주석)은 ad-blog 디자인 시스템 **라이트 모드**(`src/styles/globals.css` `@theme`)로 만듦. 차트는 [tools/chart_style.py](tools/chart_style.py)를 import해서 그림 (토큰을 globals.css에서 읽음, 1200×675·WebP 저장 포함). 2026-10-19부터 새로 만드는 이미지에 적용, 기존 글 이미지는 그대로 둠
  - 색은 토큰만 사용: 배경 `background`, 제목·행 이름·값 라벨 `foreground`, 부제·눈금·출처 `muted`, 격자선·축선·구분선 `border`, 여러 이미지를 붙인 캔버스 `surface`
  - 데이터 색은 의미 2가지: 강조할 계열(추천 앱·현재·지원 중) `accent`, 비교 대상·종료·기준 `muted`. 빨강·초록·주황 등 토큰 밖 색 금지. 계열이 3개 이상이면 색을 늘리지 않고 직접 라벨·패널 분리로 구분 (꼭 필요하면 `foreground`를 3번째 색으로)
  - 스크린샷 자체(앱 화면)는 그대로 두고, 클릭 위치 상자·화살표 같은 주석만 `accent`
  - 글꼴은 Inter(사이트의 OS 기본 글꼴 SF Pro·Segoe UI·Roboto 대체): 제목 bold, 라벨 semibold. 막대 모서리 6px(`rounded-md`)
  - 구성: 왼쪽 위 제목·부제 → 그래프 → 구분선 아래 출처, 오른쪽 아래 사이트 이름(`ToolProof`). 범례 대신 막대 옆 직접 라벨
  - 금액 라벨: matplotlib는 한 텍스트에 `$`가 두 개 있으면 그 사이를 수식으로 그려 `$`가 사라짐 → `\$`로 씀 (2026-10-28 세션 59)

## 파일·frontmatter

- 파일: `content/posts/{slug}.mdx`. slug는 영문 소문자·숫자·하이픈, 주 검색어 단어 3~6개 (예: `chatgpt-memory-not-working`). 날짜·연도 넣지 않음 (URL은 바꾸지 않기 위해)

```mdx
---
title: How to Turn Off ChatGPT Memory
description: Step-by-step instructions to pause, turn off, or clear ChatGPT memory on web and mobile, plus what happens to chats you already had.
category: ai-tools
createdAt: 2026-10-11T14:05:00Z
tags:
  - ChatGPT
  - privacy
  - settings
---
```

- `category`: `ai-tools`(AI 끄기·AI 개인정보·오프라인 AI, 표시 이름 AI Privacy & Offline AI), `software`(브라우저의 AI, 표시 이름 AI in Browsers), `news`(뉴스 칼럼, 표시 이름 AI Privacy News. 2026-12-03 주제 통합으로 AI 통제·프라이버시 밖 주제는 어느 카테고리에도 쓰지 않음. AI·앱 뉴스도 여기에 둠)
- `createdAt`: 글을 커밋하는 시점의 **UTC 시각** (`date -u +%Y-%m-%dT%H:%M:00Z`). 화면에는 방문자 시간대 기준 날짜로 표시되고(한국 06:40에 쓴 글은 한국에서 그날, 미국에서 전날 날짜), 목록은 시각까지 비교해 최신순 정렬. 날짜만 쓰지 않음 (UTC 자정으로 저장되어 시간대와 무관하게 고정 표시되고, 그날 가장 오래된 글로 정렬됨)
- `tags`: 3~6개, 제품명·주제 (관련 글 계산에 사용). 같은 대상은 기존 글의 태그 표기를 그대로 씀 (`Chrome`과 `Google Chrome`처럼 나뉘면 관련 글이 끊김). `link_audit.py`의 태그 항목에서 기존 태그·비슷한 태그 확인
- `hub: true`: 클러스터 허브 글에만 씀 ([clusters.md](clusters.md) 표의 `허브` 칸과 같게). 홈 상단 "Start here"에 항상 고정됨 (2026-10-24). 빠지거나 허브가 아닌 글에 있으면 `link_audit.py`가 "허브 표시" 문제로 알림
- `thumbnail`: 쓰지 않음 (본문 첫 줄의 대표 이미지가 썸네일). 대표 이미지 생성에 실패했을 때만 임시로 씀 ([대표 이미지](#대표-이미지))
- 내용을 크게 고쳤을 때만 `updatedAt` 갱신. 오탈자 수정, 제목·설명만 바꾼 경우, 날짜만 바꾸는 갱신은 제외 (내용 변화 없이 날짜만 바꾸는 것을 Google은 경고 신호로 봄). 발행일과 같은 UTC 날짜에 수정했다면 `updatedAt`에도 시각을 씀 (수정일 < 발행일이면 빌드 에러). 2026-11-01부터 `updatedAt`을 바꾸면 그 글이 RSS 피드(최근 변경순 20개) 맨 앞에 다시 오르고 `pubDate`·sitemap `lastmod`가 함께 바뀌어 Google에 변경을 알림 → 날짜만 바꾸는 갱신을 더 조심 (traffic-playbook V7)

## 링크

- 내부 링크: 관련 글이 있으면 How-to·측정 글은 4개 이상, 그 밖의 글은 2개 이상 연결 (`/posts/{slug}`)
- **클러스터 규칙** ([clusters.md](clusters.md#규칙), 2026-10-22): 허브 → 클러스터의 모든 상시 글, 상시 글 → 허브 + 같은 클러스터 글 1개 이상, 뉴스 칼럼 → 같은 클러스터 상시 글이나 허브 1개 이상. 모든 글은 다른 글에서 링크 2개 이상을 받고, 새 글은 이미 색인된 같은 클러스터 글에서 1개 이상 받음 (새 URL을 Google이 빨리 발견하게)
- 역링크는 링크할 문단에 내용이 이어지는 1문장을 더해서 넣음 (목록 끝에 "Related" 링크만 붙이지 않음). 이 정도 추가는 `updatedAt`을 바꾸지 않음
- 한 문단의 내부 링크는 4개까지. 이미 4개인 문단에는 역링크를 더하지 않고, 내용이 이어지는 다른 절에 넣거나 같은 주제끼리 새 문단으로 나눔 (2026-11-05: 색인된 같은 클러스터 글이 적어 `gemini-gems-to-skills`의 한 문단에 역링크가 12개·373단어로 쌓였던 사례. 세션 80에서 문장·링크는 그대로 두고 3문단으로 나눔)
- 허브 글: 같은 클러스터 상시 글이 3편 쌓이면 허브 글(`Best Free {분야} Tools` 등)을 만들어 개별 글을 모두 연결하고, 새 측정이 생길 때마다 갱신 ([traffic-playbook.md](traffic-playbook.md) 3번)
  - 허브 갱신은 요약 표 행만 더하지 않고 개수가 들어간 곳(설명·첫 두 문단·요약 표 위 문장·작업별 그림·How we tested 시험 파일 목록·상황별 추천)을 함께 고침. 새 상시 글을 발행하는 일반 세션이 표 행만 넣고 다음 개선 세션이 나머지를 맞춤 (2026-11-28 세션 106: `free-image-converter-photo-tools`가 표에는 11개 작업, 설명·첫 문단·그림에는 9개로 2주 가까이 어긋나 있었음)
- 점검: `python3 -I apps/ad-blog/experiment/tools/link_audit.py --only-problems`
- 앵커 텍스트: 링크 대상이 드러나게 씀 (`our test of 8 offline transcription models`). "click here"·"this article"·"read more" 금지, 링크를 연달아 붙이지 않음
- 외부 링크: 1차 출처 위주. 경쟁 블로그·제휴 링크 금지

## AdSense 정책

- 금지 주제: 해킹·크랙·불법 다운로드·유료 기능 우회·탈옥(jailbreak)·성인·도박
- 광고 클릭 유도 문구 금지, 광고처럼 보이는 링크·버튼 금지
- 남의 글·이미지 복제 금지, 짧게 인용할 때는 출처 표시
- **편집 정책 페이지와 어긋나지 않게** (2026-11-01): [/editorial-policy](../content/pages/editorial-policy.mdx)는 독자에게 한 공개 약속. 제휴(affiliate) 링크·유료 게재 금지, "we tested"는 직접 실행한 것만, 견해는 `Our take`에만, 대표 그림은 장식(측정 결과처럼 보이게 쓰지 않음), 의미 있는 수정에만 `updatedAt`. 이 규칙을 바꾸면 페이지도 같은 PR에서 고침
- **대량 생산처럼 보이지 않게** (2026-11-01, AdSense "가치가 별로 없는 콘텐츠" 거절): 같은 질문에 답하는 글을 새로 쓰지 않고 기존 글을 고침, 며칠짜리 화제 칼럼 금지, 같은 구성·같은 제목 틀을 여러 글에 찍어 내지 않음. 발행 속도는 README 결정사항(2026-11-18부터 주 2편)

## 발행 후 개선

개선 세션([README.md](README.md#개선-세션), 목·일 정기 세션, 2026-11-18부터)에서 합니다. `gsc_report.py`로 글별 검색어·노출·CTR·순위를 확인합니다. 고친 내용은 [traffic-playbook.md](traffic-playbook.md) 검증 기록에 추가하고, 28일 후 `gsc_report.py --compare`로 판정해 효과가 확인된 방법은 노하우와 이 가이드에 반영합니다. 한 글에는 한 번에 한 가지만 바꿉니다.

- 노출은 있는데 CTR이 낮은 글(노출 100회 이상이고, 비슷한 순위의 다른 글보다 CTR이 낮음): 실제 노출 검색어에 맞춰 제목·설명을 고침
- 8~20위 검색어: 그 검색어를 다루는 소제목·FAQ를 보강 (2페이지 이하에는 클릭이 거의 없음)
- 예상하지 못한 검색어로 노출되면 그 검색 의도를 다룰 새 글 후보로 backlog에 추가
- 직접 측정·실행 화면을 더하거나 빼서 글의 검증 유형이 바뀌면 사실 확인표의 `검증 유형` 줄을 고치고 `YYYY-MM-DD부터`를 적음 (가설 H3, [작성 전 브리프](#작성-전-브리프))
- 버전·메뉴가 자주 바뀌는 주제(브라우저·OS·AI 앱)는 다음 메이저 업데이트 후 다시 확인. 측정에 쓴 데스크톱 앱의 새 판은 `tools/app_versions.py`로 찾고, 다시 시험하면 같은 시나리오·입력 파일로 돌려 이전 판과 결과를 나란히 씀 (예: `turn-off-ai-in-brave` 1.98 → 1.99, `turn-off-copilot-in-edge` 156 → 157). 본문에 앱 버전을 `{앱 이름} {버전}`(예: `GIMP 3.2.6`) 모양으로 한 번 이상 써야 도구가 시험 판을 읽음

## 발행 전 체크리스트

기계적으로 확인할 수 있는 항목(frontmatter·제목·설명 길이·대표 이미지·본문 이미지 수·코드 블록·금지 표현·내부 링크·사실 확인표 줄·Trends 값·출처 머리말·clusters.md·link_audit·lint/test/build·빌드 HTML·og 이미지)은 `python3 -I apps/ad-blog/experiment/tools/prepublish_check.py --slug {slug} --build`가 확인함 (2026-11-18, 결정론적 방식). FAIL 0이 될 때까지 고치고 WARN은 읽고 판단. 사실 정확성·1차 출처 확인·직접 실행과 문서 기반의 구분·문장 품질은 아래 목록으로 세션이 직접 확인

- [ ] 브리프(클러스터·역할, 가장 구체적인 주 검색어, 검색 의도, 상위 결과 유형과 빈틈, 채널, 차별점, 내부 링크 계획)를 사실 확인표 맨 위에 기록했다
- [ ] 사실 확인표 제목 다음 줄에 검증 유형(검증형·일부·조사형)과 주 검색어 줄을 적고, `keyword_trends.py`로 주 검색어 Trends 값을 더했다 ([작성 전 브리프](#작성-전-브리프), 가설 H3·H6)
- [ ] 사실마다 1차 출처를 이번 세션에서 확인했다
- [ ] 본문 외부 링크가 깨지거나 다른 문서로 옮겨지지 않았다: `python3 -I apps/ad-blog/experiment/tools/extlink_check.py --slug {slug} --only-problems` (리디렉트되는 긴 주소는 최종 주소로, 확인 불가 도메인은 README 인프라 상태 참고. 2026-11-07)
- [ ] 직접 실행한 내용과 문서 기반 내용을 구분해서 썼다
- [ ] 모든 방법을 비개발자가 따라 할 수 있다: 명령어·코드·코드 블록·패키지 관리자 없음, 전문 용어는 처음 나올 때 풀이
- [ ] 제목은 검색형 60자·피드형 75자 이내(주 검색어는 앞쪽), 설명 140~160자(차별점 포함)
- [ ] 제목은 주제만 썼다: 콜론·대시로 붙인 부제(`: What It Means for You`)·괄호(`(6 Tools Tested)`) 없음
- [ ] 첫 2~3문장에서 답을 주고, 소제목마다 첫 문장이 그 소제목의 답이다
- [ ] `##` 소제목 3개 이상, 방법·도구가 3개 이상이면 요약 표가 있다
- [ ] FAQ는 본문에 없는 실제 질문만 넣었다 (없으면 생략)
- [ ] 본문 첫 줄이 AI 생성 대표 이미지(2.5D 공통 화풍, 1280×720, 글자·로고 없음)이고 `thumbnail`은 비웠다. 생성 기록이 `tests/{slug}/hero-image.md`에 있다 (생성 실패 시 이미지 섹션의 임시 처리 + log.md 기록)
- [ ] 대표 이미지를 뺀 본문 이미지가 3장 이상이다 (측정·비교 글은 5장 목표). 직접 만든 그래픽은 디자인 시스템 라이트 모드 토큰만 썼다
- [ ] 내부 링크(가능한 경우)는 설명형 앵커 텍스트로, 외부 출처 링크도 넣었다
- [ ] 새 글을 [clusters.md](clusters.md) 표에 넣었고, 이미 색인된 같은 클러스터 글에서 링크를 받는다. `link_audit.py --only-problems`에 새 글 문제가 없다
- [ ] 소제목 첫 문장이 떼어 읽어도 통하는 답이고, 측정값은 도구·버전·날짜·표본 수와 함께 한 문장으로 썼다 ([AI 답변 인용](#ai-답변-인용))
- [ ] (스킬이 있으면) `searchfit-seo:seo-check`를 새 MDX에 실행해 지적을 확인했다. 우리 규칙과 다른 지적(FAQ 구조화 데이터·키워드 반복 등)은 따르지 않음
- [ ] 금지 표현·이모지·가상 체험담 없음
- [ ] (뉴스 칼럼) 독창 요소가 1개 이상 있고, 견해는 `Our take`에만 있어 사실과 섞이지 않았다
- [ ] (뉴스 칼럼) 사실은 공식 발표·문서에 링크했고, 언론 단독 보도는 "{매체} reported"로 구분했다
- [ ] `pnpm --filter @jinho-blog/ad-blog build` 통과, 생성된 HTML에서 제목·설명·JSON-LD 확인
- [ ] 측정 스크립트·결과·사실 확인표(주장 → 출처 → 확인 방법)를 `experiment/tests/{slug}/`에 저장 (큰 다운로드 파일은 제외)
