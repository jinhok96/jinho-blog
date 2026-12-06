# turn-off-ai-assistant-adobe-acrobat 사실 확인표

- 검증 유형 (가설 H3): **조사형** — Acrobat 데스크톱·모바일 앱을 컨테이너에서 실행할 수 없어 Adobe 도움말·보안 문서를 대조했고 Chrome 확장은 패키지 설정 파일만 읽음
- 주 검색어 (가설 H6): `turn off ai assistant in adobe acrobat` — 브리프 주 검색어

## 작성 전 브리프 (2026-12-07 KST 세션 115)

| 항목 | 내용 |
| --- | --- |
| 클러스터·역할 | `ai-settings` 상시 글 (허브 `turn-off-ai-features`). Adobe 제품은 클러스터 첫 글 |
| 주 검색어 | `turn off ai assistant in adobe acrobat` — 2026-12-06 `demand_check.py suggest`: Google·Bing 2곳(YouTube는 이 문구·`turn off ai in adobe acrobat`·`adobe ai assistant turn off` 모두 제안 0, 상위어 `acrobat ai assistant`·`adobe ai assistant`만 3곳). 같은 날 Google·Bing 2곳 변형: `turn off ai in adobe acrobat`·`turn off ai assistant in adobe reader`·`how to turn off ai assistant in adobe acrobat/reader`·`how to turn off ask ai assistant in adobe`·`adobe ai assistant turn off`·`turn off ai summary in adobe acrobat`·`turn off all ai in adobe acrobat`. 3곳에 나오는 끄기 변형이 없어 2곳 중 가장 구체적인 것으로 정함 (writing-guide 기준과 다른 점을 log.md에 기록) |
| 하위 검색어 | `turn off ai assistant in adobe reader`(Google·Bing), `turn off ai assistant in adobe chrome extension`(Google), `turn off ai assistant in adobe android`(Google), `how to turn off ai assistant in adobe online`(Google), `how to permanently turn off ai assistant in adobe`(Google), `how to turn on ai assistant in adobe acrobat`(Google), `turn off adobe ai assistant admin console`(Google), `adobe acrobat ai assistant not showing`(Google) |
| 키워드 6종 | 메인 (1번째). 서브(Reader·Chrome 확장·Android·온라인)는 이 글 안에서 절로 다룸 — Reader는 같은 앱의 무료 모드라 따로 쓰면 같은 내용이 됨. 동의어 `disable acrobat ai assistant`(Bing `adobe acrobat ai assistant disable`)·미래(다음 판 이름 바뀜)는 이후 후보 |
| 검색 의도 | 정보형 How-to + 설명(스위치가 무엇을 끄고 무엇이 남는지, 문서가 어디로 가는지). 승인 전 전문 정보 기준: AI 기능이 문서를 어떻게 처리하는지(클라우드·12시간 캐시·Azure OpenAI·채팅 기록 위치)와 설정 차이 |
| 채널 | 검색형 |
| 상위 결과 | 2026-12-06 WebSearch `turn off ai assistant in adobe acrobat`·`how to turn off ai assistant in adobe reader`: 상위가 거의 모두 **Adobe 공식 도움말**(Turn off generative AI features, 지역판 여러 개)과 **Adobe Community 포럼**(How can turn off the AI Assistant, We Heard You: Full Control…). 공통: Preferences > Generative AI 체크 해제, 사용자 보고 '다시 나타남', 'Disable new Acrobat' 우회. 빠진 것: 확장·휴대폰·웹이 따로라는 정리, 하위 체크박스가 각각 무엇을 숨기는지, 문서가 어디로 가고 얼마나 남는지(12시간 캐시·채팅 기록 위치), 이미지 설명 팝업이 PDF 안의 대체 텍스트라는 원인, 계정의 Content analysis 설정 |
| 차별점 | ① 앱별 스위치 지도(데스크톱 Win/Mac 경로 차이, 모바일, Chrome·Edge 확장의 두 스위치 — 확장 26.11.2.0 패키지 설정 구성에서 읽은 이름·기본값, 웹은 문서에 스위치 없음, 관리자) ② Adobe 도움말 그림에서 판독한 하위 옵션 5개와 채팅 기록 지우기 버튼 ③ 데이터 경로: Acrobat Generative AI Service 12시간 캐시, Azure OpenAI 로깅·남용 모니터링 끔·학습 안 함, 채팅 기록 기기/클라우드, 신고 30일 (2026-08 보안 개요) ④ 다시 나타나는 이유: 다른 앱·확장, PDF에 저장된 AI 대체 텍스트(Word Copilot+ PC 자동 생성), 클래식 모드 대가, 관리자 설정 ⑤ Acrobat 밖의 설정 account.adobe.com/privacy Content analysis |
| 내부 링크 계획 | 나가는 링크: 허브 `turn-off-ai-features`, `turn-off-copilot-in-word`(Word 자동 대체 텍스트·연결된 경험), `opt-out-of-ai-training`(학습 옵트아웃 비교), `turn-off-ai-in-chrome`(브라우저 AI), `turn-off-ai-in-windows-11`(Copilot+ PC). 받는 링크: 색인된 `turn-off-ai-in-chrome` '다른 브라우저·휴대폰' 절 뒤에 확장 AI 한 문단, 허브 요약 표에 Acrobat 행, `turn-off-copilot-in-word` 자동 대체 텍스트 줄 근처 1문장 |
| 개요 | 첫 문단(답: Preferences > Generative AI 체크 해제 + 앱마다 따로 + 확인 범위) → 요약 표(어디서 끄나) → `## How do you turn off AI Assistant in Acrobat on Windows or Mac?` → `## Can you keep AI on but hide the prompts?` → `## What happens to your PDF when AI Assistant is on?` → `## What turning off generative AI changes` → `## How to turn off AI in the Acrobat extension for Chrome and Edge` → `## How to turn off AI Assistant in the Acrobat phone app` → `## Why does AI Assistant keep coming back?` → `## The Adobe account setting Acrobat doesn't show` → `## Which setting should you change?` → `## How we checked` → `## FAQ` |
| 이미지 | 대표: 빈 문서 + 떠나가는 반짝이 말풍선 + 빈 체크 상자, 연분홍 배경·청록·겨자색, 아이소메트릭. 본문 그래픽 4장: 앱별 AI 스위치 지도 / Generative AI 환경설정 체크박스별 효과 / 문서가 가는 곳과 보관 시간 / Chrome 확장 Generative AI 탭 (Adobe 화면 캡처는 helpx가 Chromium에 Access Denied, 앱은 실행 불가 → 직접 만든 그래픽) |

## 1차 출처 (사본, 2026-12-06 UTC)

helpx.adobe.com은 Playwright Chromium에 Akamai 'Access Denied', 브라우저 User-Agent를 붙인 curl도 같은 차단 → 기본 curl로 받아 `curl_text.py`(h1부터 본문, 접힌 질문은 data-label)로 저장. 우회 시도 없음.

| 사본 | 원본 | 쪽 갱신일 |
| --- | --- | --- |
| `source-adobe-turn-off-ai.txt` | Adobe 'Turn off generative AI features' (데스크톱) | 2026-04-28 |
| `source-adobe-mobile-turn-off.txt` | Adobe 'Turn off generative AI features' (모바일) | 2026-05-12 |
| `source-adobe-ai-overview.txt` | 'Generative AI overview' | 2026-08-31 |
| `source-adobe-ai-tech-requirements.txt` | 'Generative AI technical requirements' | 2026-09-01 |
| `source-adobe-access-in-acrobat.txt` | 'Access generative AI tools in Acrobat' | 2025-09-23 |
| `source-adobe-ai-unavailable.txt` | 'AI Assistant doesn't appear in Acrobat' | 2026-06-07 |
| `source-adobe-chat-history.txt` | 'AI Assistant chat history' | 2026-10-22 |
| `source-adobe-usage-policy-limitations.txt` | 'Generative AI usage policy and limitations' | 2026-04-15 |
| `source-adobe-user-disclosures.txt` | 'Adobe generative AI user disclosures' | 2025-09-23 |
| `source-adobe-content-usage-handling.txt` | 'Content Analysis FAQ' | 2026-06-04 |
| `source-adobe-switch-new-acrobat.txt` | 'Turn the new Acrobat on or off' | 2025-09-23 |
| `source-adobe-studio-enterprise.txt` | 'Administer Acrobat Studio for enterprise' | 2026-06-07 |
| `source-adobe-teams-admins.txt` | 'Request AI Assistant access as Teams admins' | 2025-09-23 |
| `source-adobe-extension-enterprise.txt` | 'Configure Acrobat extension in Chrome and Edge for enterprises' | 2026-09-30 |
| `source-adobe-keyboard-shortcuts.txt` | 'Keyboard shortcuts' (Mac Preferences 경로) | - |
| `source-adobe-generative-summary.txt`·`source-adobe-explore-ai.txt`·`source-adobe-ai-assistant-plus.txt`·`source-adobe-prompt-bar.txt`·`source-adobe-release-notes.txt` | 배경 확인용 | 2026-10 |
| `source-adobe-studio-security-overview.txt` | Adobe Acrobat Studio for Enterprise 보안 개요 PDF (pdftotext) | 2026-08 (CreationDate 08-28) |
| `source-adobe-ai-assistant-fact-sheet-2024.txt` | Acrobat AI Assistant for enterprise 보안 팩트시트 PDF (옛 판) | 2024-11 |
| `source-adobe-gen-ai-user-guidelines.txt` | Adobe Generative AI User Guidelines | - |
| `source-microsoft-add-alt-text.txt` | Microsoft 'Add alternative text to a shape, picture…' (Chromium 렌더링) | - |
| `source-microsoft-ai-alt-text-faq.txt` | Microsoft 'What is AI-generated alt text in Microsoft 365?' | - |
| `source-google-manage-extensions.txt`·`source-chrome-options-page-doc.txt` | Chrome 웹 스토어 도움말 'Install and manage extensions'·Chrome 개발자 문서 'Give users options' | - |
| `source-community-full-control-ai-features.txt` | Adobe Community 'We Heard You: Full Control Over AI Features in Acrobat' (2025-11-11, 작성자 Tariq Dar 'Legend'·Product expert 배지 — Adobe 직원인지 확인 못 함 → 본문에서 'Adobe Community post'로만) + 답글 | 보조 |
| `source-community-how-turn-off-ai-assistant.txt` | Adobe Community 'How can Turn off the AI Assistant?' (2024-07~) | 보조 |
| `source-community-ai-image-description.txt` | Adobe Community 'How do I get rid of the AI generated image description' (2026-01-28~) | 보조 |
| `ext-acrobat-26.11.2.0-prefs.txt` | Chrome Web Store CRX(Acrobat 확장 26.11.2.0, SHA-256 기록)를 풀어 `dist/preferences-config.json`·`_locales/en/messages.json`·`schema.json`에서 AI 항목만 `extension_prefs.py`로 추출 | 패키지 |
| (그림 판독) | Adobe 'Turn off generative AI features' 쪽의 Preferences 그림 `helpx-prod.scene7.com/.../Preferences-dialog-in-Adobe-Acrobat-showing-Genera` 1917×1302 — 받아 보기만 하고 본문에 쓰지 않음 | 2026-04-28 쪽 |

## 사실 확인표

| 주장 (본문) | 출처 | 확인 |
| --- | --- | --- |
| 데스크톱: 문서를 모두 닫고 Windows **Menu > Preferences > Generative AI**, macOS **View > Preferences > Generative AI**, 체크 해제, OK | turn-off-ai 쪽 | 사본 일치 |
| Mac은 **Acrobat** 메뉴 > Preferences도 | keyboard-shortcuts 쪽 'select Menu (Window) or Acrobat (macOS) > Preferences' + 커뮤니티 글 'Acrobat > Preferences (Mac)' | 일치 (두 Adobe 쪽이 다름을 본문에 밝힘) |
| 체크박스 이름 **Enable generative AI features in Acrobat**, 설명 "Your files will be processed in the cloud… If you disable this preference, files won't be processed through these capabilities." | Preferences 그림 | **판독** (도움말 본문은 'Enable generative AI features'로 'in Acrobat' 없이 씀 → 그림 문구를 씀) |
| 하위 옵션 5개(query bar·video cards(starred 대체, restart)·document editing(restart)·AI highlights on Quick Tools·suggested prompts)와 **Clear AI Assistant chat history** 버튼 | Preferences 그림 | 판독. 그림 아래쪽 'Generative AI features for Internal users' 묶음은 본문에 쓰지 않음 |
| 생성형 AI 기능은 기본으로 켜짐 | turn-off-ai 'enabled by default' | 일치 |
| 바꾼 뒤 다시 실행 권장, 옵션은 판마다 다를 수 있음 | 커뮤니티 글(2025-11-11) | 일치 (Adobe 직원 여부 미확인 → 'Adobe Community post') |
| Reader도 생성형 AI 데스크톱 앱 목록에 있음, 로그인한 Reader는 Home에서 AI 도구 | ai-overview 'Desktop: Adobe Acrobat and Acrobat Reader on Windows and macOS', access-in-acrobat 'If you are signed in to Acrobat Reader…' | 일치 |
| 클래식 Acrobat은 생성형 AI를 지원하지 않음, AI는 새 Acrobat 필요 | ai-unavailable 'Classic Acrobat doesn't support generative AI', tech-requirements 'New experience must be enabled' | 일치 |
| 클래식 모드에서 Preferences의 Generative AI 항목이 사라진다는 사용자 보고 | 커뮤니티(image description) 147행 | 사용자 보고로 씀 |
| 클래식 전환: Windows **Menu > Disable new Acrobat**, Mac **View > Disable new Acrobat**, Restart | switch-new-acrobat | 일치 |
| 문서는 Acrobat Generative AI Service(AWS 데이터센터)로, 추출 내용을 12시간 캐시 | 2026-08 보안 개요 'hosts … in Amazon Web Services (AWS)'·'caches it … for 12 hours' / 2024 팩트시트 'PDF content, user questions, and generated responses in a cache for 12 hours' | 일치 |
| 12시간 뒤 업로드 문서·프롬프트·응답을 Adobe 클라우드 저장소에서 자동 삭제 (채팅 기록·신고 내용 제외) | 2026-08 보안 개요 833~834행 | 일치 |
| Azure OpenAI가 답 생성, Adobe가 남용 모니터링·로깅을 꺼 Microsoft가 수집·검토·저장 안 함, "Adobe does not use any customer data to train or fine-tune third-party LLMs." | 2026-08 보안 개요 'Model training'·'Azure OpenAI' | 인용문 문자열 일치 |
| Adobe Stock 제출이 아니면 생성형 AI 학습을 위해 콘텐츠를 분석하지 않음 | Content Analysis FAQ 'Generative AI' | 일치 |
| 채팅 기록: 데스크톱·모바일은 기기, 웹은 Adobe 클라우드. 사용자는 끌 수 없고 관리자는 가능, 파일별 Options 메뉴로 지움(프롬프트·응답·문서 개요 삭제) | chat-history 쪽 | 일치 |
| 신고한 내용 30일 보관 | 2026-08 보안 개요 'flagged … 30 days' | 일치 |
| 프롬프트·입력·결과는 남용 방지를 위해 자동·수동 검토될 수 있음, 민감한 개인정보 입력하지 말 것 | gen-ai-user-guidelines 43·69행 | 인용문 일치 |
| 모바일: 프로필 아이콘(오른쪽 위) > Preferences > Enable generative AI features in Acrobat 끄기, AI Assistant·Generative summary·Generate podcasts 숨김, "a traditional PDF experience" | mobile-turn-off | 일치 |
| 꺼도 채팅 기록이 지워진다는 말은 Adobe 문서에 없음 | turn-off-ai·chat-history | 문서에 없음을 확인 (본문은 'Adobe doesn't say') |
| 확장 Generative AI 탭: **Turn on generative AI features in Acrobat**(egaf, 기본 켬, 설명 "…disables generative AI features by preventing your files from being processed in the cloud…") | ext-acrobat-26.11.2.0-prefs.txt | 일치 |
| **Turn on generative AI in your browser**(enableGenAIWebpages, 기본 켬, "Access AI Assistant on any webpage for summaries and insights."), 하위 2개 기본 켬, **Show AI Assistant button** 기본 끔, **Websites where AI Assistant is disabled**, 'Disable for this site' | 같은 파일 | 일치 (보이는 조건 함수가 있는 항목은 계정·지역에 따라 다름 → 본문에 밝힘) |
| 확장 Privacy 탭 **Send usage data**: "Send Adobe information about how you use the Acrobat extension…" | 같은 파일 | 일치 |
| 관리자는 정책(DisableGenAI)으로 확장 AI 끔 | extension-enterprise 쪽 + schema.json | 일치 (본문에 코드 없이 '브라우저 정책'으로만) |
| 확장 옵션 여는 법: 툴바 아이콘 오른쪽 클릭 > Options, 또는 chrome://extensions > Details > 옵션 링크 | Chrome 개발자 문서 options-page | 일치 |
| 웹페이지 AI Assistant는 영어로 된 긴 글 페이지에만 | tech-requirements 'AI Assistant for webpages appears only on English-language webpages…' | 일치 |
| 웹판 Acrobat에는 현재 도움말에 끄는 스위치 없음 | turn-off-ai(데스크톱만)·mobile 쪽. WebSearch 요약에 옛 지역판의 웹 Settings 단계가 보였지만 지금 지역판(au·ph_fil)은 모두 데스크톱 쪽으로 301 | 'Adobe's current help pages'로 한정해 씀 |
| 업무·학교 계정: Admin Console 제품 프로필에서 AI Assistant 서비스 켜고 끔 | studio-enterprise 'To revoke access to AI Assistant, disable AI Assistant…' | 일치 |
| 무료 사용자는 제한된 AI Assistant 요청 | ai-overview 'Free users get a limited number of AI Assistant Requests' | 일치 |
| AI를 꺼도 구독 광고가 뜬다는 보고 | 커뮤니티(full control) JeffreyToo 2026-05-08 | 사용자 보고 |
| 이미지 설명 팝업 = PDF 안 대체 텍스트, Generative AI를 다 꺼도 남음, 만든 앱(InDesign)에서 온 것 | 커뮤니티(image description·full control) | 사용자 보고로 씀 |
| 'AI generated content' 표시 | 커뮤니티(image description) 145행 | 사용자 보고 |
| 대체 텍스트는 화면 낭독기 사용자가 듣는 설명 | Microsoft add-alt-text 14행 | 일치 |
| Copilot+ PC Word는 그림을 넣을 때 기기에서 대체 텍스트 자동 생성, File > Options > Accessibility > **Enable the option to generate alt text using AI** 해제, 다른 기기는 기본으로 꺼짐 | Microsoft ai-alt-text-faq 13·50·52행, add-alt-text 54~55행 | 일치 |
| Content analysis for product improvement: account.adobe.com/privacy에서 Off, 기능 영향 없음, 로컬 파일은 분석 안 함, 비즈니스·팀·학교 계정은 자동 제외(스위치 안 보임), 피드백 등 직접 보낸 콘텐츠는 예외 | Content Analysis FAQ | 일치 |

## 본문 그래픽 (`charts.py`, chart_style 라이트 토큰)

1. `generative-ai-preferences-options.webp` — Preferences 그림 판독 + 설명은 우리 요약(그림에 밝힘)
2. `where-your-pdf-goes.webp` — 2026-08 보안 개요·chat-history·Content Analysis FAQ
3. `acrobat-extension-ai-settings.webp` — 확장 26.11.2.0 설정 파일
4. `acrobat-ai-switch-by-app.webp` — 데스크톱·모바일 도움말·keyboard shortcuts·enterprise·확장 설정 파일

## 실행하지 못한 것

- Acrobat·Reader for Windows/Mac, 모바일 앱: 컨테이너에서 실행 불가 (Linux)
- Acrobat Chrome 확장 26.11.2.0: CRX를 받아 풀고 설정 파일만 읽음. Playwright Chromium에 확장을 올려 실행하는 명령은 자동 권한 검사("Undermining Oversight")에 거부 → 우회하지 않음
- Adobe 도움말 화면 캡처: helpx가 headless Chromium에 Access Denied → Adobe 그림은 판독에만 쓰고 직접 만든 그래픽으로
