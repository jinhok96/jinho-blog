# galaxy-ai-process-data-on-device — 브리프·사실 확인표

- 검증 유형 (가설 H3): **조사형** — Samsung·AT&T 도움말과 Samsung 뉴스룸·개인정보 정책 대조, 공식 페이지 캡처 2장. Galaxy 휴대폰 화면 확인 못 함
- 주 검색어 (가설 H6): `galaxy ai process data only on device` — 브리프 주 검색어

slug: `galaxy-ai-process-data-on-device` (2026-12-05 KST 정기 일반 세션 113, 토요일)

## 작성 전 브리프

| 항목 | 내용 |
| --- | --- |
| 클러스터·역할 | `ai-settings` 상시 글 (backlog '클러스터 공백 후보' Samsung Galaxy AI 끄기에서 세부 각도로) |
| 주 검색어 | `galaxy ai process data only on device` — 2026-12-04 `demand_check.py suggest`: Google·Bing·YouTube **3곳**. 하위 `… meaning`·`… on or off`·`samsung ai process data only on device`·`process data only on device from the galaxy ai settings`(Google), `how does galaxy ai work`·`how to remove galaxy ai`(Bing). 비교: `turn off galaxy ai` 3곳(하위 20개, 기종별 `s25`·`s26`·`a16` 등), `galaxy ai on device processing` Google·Bing |
| 하위 검색어 | galaxy ai process data only on device meaning / on or off, samsung ai on device processing, how does galaxy ai work, galaxy ai supported devices |
| 키워드 6종 | 메인 `galaxy ai process data only on device`(이 글). 서브 `turn off galaxy ai`(다음 변형 후보 → backlog), 동의어 `galaxy ai on device processing`(이 글 본문), 미래 `one ui 9 galaxy ai`(나중), 오타·사이트 주소는 승인 뒤 |
| 승인 전 주제 기준 | 전문 정보 글: 기기 처리와 클라우드 처리의 차이, 스위치가 실제로 바꾸는 것·바꾸지 않는 것, 클라우드 요청이 가는 곳 (README 결정사항 ①-1) |
| 독자 | 비개발자, 미국 Galaxy 휴대폰 사용자 |
| 검색 의도 | 이 설정이 무슨 뜻이고 켜야 하는지(켜면 무엇이 안 되는지) — 정보형 Explainer + How-to |
| 채널 | Google·Bing 검색 |
| 상위 결과 (WebSearch 2026-12-04) | ① AT&T 기기 도움말(단계 4개뿐) ② 9to5Google How-to(2025-02, One UI 7) ③ Samsung Gulf 지원(짧은 일반 설명) ④ Android Authority(2024-10, One UI 6.1 시험) ⑤ Tom's Guide/Yahoo(S24, 2024). 공통: 위치와 '일부 기능이 안 됨'. 빠진 것: 2026 S26 기준 화면 문구, 기기·시기별 메뉴 경로 3가지 정리, Samsung이 직접 밝힌 기기/클라우드 목록과 2024 시험 결과 대조, 클라우드 요청이 가는 곳(Google Cloud Gemini Pro·Imagen 2), Samsung 뉴스룸의 '학습에 안 씀'과 US 개인정보 보충 조항의 차이, 스위치가 덮지 않는 것(Circle to Search·Gemini 앱) |
| 차별점 | 위 빠진 것 6가지 + S26 Ultra 화면의 스위치 설명 문구(AT&T 단계 그림 판독) |
| 내부 링크 계획 | → 허브 `turn-off-ai-features`, `turn-off-gemini-on-android-phone`, `turn-off-gemini-apps-activity`, `opt-out-of-ai-training`, `turn-off-ai-in-chrome`(Chrome의 Gemini Nano). 역링크: 색인된 `turn-off-ai-in-chrome` '다른 브라우저·휴대폰' 절, 허브 Android 절, `turn-off-gemini-on-android-phone` 화면 읽기 절 |
| 개요 | 요약 답 → 표 → 뜻(기기 vs 클라우드) → 계속 되는 기능 → 멈추는 기능 → 켜는 법(경로 3가지) → Samsung이 데이터를 쓰는지 → 스위치가 덮지 않는 것 → 켤까 끌까(상황별) → How we checked → FAQ |
| 이미지 | 대표 이미지(AI, 2.5D: 유리 돔 안 휴대폰 + 칩, 밖의 자물쇠 구름, 복숭아·네이비·민트, 3/4 시점) + 본문 5장: 기능 3묶음 그래픽, 요청이 가는 곳 그래픽, 메뉴 경로 그래픽, AT&T S26 Ultra 단계 3 캡처, Samsung US FAQ 캡처 |
| 직접 실행 | Galaxy 휴대폰 없음 → 메뉴·동작은 Samsung·AT&T 문서 기준이라고 본문에 밝힘. 캡처는 agent-browser·Playwright로 공식 도움말 2쪽(2026-12-04 UTC) |
| 공개 시각 | `createdAt` 2026-12-05T05:51:00Z (14:51 KST, `session_start.py` 임의 시각) |

## 1차 출처 (사본 `source-*.txt`, 2026-12-04 UTC)

| 파일 | URL | 방법 |
| --- | --- | --- |
| `source-samsung-us-ans10000753.txt` | https://www.samsung.com/us/support/answer/ANS10000753/ | Chromium 렌더링 (`render.cjs`) |
| `source-samsung-ae-on-device-vs-cloud.txt` | https://www.samsung.com/ae/support/mobile-devices/how-to-distinguish-between-on-device-functions-and-cloud-based-functions-among-new-ai-features/ | Chromium |
| `source-samsung-ae-data-protected.txt` | https://www.samsung.com/ae/support/mobile-devices/how-is-my-data-protected-can-samsung-readlisten-to-my-calls-notes-and-messages-when-using-ai-features/ | Chromium |
| `source-att-s26-ultra.txt` | https://www.att.com/device-support/article/139921/samsung/galaxy-s26-ultra/ | Chromium (단계 그림 4장은 캡처로 판독) |
| `source-samsung-newsroom-global-privacy-secured.txt` | https://news.samsung.com/global/your-privacy-secured-how-galaxy-ai-empowers-you-to-take-control-of-your-data | curl (`curl_text.py`, Chromium은 upstream request failed) |
| `source-samsung-newsroom-us-knox-control.txt` | https://news.samsung.com/us/knox-control-your-security-privacy-settings-data/ | curl |
| `source-samsung-us-privacy-policy.txt` | https://www.samsung.com/us/account/privacy-policy/ (US Supplement 부분) | curl |
| `source-google-cloud-samsung-gemini-2024.txt` | https://www.googlecloudpresscorner.com/2024-01-17-Samsung-and-Google-Cloud-Join-Forces-to-Bring-Generative-AI-to-Samsung-Galaxy-S24-Series | curl |
| `source-androidauthority-on-device-only.txt` | https://www.androidauthority.com/samsung-galaxy-ai-on-device-only-3488445/ | curl (언론 시험, 보조) |

## 사실 확인표

| 주장 (본문) | 출처 | 확인 |
| --- | --- | --- |
| 'master switch'로 Galaxy AI의 모든 클라우드 처리를 끔, 경로 Settings > Galaxy AI > Process data only on device | Samsung US ANS10000753 FAQ 'Can I disable the cloud-based processing?' | 사본 문장 일치, 캡처 `samsung-support-master-switch-answer.webp` |
| 기능별로 끄거나 기기 처리만 허용할 수도 있음 | 같은 FAQ "you can disable or only allow on-device processing for the AI features" | 일치 |
| 기기 처리: Translation, time and weather Ambient wallpapers, Google Messages(Magic Compose, message suggestions, rewrite suggestions) / 클라우드: Auto formatting, auto summarizing, auto corrections, image editing | ANS10000753 FAQ, Samsung Gulf 'How to Distinguish…' | 두 문서 같은 목록 |
| 번역 대부분·Gallery Edit Suggestions는 기기 처리, 그 밖 대부분은 네트워크·클라우드 사용 | ANS10000753 FAQ 'What features are on-device versus cloud-based?' | 일치 |
| Live Translate는 기기 AI만 씀 | Samsung Gulf 'How is my data protected…' (Last Update 2024-01-15) | 일치 |
| Live Translate·Interpreter·Audio Eraser 입력은 휴대폰 안에 남음, Generative Edit는 기기 기능 + 필요할 때 클라우드 | Samsung Newsroom 2025-09-09 'Your Privacy, Secured' | 일치 |
| "personal data is never stored long-term or used for AI training — whether processed on-device or on the cloud" | 같은 기사 | 일치 (원문 인용) |
| "Regardless of server access, Samsung does not save user input or output data." / 2024 경로 Settings > Advanced features > Advanced intelligence | Samsung Newsroom US 2024-05-14 Knox Journals 각주 1~3, 본문 | 일치 |
| US Supplement(시행 2026-07-20): US 거주자 개인정보를 AI 알고리즘·모델 개발·학습에 쓸 수 있음 | Samsung US 개인정보 정책 US Supplement 'Additional Uses of Your Information' | 일치 |
| S26 Ultra 화면: 'Process data only on device — For added privacy, you can prevent collection and processing of your data for Galaxy AI's advanced intelligence features. Online processing provides the best results and is required for some advanced intelligence features.' 스위치 꺼진 상태로 표시 | AT&T Galaxy S26 Ultra 도움말 단계 3/4 그림 (Playwright 3배 캡처로 판독) | 판독 (그림 글자, HTML 아님) |
| AT&T: 켜면 결과 품질이 낮아지거나 일부 AI 도구를 쓸 수 없음 | AT&T 단계 3 글 | 일치 |
| 일부 기종은 Advanced features > Galaxy AI 또는 Awesome Intelligence, 또는 Advanced features > Intelligent features | ANS10000753 'Find the AI features…'·'Disable Galaxy AI features' | 일치 |
| Galaxy AI 쓰려면 One UI 6.1 이상, 전체 경험엔 Samsung 계정·Google 계정 로그인 | ANS10000753 Note | 일치 |
| Galaxy AI 기본 기능은 무료, Samsung 향상 기능·제3자 AI 기능은 다른 약관·요금 가능 | ANS10000753 Note | 일치 |
| Samsung 계정 로그인 시 모든 AI 기능이 자동으로 켜짐 | ANS10000753 FAQ 'How do I enable the AI features?' | 일치 |
| AI 기능을 끄면 성능·기능에 영향, 일부는 시스템에 통합돼 끌 수 없음, 끈 뒤 재시작 권장 | ANS10000753 'Disable Galaxy AI features' | 일치 |
| Generative edit은 인터넷 필요, 12MP로 줄어듦 | ANS10000753 Photo assist Note | 일치 |
| Notes에서 요약 등은 200~4,000자, Samsung 계정·인터넷 필요 | ANS10000753 Voice recorder and Transcript assist Note | 일치 |
| Circle to Search는 인터넷 필요, 검색은 다른 Google 검색과 함께 저장되고 Google에서 관리 | ANS10000753 Circle to Search | 일치 |
| Interpreter: 영어·스페인어 기본 설치, 다른 언어는 무료 다운로드 | ANS10000753 Live translation Note | 일치 |
| 지원 기종 목록(S26 FE·S26 Ultra… A17 5G 바로 / S23… 업데이트 필요) | ANS10000753 FAQ | 일치 (본문은 대표 기종만) |
| 2024-01-17 Samsung·Google Cloud: Gemini Pro on Vertex AI로 Notes·Voice Recorder·Keyboard 요약, Imagen 2로 Gallery Generative Edit, S24는 기기에서 Gemini Nano | Google Cloud Press Corner 보도자료 | 일치 |
| Android Authority 2024-10-19 시험: 스위치를 켜면 Gallery Generative edit 안 됨(반사·그림자·moire 제거는 됨), 통화 번역·Interpreter·키보드 문체·맞춤법 제안 됨, Notes 요약·자동 서식·맞춤법 교정은 끄라는 팝업, Voice Recorder 받아쓰기는 되고 요약 안 됨, Samsung Internet 번역 되고 요약 안 됨 | Android Authority 기사 | 언론 시험, 본문에 매체·날짜 밝힘 |

## 하지 않은 것

- Galaxy 휴대폰·Samsung 계정 없음 → 스위치를 켜고 기능을 직접 써 보지 못함. 기능별 동작은 Samsung 문서 + Android Authority 2024 시험으로만 씀
- Samsung Galaxy S26 사용 설명서 PDF는 찾지 못함 (doc.samsungmobile.com S26 모델 주소 403)
- `trends_compare.py` 후보 비교는 429로 생략. `keyword_trends.py`는 다섯 번째 시도에서 성공: `galaxy ai process data only on device` 0.0 (기준 `remove background` 평균 31.39, 미국 3개월) → 롱테일
