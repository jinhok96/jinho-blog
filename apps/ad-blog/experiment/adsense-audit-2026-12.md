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
3. **사이트 단위 신호(나이·관심·색인)는 README 재신청 조건 그대로가 맞음.** 스킬의 승인 요령 대부분(하루 20~50편 AI 발행, 기사 재각색·번역 붙여넣기, 스키마 일괄 생성)은 지난 거절 사유(Low value content, 대량 생산 콘텐츠 정책)와 정면으로 충돌해 적용하지 않음.

## 블로그 강의 스킬 팁 분류

분류: **적용**(이번에 규칙으로 넣음) / **이미 적용**(같은 규칙이 이미 있음) / **제외-엔진**(네이버·다음·국내 도구 전용) / **제외-정책**(Google 스팸·AdSense 정책 위험 또는 README 결정과 충돌). 스킬 원문 위치는 `SKILL.md` 절 번호.

| 스킬 팁 | 분류 | ToolProof에서 |
| --- | --- | --- |
| 수익은 광고 클릭 → 기기에 서툰 40대 이상을 노림 (§0) | 이미 적용 | 독자 결정 "비개발자"(2026-10-17). 강의의 CTR·CPC 수치는 한국 데이터라 미국에 그대로 옮기지 않음 |
| 서툰 사용자는 기본 브라우저 Edge → Bing을 씀 (노트 §1) | **적용** | Bing 유입 비중을 주간 점검에서 보고, 늘면 Bing 자동완성을 주 검색어 기준으로 (아래 '주간 엔진 점검'). Microsoft 쪽 주제(Edge·Windows·Word·Outlook)는 이 독자층과 겹침 → backlog 우선순위 판단에 씀 |
| 공략 엔진 네이버 + 빙, 구글 제외 (§0) | 제외-엔진 | 사용자 지시대로 Google·Bing. Google은 ToolProof 주 채널(Search Console 데이터) |
| 사이트 하나에 주제 하나 (§0, §1-4) | 이미 적용 | 2026-12-03 주제 통합(AI 통제·프라이버시). 카테고리 3개는 같은 주제 안의 구분이라 유지 |
| 하루 20~50편 이상 AI 발행 (§0, §2 방식 1) | 제외-정책 | 대량 생산 콘텐츠 정책 위반 위험. 지난 거절 사유가 바로 이 패턴(20일 53편). 주 1편 유지 |
| 승인용 글: 생소한 분야 제목 30개 AI 작성, 기사 재각색, noindex 기사 번역 붙여넣기 (§2 방식 1) | 제외-정책 | 남의 글 재가공·번역 = 복제·스크랩 콘텐츠. AdSense '가치 없는 콘텐츠'·Google 스팸 정책 정면 위반 |
| 1~10번 즉시 공개, 11~20번 예약 발행 (§2) | 제외-정책 | 발행 속도를 인위적으로 꾸미는 요령. 우리는 색인 속도 아래로 발행 |
| 정공법: 3~4주 심사 요청 없이 쓰다가 요청 (§2 방식 2) | 이미 적용 | 재신청 조건 ①운영 3개월 ②색인율 70% ③4주 연속 클릭 증가가 더 엄격함 |
| 첫 승인은 루트 도메인으로 → 서브도메인 자동 (§1-2) | 이미 적용 + 참고 | `tool-proof.com`이 루트. 사용자가 만들 비교군 블로그를 `*.tool-proof.com`으로 두면 승인을 공유하지만, 그러면 비교군이 독립 실험이 되지 않음 → 별도 도메인 권장 (사용자 판단) |
| 기능성 사이트로 승인 (§2 방식 3) | 제외 | 강의도 2026-05 기준 거절이 많다고 함. 해당 없음 |
| 황금 키워드 4원칙: 검색량 100~1,000, 행동 유발, 롱테일 (§3-2) | 이미 적용 | traffic-playbook 8번 "가장 구체적인 롱테일". `turn off …`·`delete …`·`disconnect …`가 영어권의 행동 유발형 |
| 경쟁 척도는 검색량이 아니라 발행량, 대형 대신 중소형 키워드 (§3-2·4) | 이미 적용 | 브리프 '상위 결과' 항목: 상위 5개가 도구 사이트·공식 문서면 더 구체적인 변형으로 |
| 키워드 6종: 메인·서브·오타·동의어·사이트 주소·미래 + 관련 질문 (§3-3) | **적용 (오타 제외)** | writing-guide 브리프에 '변형 점검' 추가: 동의어(turn off·disable·remove·get rid of·stop), 주소형(`myactivity.google.com gemini`, `chrome://settings/ai` 같은 설정 주소 검색), 미래형(다음 판 iOS 27.3·Chrome 160 → 반복 일정 노하우 4번과 같음), 관련 질문(People Also Ask·Bing 'People also ask' → FAQ 규칙과 같음). **오타는 제외**: Google·Bing이 철자를 자동 교정하고, 본문에 오타를 넣으면 품질 신호가 나빠짐 |
| 자동완성으로 제목 만들기, 엔진별 자동완성이 다름 (§3-1·5, §4) | 이미 적용 | `demand_check.py suggest`가 Google·Bing·YouTube 자동완성을 함께 봄 |
| 주간 점검: 유입 경로에서 엔진 비중 확인 → 많은 엔진의 자동완성 기준 (§6) | **적용** | README 주간 SEO 점검에 'Bing 유입 비중' 항목 추가 (GA4 유입 경로는 대시보드에 이미 있음) |
| 본문 H1 금지, H2·H3만 (§4) | 이미 적용 | writing-guide 구조 |
| 숫자·불릿·표 → AI 답변 노출 (§4) | 이미 적용 | writing-guide 'AI 답변 인용' |
| 디스크립션 160자 (§4) | 이미 적용 | 140~160자 (23편 모두 141~160자) |
| 이미지 alt에 `키워드 사진1`… (§4) | 제외-정책 | 키워드 반복 삽입. 우리는 장면을 설명하는 alt (접근성) |
| 스키마: FAQ·상품 리뷰·기사 일괄 생성 (§4) | 제외-정책 | FAQ 리치 결과는 2026-05-07부터 표시 안 됨(README), 리뷰가 아닌 글에 Review 스키마는 구조화 데이터 스팸. `BlogPosting`·`BreadcrumbList`만 유지 |
| 포커스 키워드 = 제목, Rank Math 50점 (§4) | 제외-엔진 | 워드프레스 플러그인 기준. 해당 없음 |
| `/PL` 행동 버튼 → 전면 광고 수익 (§4) | 제외-정책(지금) | 광고 클릭을 유도하는 버튼·전면 광고(vignette)는 README에서 끔. 설정 페이지로 바로 가는 **본문 링크**는 이미 씀(`myactivity.google.com/product/gemini` 등). vignette는 승인 뒤 수익 실험으로만 검토(사용자 결정) |
| 공식 사이트 캡처 3장 (§4) | 이미 적용 | 본문 이미지 3장 이상 규칙. 다만 조사형 글은 캡처가 아니라 직접 만든 그래픽 위주 → [우선순위](#우선순위) P1·P2 |
| AI 썸네일 대표 이미지 (§4) | 이미 적용 | 2.5D 대표 이미지 규칙. 빠진 3편은 아래 |
| 외부유입: 지식인·카페·브런치에 답변·링크 (§5) | 제외-엔진 + README 결정 | 네이버 전용. 영어권 대응(Reddit·Quora 답변)도 '사용자 게시 홍보 안 함'(2026-11-09) 결정과 충돌 |
| 권위 있는 링크 1개 > 대량 백링크 (§5) | 이미 적용 | 대량 백링크 없음 |
| 낙장(오래된) 도메인 매입 (§7) | 제외-정책 | Google 만료 도메인 악용 정책 위험 |
| 구글: 재방문이 일어나는 정보성 글로 먼저 노출 (§7) | 이미 적용 | 상시 글·허브 갱신 노하우 3번 |

## 사이트 단위 검수 (AdSense 기준)

| 항목 | 상태 | 근거 | 조치 |
| --- | --- | --- | --- |
| 신뢰 페이지 (소개·연락처·편집 정책·개인정보) | 양호 | 모두 푸터에서 연결, sitemap에 있음, 연락 이메일 공개, 광고 쿠키·동의 안내 있음 | 편집 정책의 주제 예시 한 줄이 통합 전 주제("convert a file", "support end date") → **이번 PR에서 고침** |
| 기술 SEO (Google) | 양호 | robots 허용·sitemap 31 URL(글 23·카테고리 3·페이지 4·홈)·`index, follow`·canonical·JSON-LD·`ads.txt` 200 (2026-12-04 확인) | 없음 |
| 기술 SEO (Bing) | 사이트 쪽 문제 없음 | Bing Webmaster Tools 등록, IndexNow 키 파일 200, 배포마다 자동 제출(12-03 성공). 2026-11-17 사용자 확인: Bing도 제출을 받지만 크롤링 0 | 사이트에서 더 할 것 없음. Bing 크롤링 재개 여부는 V11 판정 때 함께 봄 |
| 직접 경험 | **약함** | 조사형 10편·일부 3편. "계정·기기가 없어 도움말 기준"이라는 문장 반복 | P1·P2 재시험. 실행 환경 결정은 사용자에게 (아래 '사용자 결정') |
| 신선도·공개 약속 | **약함** | 브라우저 글 시험 판이 1~3판 뒤처짐, 본문에 날짜를 박은 재확인 약속 2곳 미이행, Gems 글 결론이 지난 날짜 | Gems 글 이번 PR. 브라우저 재시험 P1 |
| 대표 이미지 | 3편 없음 | `turn-off-ai-in-chrome`·`free-offline-ai-tools`·`transcribe-audio-offline-free` (가장 오래된 글이자 클릭이 난 글) | P2 (재시험과 함께) |
| 제목 규칙 | 1편 위반 | `check-if-image-is-ai-generated` 콜론 부제 `: SynthID and C2PA` | **이번 PR에서 고침** (제목만 → `updatedAt` 그대로) |
| 주제 적합성 | 양호 | 23편 모두 AI 끄기·AI 데이터·오프라인 AI. `chrome-autofill-settings`는 일반 자동 완성 비중이 크지만 Gemini 양식 채우기 절이 있어 유지 | 없음 |
| slug·제목 불일치 | 1편 | `google-gmail-photos-ads` ↔ 제목 'Google Personal Intelligence Settings…' | 그대로 둠 (URL 변경 비용이 큼, 색인 대기 글) |
| 작성자 정체성 | 판단 필요 | 브랜드 `By ToolProof`, 실존 운영자 정보·AI 작성 공개 없음(2026-11-01 사용자 결정) | 사용자 결정 2 |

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
- writing-guide 브리프 '변형 점검', README 주간 SEO 점검 'Bing 유입 비중' 추가

**P1 — AdSense 재신청(빨라야 2027-01-11) 전에 끝낼 것**

1. 브라우저 글 재시험: `turn-off-ai-in-chrome`·`chrome-autofill-settings`(Chrome 159), `turn-off-copilot-in-edge`(최신 Edge). 본문의 지난 재확인 약속 문장 정리. 허브 표 메뉴 이름 함께
2. `transcribe-audio-offline-free`: 데스크톱 앱 실제 설치·같은 녹음 시험·화면 3장 이상·대표 이미지
3. `gemini-gems-to-skills`: 12-17 Gems 삭제 뒤 다시 갱신

**P2 — 재신청 전 권장**: 조사형 중 실제 화면을 만들 수 있는 글(Windows 11·Word·Snipping Tool·LM Studio)을 검증형으로, 대표 이미지 없는 3편, Firefox·Brave 새 판, 6주 넘게 재확인 안 한 출처(Gmail·Instagram)

**P3**: 정기 개선 세션의 `source_diff.cjs`·`stale_check.py` 순환으로 충분

## 사용자 결정이 필요한 것

1. **실행 환경**: 지금까지 글은 계정·기기가 없는 클라우드 컨테이너에서 써서 조사형이 많음. 이 Windows PC(Windows 11·Edge·Chrome 설치)에서 도는 세션이 시험·캡처를 맡으면 P1·P2 대부분을 검증형으로 바꿀 수 있음. 개인 계정(Google·Instagram)이나 iPhone 화면은 사용자 손이 필요하므로 계속 문서 기준으로 둘지도 함께 정해야 함
2. **작성자 정체성**: 지금은 브랜드 `By ToolProof`만 있고 운영자·작성 방식 공개 없음(2026-11-01 결정). Google 지침은 '누가·어떻게' 만들었는지 밝히기를 권함. 운영자 이름(또는 닉네임)과 "AI 도구로 조사·초안, 시험은 직접 실행" 같은 작성 방식 공개를 소개 페이지에 넣을지
