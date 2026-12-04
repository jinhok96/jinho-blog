# AdSense 승인 기준 전면 검수 + 블로그 강의 스킬 적용 검토 (2026-12-04)

사용자 요청(2026-12-04): 블로그 강의 스킬(`blog-revenue-playbook`, 로알남 강의 8편 정리)에서 ToolProof에 쓸 수 있는 것을 적용하되 **타깃은 영어권, 검색엔진은 Google·Bing 기준**(네이버·다음 전용 팁 제외). 주제 통합(2026-12-03) 뒤 방향을 다시 잡기 위해 **글 전체를 AdSense 승인 수준으로 검수**.

- 대상: 글 23편 + 정적 페이지 4개 (`about`·`contact`·`editorial-policy`·`privacy`), 라이브 사이트 `https://tool-proof.com`
- 근거: 이 디렉터리 문서(README·writing-guide·traffic-playbook), 점검 도구(`link_audit`·`stale_check`·`dup_check`), 라이브 사이트 응답, 글별 사실 확인표의 검증 유형 줄
- 이번 PR에서 고친 것과 후속 작업을 [우선순위](#우선순위)에 나눠 적음

## 결론

1. **글 한 편의 품질은 AdSense 기준에서 약점이 아님.** 23편 모두 1,500~4,200단어, 1차 출처 링크, `How we tested`/`How we checked` 절(22편), 요약 표·단계 목록·대표 이미지가 있고, 내부 링크 문제 0, 글끼리 같은 문장 2개뿐(최대 겹침 6.4%, 허브).
2. **가장 큰 약점은 '직접 경험'의 깊이와 '신선도'.**
   - 23편 중 **조사형(문서 대조만) 10편, 일부 3편**. 계정·기기가 없는 클라우드 컨테이너에서 써서 "We don't have a Google account in our test setup" 같은 문장이 여러 글에 반복됨. 정직하지만, Google이 말하는 '고유 가치'(직접 경험)는 공식 도움말 요약과 차이가 작음
   - 편집 정책 페이지가 "Chrome 새 판·Windows 월간 업데이트 뒤 다시 확인한다"고 약속하는데, 브라우저 글이 Chrome 155~157·Edge 157·Firefox 160에서 멈춤(지금 Chrome 159, Firefox 161). 두 글은 본문에 "11월 17일(19일 주)에 다시 확인하겠다"고 적고 지키지 못함
   - 날짜가 지난 핵심 조언: `gemini-gems-to-skills`가 "11월 17일 전에 옮기라"를 결론으로 두고 있었음 → **이번 PR에서 고침**
3. **스킬은 사용자 결정으로 전면 적용** (2026-12-04, "빼지 말고 있는 대로"). 하루 1편 예약 발행(매일 다른 시각)·승인 전 전문 주제 우선·키워드 6종 개별 글·FAQ 스키마·alt 키워드·전면 광고·외부 유입이 들어감. 재승인에 불리할 수 있는 항목은 아래 표 '위험' 칸에 적음. Claude가 하지 않는 것은 남의 기사 재각색·번역과 리뷰가 없는 글의 Review 스키마 2가지뿐.

## 블로그 강의 스킬 팁 분류

**2026-12-04 사용자 결정으로 다시 분류**: 처음 판(같은 날)은 정책 위험이 있는 팁을 뺐지만, 사용자가 "빼지 말고 있는 대로" 적용하라고 정함. 이제 분류는 **적용**(새로 들임) / **이미 적용** / **제외-엔진**(사용자 조건: 네이버·다음 전용, 워드프레스 플러그인 조작) / **하지 않음**(Claude가 하지 않는 2가지, 이유 적음). 우선순위는 README 결정사항 '블로그 강의 스킬 전면 적용' 행. 스킬 원문 위치는 `SKILL.md` 절 번호.

정책 위험이 남아 있는 항목은 '위험' 칸에 적음. 지난 AdSense 거절 사유(Low value content, 대량 생산 콘텐츠)와 겹치는 항목이 있어 재승인에 불리할 수 있음 — 사용자가 알고 정한 것으로 기록.

| 스킬 팁 | 분류 | ToolProof에서 | 위험 |
| --- | --- | --- | --- |
| 기기에 서툰 40대 이상 타깃 (§0) | 이미 적용 | 독자 "비개발자" | |
| 서툰 사용자는 Edge → Bing (노트 §1) | 적용 | 주간 점검 '검색엔진별 유입 비중', Microsoft 쪽 주제 우선 | |
| 공략 엔진 네이버 + 빙 (§0) | 제외-엔진 | Google·Bing (사용자 조건) | |
| 사이트 하나에 주제 하나 (§0) | 이미 적용 | AI 통제·프라이버시 | |
| 하루 20~50편 이상 AI 발행 (§0, §2) | 적용 (사용자 정정) | 같은 날 사용자 정정: "20편은 처음 10편 등록 후 하루 1편씩 올라가게 하라는 뜻" → 기존 23편이 첫 묶음, 이후 **하루 1편** (`session_start.py` `DAILY_POSTS = 1`) | |
| 승인용: 생소한 전문 분야 제목 30개를 AI로 뽑아 작성 (§2 방식 1-1) | 적용 | 사용자 결정 "승인 전에는 상업적인 글보다 전문적인 주제": AI·프라이버시 주제 안에서 원리·차이를 설명하는 전문 정보 글 제목 후보를 뽑아 하루 1편씩. 행동 유발형·오타·사이트 주소 글은 승인 뒤 | |
| 승인용: 기사 재각색(1-2), noindex 기사 번역 붙여넣기(1-3) | **하지 않음** | 남의 기사 문장·구성을 옮기는 것은 저작권 침해. 뉴스는 지금처럼 1차 출처를 읽고 독자 영향으로 새로 씀 | |
| 1~10번 즉시, 11~20번 예약 발행, 시간은 조금씩 변경 (§2) | 적용 | 02시 세션이 쓴 글의 `createdAt` = `session_start.py`가 뽑은 그날 07:00~22:59 KST 임의 시각. 빌드는 지난 `createdAt`만 내보내고(post service `isVisible`), 매시간 `scheduled-publish.yml`이 공개 시각이 지난 글을 재배포·IndexNow 제출. Vercel 배포 훅 secret은 사용자 | |
| 정공법: 3~4주 쓰고 심사 요청 (§2 방식 2) | 적용 | 하루 1편 시작일부터 3~4주 뒤 사용자에게 재신청 안내 (README 재신청 조건 3개보다 우선) | 색인·관심 신호가 부족한 채로 신청 |
| 메인 도메인 3개 동시 운영 (§1-2) | 적용 (사용자 할 일) | 추가 도메인 2개 구입·연결은 사용자 결정·결제 | |
| 첫 승인은 루트 도메인 → 서브도메인 자동 (§1-2) | 이미 적용 | `tool-proof.com` 루트 | |
| 기능성 사이트 (§2 방식 3) | 적용 (선택) | 강의도 2026-05 기준 거절이 많다고 함. 사용자가 원하면 별도 진행 | |
| 황금 키워드 4원칙 (§3-2) | 이미 적용 | 롱테일·행동 유발형(turn off·delete·download·sign in) | |
| 경쟁 척도는 발행량, 중소형 키워드 (§3-2·4) | 이미 적용 | 브리프 '상위 결과' | |
| **키워드 6종 + 관련 질문을 각각 글로** (§3-3) | 적용 | 메인·서브·**오타**·동의어·사이트 주소(`https://www.…/` 형식 포함)·미래(다음 판) + 관련 질문을 주제마다 따로 발행 | 같은 질문 중복 글, 오타 제목은 품질 신호 |
| 자동완성 조합 제목, 엔진별 자동완성 (§3-1·5, §4) | 이미 적용 + 적용 | 제목 = 주 검색어 그대로(포커스 키워드 = 제목) | |
| 주간 엔진 비중 점검 (§6) | 적용 | README 주간 SEO 점검 | |
| 본문 H1 금지, 숫자·불릿·표, 디스크립션 160자 (§4) | 이미 적용 | | |
| 이미지 제목·alt·설명 `키워드 사진N` (§4) | 적용 | alt `{주 검색어} image N` (영어) | 키워드 반복 |
| 공식 사이트 캡처 3장 (§4) | 적용 | 공식 페이지·설정 화면 캡처 3장 | |
| AI 썸네일 대표 이미지 (§4) | 이미 적용 | CPU 생성 1장 약 47분. 공개 시각 전에 못 만들면 제목 자동 썸네일(`--no-hero`) | |
| 스키마: FAQ (§4) | 적용 | `## FAQ` 절에서 FAQPage JSON-LD 자동 생성(코드) | Google은 FAQ 리치 결과를 보이지 않음(효과 작음) |
| 스키마: 기사 (§4) | 이미 적용 | `BlogPosting` | |
| 스키마: 상품 리뷰 (§4) | **하지 않음** | 실제 리뷰·평점이 없는 글에 Review를 넣으면 별점을 지어내는 것. 실제로 비교·평가한 글에만 넣을 수 있음 | |
| 포커스 키워드·Rank Math 50점 (§4) | 제외-엔진 | 워드프레스 플러그인 | |
| `/PL` 행동 버튼 + 전면 광고 (§4) | 적용 | 공식 신청·다운로드·설정 페이지로 가는 링크를 첫 화면에, AdSense 전면 광고(vignette) 켜기는 사용자 AdSense 화면 | 광고 클릭 유도로 보이면 정책 위반 — 버튼에 광고 문구를 쓰지 않음 |
| 외부유입 병행, 같은 검색어 여러 플랫폼 차지 (§5) | 적용 (사용자 할 일) | 지식인·카페·브런치는 네이버라 제외, 영어권 대응은 Quora·Reddit 답변·Medium. 게시는 사용자 계정 | 스팸 링크로 보이면 커뮤니티 제재 |
| 대량 백링크 금지, 권위 링크 1개 (§5) | 이미 적용 | | |
| 구글 노출용 낙장 도메인 (§7) | 적용 (사용자 판단) | 구입은 사용자 | 만료 도메인 악용 정책 |
| 재방문 정보성 글 먼저 (§7) | 이미 적용 | | |

## 사이트 단위 검수 (AdSense 기준)

| 항목 | 상태 | 근거 | 조치 |
| --- | --- | --- | --- |
| 신뢰 페이지 (소개·연락처·편집 정책·개인정보) | 양호 | 모두 푸터에서 연결, sitemap에 있음, 연락 이메일 공개, 광고 쿠키·동의 안내 있음 | 편집 정책의 주제 예시 한 줄이 통합 전 주제("convert a file", "support end date") → **이번 PR에서 고침** |
| 기술 SEO (Google) | 양호 | robots 허용·sitemap 31 URL(글 23·카테고리 3·페이지 4·홈)·`index, follow`·canonical·JSON-LD·`ads.txt` 200 (2026-12-04 확인) | 없음 |
| 기술 SEO (Bing) | 사이트 쪽 문제 없음 | Bing Webmaster Tools 등록, IndexNow 키 파일 200, 배포마다 자동 제출(12-03 성공). 2026-11-17 사용자 확인: Bing도 제출을 받지만 크롤링 0 | 사이트에서 더 할 것 없음. Bing 크롤링 재개 여부는 V11 판정 때 함께 봄 |
| 직접 경험 | **약함** | 조사형 10편·일부 3편. "계정·기기가 없어 도움말 기준"이라는 문장 반복 | P1·P2 재시험. 실행 환경: 클라우드 세션 + `agent-browser` (아래 '사용자 결정') |
| 신선도·공개 약속 | **약함** | 브라우저 글 시험 판이 1~3판 뒤처짐, 본문에 날짜를 박은 재확인 약속 2곳 미이행, Gems 글 결론이 지난 날짜 | Gems 글 이번 PR. 브라우저 재시험 P1 |
| 대표 이미지 | 3편 없음 | `turn-off-ai-in-chrome`·`free-offline-ai-tools`·`transcribe-audio-offline-free` (가장 오래된 글이자 클릭이 난 글) | P2 (재시험과 함께) |
| 제목 규칙 | 1편 위반 | `check-if-image-is-ai-generated` 콜론 부제 `: SynthID and C2PA` | **이번 PR에서 고침** (제목만 → `updatedAt` 그대로) |
| 주제 적합성 | 양호 | 23편 모두 AI 끄기·AI 데이터·오프라인 AI. `chrome-autofill-settings`는 일반 자동 완성 비중이 크지만 Gemini 양식 채우기 절이 있어 유지 | 없음 |
| slug·제목 불일치 | 1편 | `google-gmail-photos-ads` ↔ 제목 'Google Personal Intelligence Settings…' | 그대로 둠 (URL 변경 비용이 큼, 색인 대기 글) |
| 작성자 정체성 | 결정됨 | 브랜드 `By ToolProof`, 실존 운영자 정보 공개 없음 | 2026-12-04 사용자 결정: 작성자 ToolProof 유지 |

## 글별 검수

검증 유형은 `tests/{slug}/` 사실 확인표의 값. 우선순위 P1(재신청 전 필수)·P2(재신청 전 권장)·P3(정기 점검으로 충분).

| 글 | 검증 유형 | 마지막 수정 | 발견 | 조치 |
| --- | --- | --- | --- | --- |
| `turn-off-ai-in-chrome` (클릭 1위) | 일부 | 10-17 | Chrome 155·156 기준, 지금 159. 대표 이미지 없음 | **P1** Chrome 159 재확인 + 대표 이미지 |
| `free-offline-ai-tools` (허브, 클릭) | 검증형 | 10-17 | 모델은 직접 측정했지만 앱(LM Studio·Jan) 단계는 문서 기준. 대표 이미지 대신 그래프를 `thumbnail`로 씀 | P2 앱 직접 설치·화면 + 대표 이미지 |
| `transcribe-audio-offline-free` (클릭) | 검증형 | 10-11 | 본문에 "앱을 설치하지 않았다"고 적음, **이미지 0장**(대표 이미지 포함) | **P1** Vibe·Buzz 설치해 같은 녹음 시험·화면 3장 이상 + 대표 이미지 |
| `image-to-text-offline-free` | 검증형 | 10-25 | NAPS2는 측정, Snipping Tool·Live Text는 문서 기준 | P2 Windows Snipping Tool 직접 시험 |
| `chrome-autofill-settings` | 검증형 | 11-07 | Chrome 156·157 기준. 본문 "Chrome 158(11-17)에 다시 확인" 약속 미이행 | **P1** Chrome 159 재확인, 약속 문장 정리 |
| `turn-off-copilot-in-edge` | 검증형 | 11-06 | Edge 157 기준. 본문 "Edge 158 뒤 다시 확인" 약속 미이행 | **P1** 최신 Edge 재확인 |
| `turn-off-ai-in-firefox` | 검증형 | 11-11 | Firefox 160 기준, 161(11-24) 출시 | P2 |
| `turn-off-ai-in-brave` | 검증형 | 11-07 | Brave 1.99 기준 | P2 `app_versions.py`로 새 판 확인 |
| `gemini-gems-to-skills` | 검증형 | **12-04** | 결론("11-17 전에 옮기라")이 지난 날짜, Keep Activity 필수·공유 불가·Workspace 보류 설명이 바뀐 문서와 다름 | **이번 PR**: 12-04 문서로 고침. **P1** 12-17 삭제 뒤 다시 갱신(삭제 뒤 할 일 중심) |
| `turn-off-ai-in-windows-11` | 조사형 | 10-24 | 문서 기준, 수정 기록 없음 | P2 Windows 11 실제 설정 화면 확인 |
| `turn-off-copilot-in-word` | 조사형 | 10-23 | 문서 기준 | P2 Word 실제 화면 확인 (환경 있으면) |
| `turn-off-gemini-in-gmail` | 일부 | 10-22 | 6주 넘게 재확인 없음, Gmail AI 변경이 잦음 | P2 `source_diff.cjs`로 출처 재확인 |
| `turn-off-meta-ai-instagram` | 조사형 | 10-24 | 6주 넘게 재확인 없음 | P2 출처 재확인 |
| `turn-off-apple-intelligence-iphone` | 조사형 | 10-27 | 기기 없음 | P3 (iOS 27.3 나오면) |
| `siri-history-on-iphone` | 조사형 | 11-09 | 기기 없음 | P3 |
| `ios-27-2-siri-ai-memory` (칼럼) | 조사형 | 12-02 | 양호 | P3 |
| `turn-off-gemini-on-android-phone` | 조사형 | 11-21 | 기기 없음 | P3 |
| `turn-off-gemini-apps-activity` | 조사형 | 11-21 | 양호 | P3 |
| `google-gmail-photos-ads` | 조사형 | 12-02 | 양호, slug 불일치(위) | P3 |
| `gemini-connected-apps` (칼럼) | 조사형 | 11-18 | 양호 | P3 |
| `turn-off-ai-features` (허브) | 일부 | 11-28 | 양호. 하위 글 재시험 뒤 표의 메뉴 이름 함께 갱신 | P1 하위 글 갱신 때 같이 |
| `duckduckgo-no-ai` | 검증형 | 11-01 | 양호 | P3 |
| `check-if-image-is-ai-generated` | 검증형 | 10-29 | 제목 콜론 부제 | **이번 PR**: 제목 정리. P3 SynthID·Inspect 화면 재확인 |

## 우선순위

**이번 PR에서 한 것**

- `gemini-gems-to-skills`: Google 문서 3개(전환 FAQ·skills 도움말·Workspace 관리자 문서)를 12-04에 다시 받아 바뀐 사실 반영, 결론을 '12월 17일 전에 할 일'로, `updatedAt` 갱신. 출처 사본 `tests/gemini-gems-to-skills/sources-2026-12-04/`
- `check-if-image-is-ai-generated` 제목 콜론 부제 제거
- 편집 정책 페이지 주제 예시를 통합 뒤 주제로
- 블로그 강의 스킬 전면 적용: README 결정사항 행, `session_start.py` 하루 1편·임의 공개 시각, 예약 공개(빌드 필터·매시간 워크플로), FAQPage JSON-LD(코드·테스트), writing-guide 규칙, 루틴 지시, README 주간 SEO 점검 '검색엔진별 유입 비중'

**P1 — AdSense 재신청(빨라야 2027-01-11) 전에 끝낼 것**

1. 브라우저 글 재시험: `turn-off-ai-in-chrome`·`chrome-autofill-settings`(Chrome 159), `turn-off-copilot-in-edge`(최신 Edge). 본문의 지난 재확인 약속 문장 정리. 허브 표 메뉴 이름 함께
2. `transcribe-audio-offline-free`: 데스크톱 앱 실제 설치·같은 녹음 시험·화면 3장 이상·대표 이미지
3. `gemini-gems-to-skills`: 12-17 Gems 삭제 뒤 다시 갱신

**P2 — 재신청 전 권장**: 조사형 중 실제 화면을 만들 수 있는 글(Windows 11·Word·Snipping Tool·LM Studio)을 검증형으로, 대표 이미지 없는 3편, Firefox·Brave 새 판, 6주 넘게 재확인 안 한 출처(Gmail·Instagram)

**P3**: 정기 개선 세션의 `source_diff.cjs`·`stale_check.py` 순환으로 충분

**진행 (2026-12-04 2차 PR `content/refresh-all-posts`, 글 본문만 — 이미지는 사용자 지시로 제외)**

- P1-1 완료: 실제 Chrome 158·Edge 158(Windows, 새 프로필, `agent-browser`)·Chromium 158 소스로 `turn-off-ai-in-chrome`(Skills in Chrome 절·Auto Browse)·`chrome-autofill-settings`(158 새 스위치 5개)·`turn-off-copilot-in-edge`('What changed in Edge 158?' 절) 재확인. 지난 재확인 약속 문장 정리, 허브 `turn-off-ai-features` 같이 갱신. 시험 판은 159가 아닌 158(로컬 설치판·Stable 기준)
- P2 새 판: Firefox 161(AI 변경 없음)·Brave 1.100.62 확인, NAPS2 8.6.1(재측정은 안 함, 본문에 밝힘)
- P2 출처 재확인: 남은 글 전부 `source_diff.cjs`·렌더 사본·curl 사본으로 대조. 바뀐 사실 반영 — Gemini 'Gemini History' 메뉴 이름(컴퓨터), Privacy Hub 12-02, Google 개인정보처리방침 11-30, Apple 보안 노트 추가·iOS 27.2.1, Gmail 무료 기능 8개 언어·지역 제한, Mac 가이드 'Siri AI (Beta)', SynthID 파트너에 Apple, ChatGPT 오디오 6분 제한, Chrome for Android 언어 조건. 바뀐 것이 없는 글(Windows 11·Word·DuckDuckGo·Siri 기록·Instagram)은 How we checked에 12-04 재확인 문장
- 문장 정리: "계정·기기가 없다" 반복 문장을 "로그인·실기기로 확인하지 않았다"로 바꿈(사실은 같음)
- 남은 것: P1-2(받아쓰기 앱 실제 설치·이미지), P1-3(12-17 뒤 Gems 글), 이미지 P2(대표 이미지 3편), 실제 화면 검증형 전환(Windows 11·Word·Snipping Tool·LM Studio). `prepublish_check.py`의 옛 글 FAIL(코드 표시·브리프 제목·대표 이미지)은 작성 당시 규칙 이전 항목이라 그대로 둠

## 사용자 결정 (2026-12-04 답함)

1. **실행 환경 → 클라우드 세션**: 시험·캡처는 지금처럼 클라우드 컨테이너에서, `agent-browser` 스킬(Chrome 자동 조작·접근성 트리·스크린샷, 클라우드 설치 절차 포함)로 함. 공개 페이지·로그인 없이 되는 설정 화면·웹 도구는 직접 실행해 검증형으로 바꾸고, 개인 계정(Google·Instagram 등)·Windows 앱·iPhone 화면처럼 클라우드에서 볼 수 없는 것은 1차 문서 기준으로 두고 본문에 그렇게 밝힘
2. **작성자 → `ToolProof`**: 브랜드 저자 그대로(`By ToolProof`, JSON-LD author Organization). 운영자 이름은 공개하지 않음 (2026-11-01 결정 유지)
