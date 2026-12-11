# turn-off-zoom-ai-companion 사실 확인표

- 검증 유형 (가설 H3): **조사형** — Zoom 유료 계정이 없어 웹 포털 설정과 회의 안 Zoom AI 창을 직접 열지 못하고 Zoom 지원 문서·Technical Library 백서를 대조함
- 주 검색어 (가설 H6): `turn off zoom ai companion` — 브리프 주 검색어

## 작성 전 브리프 (2026-12-12 KST 세션 120)

| 항목 | 내용 |
| --- | --- |
| 클러스터·역할 | `ai-settings` 상시 글 (허브 `turn-off-ai-features`). Zoom은 사이트 첫 글 — 회의 앱 AI(회의 요약·질문·녹화 요약·My Notes)는 지금까지 다룬 브라우저·휴대폰·문서·챗봇 앱과 다른 '남의 회의에 들어가는 AI' 축 |
| 주 검색어 | `turn off zoom ai companion` — 2026-12-11 `demand_check.py suggest`: **Google·Bing** 그대로, YouTube는 같은 뜻의 어순 변형 `how to turn off ai companion in zoom`. `zoom ai companion`(3곳)은 덜 구체적이고, `zoom ai companion meeting summary`·`transcript`(3곳)는 '어디서 보나·켜는 법' 의도라 사이트 주제(끄기·데이터)와 어긋남 → 끄기 의도로 가장 구체적이면서 3곳에 같은 뜻이 나오는 변형. Trends 0.01(기준 평균 30.0, `keyword_trends.py`) |
| 하위 검색어 | `can you turn off zoom ai companion`·`… during a meeting`·`… for all meetings`·`zoom turn off ai companion by default`·`does zoom ai companion turn on automatically`·`zoom turn off ai companion on home screen`·`zoom workplace turn off ai companion`(Google·Bing), `disable/stop/remove zoom ai companion`(Google·Bing), `zoom ai companion privacy`·`data privacy`·`privacy concerns`·`data storage`(Google·Bing), `does zoom ai companion store data`·`where is zoom ai companion data stored`·`data retention`·`zero data retention`(Google) |
| 키워드 6종 | 메인 (1번째). 서브(회의 중·모든 회의·자동 시작·홈 화면)는 이 글 절로. 동의어 `disable/stop/remove zoom ai companion`은 같은 글. 관련 질문 `zoom ai companion privacy`(Google·Bing 하위 7개)는 다음 변형 후보로 backlog. 사이트 주소형(`zoom.us/account/setting?tab=aicompanion`)·오타형은 승인 뒤. 미래형은 ZoomMate 다음 판 뒤 |
| 검색 의도 | How-to + 정보형: 어디서 끄나(이름이 바뀐 탭), 누가 끌 수 있나(호스트·참가자·관리자·무료 계정), 끄면 무엇이 멈추고 무엇이 남나, 회의 데이터가 어디로 가나. 승인 전 전문 정보 기준: 기능별로 쓰는 데이터·학습 여부·제3자 모델·보관 |
| 채널 | 검색형 |
| 상위 결과 | 2026-12-11 WebSearch `turn off zoom ai companion`: 상위가 **모두 Zoom Community 포럼 글**(① 'AI Companion: how do you turn the nasty thing off?' ② 'Turn off Zoom AI Companion and other AI features' ③ 'How to completely disable all AI features in Zoom meetings?' ④ 'Disable AI companion permanently' ⑤ 'Turn off AI Companion Data Sharing', 2023~2025 질문 위주) + 대학 IT 도움말. 공식 지원 문서는 상위에 없음. **빠진 것**: 2026-06 AI Companion 이름 폐기 → 웹 포털 탭이 **Zoom AI**(옛 글의 'AI Companion 탭'을 찾을 수 없음), 회의 중 **Stop Zoom AI** + **Delete meeting assets**, 참가자가 할 수 있는 것(요청·불빛 아이콘·나가기), **My Notes는 Notes 탭의 별도 스위치**, 기능별로 쓰는 데이터 표, 학습 예외('unless authorized')가 지금은 Contact Center·Virtual Agent뿐, 제3자 모델(OpenAI·Anthropic) 무보관, 요약 메일 SendGrid 7일 표본, 관리자의 'Meeting transcript 끄기'로 요약 원자료를 남기지 않는 방법, 휴대폰 앱 배너의 Enable 한 번이 요약·자동 시작을 모든 회의에 켬 |
| 차별점 | ① 이름 변경 근거 3개(Zoom 블로그 2026-06-24·개발자 변경 기록 2026-07-02·백서 'previously named AI Companion')와 지금 탭 이름 ② 역할별(참가자·호스트·관리자·무료 계정) 끌 수 있는 것 그래픽 ③ 회의 요약 데이터 흐름(음성 텍스트·화면 OCR·채팅 → 모델 → 호스트·메일·Chat·Hub, 무엇이 남고 무엇이 지워지나) ④ 꺼도 남는 것: My Notes(참가자 전사), 클라우드 녹화 전사, 이미 보낸 요약 메일, AI chat panel(무료 계정도 제한적으로 있음, 'Show conversational AI') ⑤ 학습: 고객 콘텐츠 학습 안 함 + 예외 스위치(Contact Center·Virtual Agent 전용, 앞으로 모은 것만) + 피드백 '내용 공유' 체크 상자 |
| 내부 링크 계획 | 나가는 링크: 허브 `turn-off-ai-features`, `opt-out-of-ai-training`(학습 끄기 전반), `transcribe-audio-offline-free`(녹음을 클라우드로 보내지 않고 전사), `turn-off-copilot-in-word`(관리자 잠금과 같은 구조), `microsoft-copilot-memory`(업무 계정 AI 데이터). 받는 링크: 색인된 `transcribe-audio-offline-free`(회의 녹음 전사 맥락에 Zoom 클라우드 요약과 차이 1문장), 허브 `turn-off-ai-features` 'What turning off AI doesn't do'에 Zoom 줄, `opt-out-of-ai-training` 학습 절에 Zoom 1문장 |
| 개요 | 첫 문단(답: 웹 포털 Settings > **Zoom AI** 탭 스위치, 회의 중 Zoom AI 아이콘 > Stop Zoom AI, 참가자는 끌 수 없고 요청·나가기, 관리자 잠금이면 회색) → 행동 링크 → 요약 표(누가·어디서·멈추는 것·남는 것) → `## Where did the AI Companion settings go?` → `## How to turn off Zoom AI for all your meetings` → `## How to stop Zoom AI in a meeting you host` → `## What you can do as a participant` → `## What stays on after you switch off Zoom AI` → `## What Zoom AI does with your meeting data` → `## How to delete a meeting summary` → `## Turning it off for a whole organization` → `## Which setting should you change?` → `## How we checked` → `## FAQ` |
| 이미지 | 대표: 둥근 웹캠 + 위에 흐려진 반짝이 별 + 꺼진 토글 + 빈 메모장·연필, 살구 피치 배경·짙은 청록·머스터드, 눈높이 옆 시점(최근 3장: 연한 아쿠아 위에서·모래 베이지 아이소메트릭·버터 노랑 정면과 겹치지 않음). 본문 7장: 그래픽 3(역할별 끄는 곳·이름 변경 지도·회의 요약 데이터 흐름, `charts.py`) + Zoom 문서 캡처 4(웹 포털 Zoom AI 단계·회의 중 Stop AI·백서 'Zoom AI is on' 창·데이터 사용 절, `capture.cjs` 2배) |

## 1차 출처 (사본, 2026-12-11 UTC)

support.zoom.com(ServiceNow)·library.zoom.com·zoom.com 블로그·developers.zoom.us는 Playwright Chromium으로 열림. 지원 문서는 `render.cjs`(main 본문, 접힌 단락 펼침), Technical Library는 펼치기 클릭이 옆 메뉴를 눌러 다른 쪽으로 이동하므로 클릭 없는 `render-lib.cjs`로 저장(처음 `render.cjs`로 받은 사본은 security-framework·user-transparency 쪽이 섞여 지우고 다시 받음). zoom.us 설정 주소(`/profile/setting`·`/account/setting?tab=aicompanion`)는 로그인 리디렉트(302 → `/signin`) — 지원 문서가 'Settings'에 건 href `zoom.us/profile/setting`을 행동 링크로 씀.

| 사본 | 원본 |
| --- | --- |
| `source-getting-started.txt` | KB0057623 Getting started with Zoom AI features (2026-09-01 갱신, 설정 단계·Zoom AI 탭·기능 목록·데이터 사용 메모) |
| `source-data-handling.txt` | KB0057861 How Zoom AI features handle your data (2026-12-07 갱신, 기능별 사용 데이터·학습·제3자 모델·SendGrid 7일) |
| `source-meeting-summary.txt` | KB0058013 Using Meeting Summary with AI (2026-11-23 갱신, 요구 요금제·Start/Stop Zoom AI·Delete meeting assets·자동 시작·모바일 배너·받는 사람·삭제) |
| `source-in-meeting-questions.txt` | KB0057748 Asking in-meeting questions with AI (2026-09-09, 'Who can ask questions about the meeting?') |
| `source-smart-recording.txt` | KB0061101 Using smart recording with AI (2026-12-04) |
| `source-my-notes.txt` | KB0083850 Enabling or disabling the My Notes feature (2026-10-23, Settings > Notes, 참가자 전사 허용 설정) |
| `source-ai-chat-panel.txt` | KB0077463 Using the AI chat panel (2026-10-21, 무료 Basic 제한 사용, 'Show conversational AI') |
| `source-privacy-alerts.txt` | KB0059866 Understanding Zoom privacy alerts (2025-01-22, 참가자 선택지) |
| `source-ai-training-setting.txt` | KB0089183 Enabling or disabling AI model training (Contact Center·Virtual Agent 전용, 앞으로 모은 것만) |
| `source-ai-feedback.txt` | KB0068808 Sending feedback to Zoom (2026-12-07, 직원 검토·'Share content related to feedback with the AI team') |
| `source-zoommate.txt` | KB0083738 Using ZoomMate |
| `source-blog-zoommate.txt` | Zoom 블로그 'Meet ZoomMate: Zoom's next chapter in AI' (2026-06-24) |
| `source-dev-changelog-2026-07-02.txt` | Zoom 개발자 변경 기록 'AI Companion brand has been retired' (2026-07-02) |
| `source-whitepaper-data-governance.txt` | Zoom AI Whitepaper 'Data Governance and Privacy' (학습 예외 각주 'As of December, 2026', 보관·Zero Data Retention for Meeting Summary·직원 접근·데이터 위치) |
| `source-whitepaper-user-notice.txt` | Zoom AI Whitepaper 'User Transparency and Notice' (AI Sparkle 아이콘·참가자 요청·My Notes 배너·연필 아이콘) |
| `source-whitepaper-security-framework.txt` | Zoom AI Whitepaper 'Security Framework' ('previously named AI Companion') |

## 사실 확인표

| 주장 (본문) | 출처 | 확인 |
| --- | --- | --- |
| AI Companion 이름 폐기 ('The AI Companion brand has been retired.') | dev-changelog-2026-07-02 | 사본 문자열 (인용) |
| 기능은 Zoom Workplace에 남고 '하는 일로 불림' | blog-zoommate ('that used to carry the AI Companion name are still built right into Zoom Workplace', 'just called by what they do now') | 사본 문자열 (인용) |
| 백서 'Zoom AI features in Zoom Workplace (previously named AI Companion)' | whitepaper-security-framework | 사본 문자열 (인용, 원문은 'key …') |
| ZoomMate는 Custom AI Companion을 바탕으로 한 agentic 제품, ZoomMate 라이선스·AI Credits 필요 | blog-zoommate ('builds on Custom AI Companion'), getting-started 표 주석 | 사본 문자열 |
| 웹 포털 단계: Settings(본인)·Admin Center > Settings(계정)·Admin Center > Users > Groups(그룹) → Zoom AI → 토글, 회색 = 잠김, 관리자 자물쇠 | getting-started | 사본 문자열 + 캡처 |
| 회의 기능 목록: Meeting summary·In-meeting questions·Smart recording·Virtual background generation·Voice Recorder, Chat·Mail·Whiteboard·Phone 기능도 목록에 | getting-started 표 | 사본 문자열 |
| 회의 중: Zoom AI 아이콘(오른쪽 위) → Meeting summary 해제 또는 Stop Zoom AI → Delete meeting assets(선택) → Stop, 모바일은 탭 | meeting-summary 'Stop AI use as the host' | 사본 문자열 + 캡처 |
| 회의 요약 시작·중지는 호스트·공동 호스트, 회의 질문 시작·중지는 호스트만 | meeting-summary Limitations, in-meeting-questions Limitations | 사본 문자열 |
| 멈춰도 켜져 있던 동안의 요약은 남음 | meeting-summary ('Starting and stopping the summary will still result in a Meeting summary of the discussion while the feature was enabled') | 사본 문자열 (인용) |
| Delete meeting assets는 참가자가 My Notes로 이미 마친 전사는 지우지 않음 | meeting-summary, whitepaper-user-notice | 사본 문자열 |
| Zoom Room: More > Stop summary | meeting-summary Zoom Rooms 탭 | 사본 문자열 |
| 참가자: 불 켜진 AI Sparkle 아이콘, 마우스를 올리면 켜진 기능·전사 여부, 호스트에게 끄기·지우기 요청 | whitepaper-user-notice | 사본 문자열 + 캡처 |
| 요약은 호스트가 공유해야 참가자에게(메일, 연속 채팅이면 Chat), 로그인해야 자동으로 받음, 링크로 끼어든 사람은 못 받음 | meeting-summary 'How to view'·Limitations·'View email summary' | 사본 문자열 |
| 참가자 선택지: 공유하지 않기·마이크·비디오 끄기·나가기 | privacy-alerts | 사본 문자열 |
| 'Who can ask questions about the meeting?' 선택지(All participants and invitees ~ Only meeting hosts, 들어온 뒤부터) | in-meeting-questions | 사본 문자열 |
| My Notes는 Settings > Notes, 'Allow participants to transcribe meetings with My Notes'(조직 안만/모두), 배너·연필 아이콘 | my-notes, whitepaper-user-notice | 사본 문자열 |
| 클라우드 녹화 전사는 설정과 별개('independent of'), 참가자·제3자 전사본은 막지 못함('do not prevent participants or third parties') | whitepaper-data-governance | 사본 문자열 (인용) |
| AI chat panel: Home 탭 AI chat 아이콘, 무료 Basic 제한 사용 | ai-chat-panel | 사본 문자열 (인용) |
| 기능별 사용 데이터(요약: 음성 텍스트 + 선택 OCR·채팅, 질문: 음성 텍스트 + 질문, 스마트 녹화: 클라우드 녹화 + 음성 텍스트, My Notes: 음성 텍스트 + 사용자 입력) | data-handling 표 | 사본 문자열 |
| 학습: 고객 콘텐츠로 Zoom·제3자 모델 학습 안 함, 'unless authorized through your account settings' | data-handling, ai-feedback | 사본 문자열 (인용) + 캡처 |
| 학습 예외 스위치: Admin Center > Security and trust > Data and Privacy > Data settings > AI model training, Contact Center·Virtual Agent 전용, 앞으로 모은 것만 | ai-training-setting | 사본 문자열 |
| 2026-12 기준 학습에 데이터를 낼 수 있는 고객은 Contact Center·Virtual Agent뿐 | whitepaper-data-governance 각주 ('As of December, 2026, only Zoom Contact Center and Zoom Virtual Agent customers are able to contribute their data for AI training') | 사본 문자열 |
| 제3자 모델 OpenAI·Anthropic, 무보관 정책('limited exceptions for trust and safety purposes'), 제3자 학습 금지 | data-handling, whitepaper-data-governance | 사본 문자열 (인용) + 캡처 |
| 호스트는 항상 받음, 계정 소유자 접근 가능, 받은 사람은 저장·공유 가능 | getting-started('automatically shared with the host'), meeting-summary('The account owner can access the meeting summary', 'Anyone who receives …') | 사본 문자열 (인용) |
| 요약 메일은 Twilio SendGrid, 무작위 표본 7일 보관(사기 방지·문제 해결) | data-handling Additional Notes | 사본 문자열 |
| 피드백은 Zoom 직원이 볼 수 있음, AI chat panel 'Share content related to feedback with the AI team' 체크 상자 | ai-feedback, data-handling | 사본 문자열 |
| 직원은 계정 소유자·관리자 허락 또는 법·안전·보안·지원 사유 없이 AI 생성 콘텐츠에 접근 못 함 | whitepaper-data-governance Data Access | 사본 문자열 |
| 요약 삭제: Profile > Summaries > My Summaries > Delete(되돌릴 수 없음), 채팅 속 요약은 호스트만 삭제 | meeting-summary 'How to manage'·'Access summary through Chat' | 사본 문자열 |
| 이미 보낸 메일을 회수한다는 문장은 도움말에 없음 | meeting-summary 전체 | 사본에 회수 문장 없음 (grep 'recall' 0) |
| Zero Data Retention for Meeting Summary: Meeting transcript 끄고 잠그거나 보관 0일 → 임시 데이터로 요약 후 버림, 다시 만들 수 없음, My Notes 등 전사 필요 기능 영향 | whitepaper-data-governance | 사본 문자열 (인용) |
| Microsoft 365 업무 계정은 IT 관리자가 Word의 Copilot을 정함 | 기존 글 `turn-off-copilot-in-word` 표·FAQ | 기존 글 |
| 자동 시작: 'will begin as soon as someone starts your meeting', 모바일 배너 Enable이 요약·자동 시작을 'across all of the user's meetings' 켬, 참가자 요청 시 회의 안 관리자에게 켜기 안내 | meeting-summary | 사본 문자열 (인용) |
| 핵심 기능은 유료 플랜에 추가 비용 없이 포함, 요약·질문은 Pro 이상 라이선스 사용자 | blog-zoommate('Eligible paid Zoom Workplace plans continue to include core AI features at no additional cost'), meeting-summary·in-meeting-questions Requirements | 사본 문자열 |
| 데이터 위치: 호스트 계정 데이터 센터 지역·설정, 'may be processed within U.S.-based data centers', 외부 계정 회의는 그 계정 설정 | whitepaper-data-governance, getting-started | 사본 문자열 (인용) |
| AI 기능은 지역·업종에 따라 없을 수 있음 | getting-started·data-handling 'AI features may not be available for all regions or industry verticals' | 사본 문자열 |
| 이름 지도 그래픽의 'tab=aicompanion' | getting-started 'Set up' 링크 href (`links.cjs`) | 링크 목록 |

인용 문장 18개: 사본과 문자열 대조(스크립트) — 14개 그대로, 4개는 문장 끝 쉼표·마침표·첫 글자 소문자만 다름.
