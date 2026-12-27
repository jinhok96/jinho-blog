# turn-off-ai-features 사실 확인표

- 검증 유형 (가설 H3): **일부** — 허브. 핵심은 Apple·Google·Microsoft 도움말 대조(How we checked). 직접 실행 결과는 상시 글(Firefox·Edge·Chrome 시험)에서 인용 + 2026-10-29 Chrome 156 메뉴 이름 직접 확인
- 주 검색어 (가설 H6): `turn off ai` — 브리프 주 검색어

## 작성 전 브리프

| 항목 | 내용 |
| --- | --- |
| 클러스터·역할 | `ai-settings` **허브** (상시 글 5편 `turn-off-ai-in-chrome`·`check-if-image-is-ai-generated`·`gemini-gems-to-skills`·`turn-off-gemini-in-gmail`·`turn-off-copilot-in-word` 모두 연결, 칼럼 `gemini-connected-apps`·`gemini-free-flash-lite`·`gemini-android-auto-personal-intelligence`·`chrome-http-warning-default`도 연결). 개선 세션 3번(허브 작성) |
| 주 검색어 | `turn off ai` — `demand_check.py suggest "turn off ai"` (2026-10-23) Google·Bing·YouTube 3곳. Search Console에서 `turn-off-ai-in-chrome`이 `turn off ai` 57위(2026-10-22 분석). 허브는 상위 검색어를 맡음(traffic-playbook 8번). 제목에는 자동완성 하위 검색어의 제품명(Chrome·Gmail·Word)을 넣음 |
| 하위 검색어 | `turn off ai overview google`·`turn off ai mode` (Google·Bing), `turn off ai in gmail` (Bing·YouTube), `turn off ai on iphone` (YouTube), `turn off ai in windows 11`·`turn off ai copilot` (Bing), `how to turn off ai features in chrome/gmail/google docs` (Google·Bing) |
| 검색 의도 | 정보형(How-to) 모음. 제품마다 어디서 끄는지·완전히 꺼지는지 |
| 채널 | 검색형 |
| 상위 결과 (WebSearch `how to turn off ai`, 2026-10-23) | productlift(SaaS 도움말)·seeclickfix 스팸성 페이지·Honor 블로그(Android 제조사 자사)·Croma(인도 쇼핑몰 블로그)·Consumer Reports(유료 회원 전용). 공통: 제품별 토글 나열. 빠진 것: 완전히 꺼지는지 vs 버튼만 숨기는지 구분, iOS 27에서 Apple Intelligence 전체 스위치가 문서에 없고 기능별로 끈다는 점, Google 검색 AI Overviews는 끌 수 없다는 Google 공식 문구, Labs "AI in Search"를 꺼도 AI Overviews는 남는다는 점 |
| 차별점 | 제품별 "완전히 끔 / 일부만 / 끌 수 없음" 판정표 (1차 출처 + 우리 상시 글의 Chrome 소스 코드·Microsoft 문서 확인 결과), iOS 27 기능별 스위치 표, 끄는 것과 지우는 것의 차이 |
| 내부 링크 계획 | 나가는 링크: 상시 글 5편 전부 + 칼럼 4편. 받는 링크: 색인된 같은 클러스터 글 `gemini-gems-to-skills`·`check-if-image-is-ai-generated`에서 각 1문장 + 색인 전 `turn-off-gemini-in-gmail`·`turn-off-copilot-in-word`에서 1문장. `turn-off-ai-in-chrome`은 V3 판단 기간(11-18)이라 판정 후 추가 |
| 개요 | Quick answer 표 → Is there one switch? → Chrome → Gmail·Docs → Gemini app → Google Search → Word·Microsoft 365 → Windows 11 Copilot → iPhone Apple Intelligence → What turning off doesn't do → Spotting AI images → Which to turn off first |
| 이미지 | 대표: 기기 세 대 옆 큰 토글 스위치, 하늘색 배경 + 복숭아·라일락, 정면 시점. 본문 그래픽 3장: 제품별 끌 수 있는 범위 표, iPhone iOS 27 기능별 스위치 경로, 제품별 메뉴 경로 |

## 사실 확인

| 주장 | 출처 | 확인 방법 |
| --- | --- | --- |
| AI Overviews는 핵심 검색 기능이라 끌 수 없음, 검색 후 Web 필터를 고르면 AI Overviews 없는 텍스트 링크만 | Google Search Help 14901683 "Show only web links in Google Search" | curl HTML 본문 (`source-google-ai-overviews-help.txt`) |
| Labs의 "AI in Search"를 끄면 실험 기능 참여만 끔 (새 실험 알림·체험) | 같은 문서 "AI in Search features in Labs" | 같음 |
| AI Mode는 AI Overviews를 확장한 검색 경험 | Google Search Help 16011537 | curl |
| iOS 27 등 27.0에서 Apple Intelligence가 지원 기기에 자동으로 켜짐(OS 일부) | Apple Support 121115 | curl (`source-apple-get-started-apple-intelligence.txt`) |
| iPhone 기능별 끄기: Siri AI(Settings > Siri > Turn Off Siri), Siri Classic 전환, Messages 요약, Mail 요약, 알림 요약, 우선 알림 등 | iPhone User Guide iOS 27 "Turn off and restrict access to Apple Intelligence features on iPhone" (iph3fed3f2c3) | curl (`source-apple-iphone-turn-off-apple-intelligence.txt`). 이 문서에 Apple Intelligence 전체 스위치는 없음 |
| Screen Time > Content & Privacy Restrictions > Siri: Don't Allow Siri / Siri (Classic Version) / Siri AI 기능별 Allow·Block | iPhone User Guide iOS 27 Screen Time (iph3ff83f3b1) | curl (`source-apple-iphone-screen-time-siri.txt`) |
| 새 Windows 11 PC에 Copilot 앱이 기본 설치, Microsoft Store에서 받는 앱 | Microsoft Support "Access Microsoft 365 Copilot on Windows" | curl (`source-ms-access-copilot-on-windows.txt`) |
| Copilot 앱(소비자용)은 Settings > Apps > Installed apps에서 ... > Uninstall로 제거 가능 | Microsoft Learn "Manage Copilot app in Windows" | curl (`source-learn-manage-copilot-app-windows.txt`) |
| Windows 앱 제거 경로 Start > Settings > Apps > Installed apps > More > Uninstall | Microsoft Support uninstall apps | curl (`source-ms-uninstall-apps-windows.txt`) |
| Chrome·Gmail·Word·Gemini·이미지 판별 요약 | 각 상시 글 (각 글 tests/{slug}/factcheck.md에 1차 출처) | 기존 글 본문과 대조 |

## 확인하지 못한 것

- Meta AI(Instagram·WhatsApp·Facebook): meta.com 도움말은 JS 렌더링, WebFetch로 본 알림 설정 문서에 끄는 방법 없음 → 허브에서 방법을 쓰지 않음 (후속 상시 글 후보)
- Samsung Galaxy AI: 1차 출처 미확인 → 쓰지 않음
- Windows 작업 표시줄 Copilot 토글: 공식 문서 미확인 → 쓰지 않음
- 직접 실행: 이번 허브는 문서 기반. Chrome 156 화면은 `turn-off-gemini-in-gmail` 세션 39 캡처 결과를 상시 글에서 인용

## 2026-10-29 Chrome 메뉴 이름 (세션 64 개선 세션)

세션 63(`chrome-enhanced-autofill-gmail`)에서 Chrome 156 새 프로필의 왼쪽 메뉴가 첫 실행 **AI innovations** → 두 번째 실행 **AI in Chrome**으로 바뀐 것을 보고, 허브가 안내하는 경로를 다시 확인했다.

- 실행: `dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb`를 `dpkg-deb -x`로 풀어 **Google Chrome 156.0.8078.73**(세션 63과 같은 판), Xvfb `:99` 1280×900, 새 프로필(`--user-data-dir`) 10개를 각각 2번 실행, Google 로그인 없음. `menu_check.py`(왼쪽 메뉴 링크 이름·`chrome://settings/ai` 첫 문구·Local State의 variations 키), `ai_page.py`(같은 페이지 문구 전체·캡처). 2026-10-29 03:32~03:40 UTC
- 결과 (메뉴 `/ai` 항목 이름)

| 프로필 | 1번째 실행 | 2번째 실행 |
| --- | --- | --- |
| p1 | AI innovations | **AI in Chrome** |
| p2 | AI innovations | AI innovations |
| p3 | AI innovations | AI innovations |
| p4 | AI innovations | AI innovations |
| p5 | AI innovations | **AI in Chrome** |
| p6 | AI innovations | AI innovations |
| p7 | AI innovations | **AI in Chrome** |
| p8 | AI innovations | AI innovations |
| p9 | AI innovations | AI innovations |
| p10 | AI innovations | AI innovations |

- 첫 실행 10/10 **AI innovations**, 두 번째 실행 3/10 **AI in Chrome**. 10개 프로필 모두 첫 실행 중에 같은 variations seed(`variations_seed_serial_number` 같음, 가져오기 실패 0)를 받았고 `low_entropy_source3`는 프로필마다 다름(1461·106·7964·7037 …) → 서버 실험 설정이 프로필마다 다르게 적용된 것으로 해석 (Google 문서로 확인한 것은 아님 → 글에는 "Two computers on the same Chrome version can show different names"까지만 씀)
- 두 이름 모두 주소는 `chrome://settings/ai`, 페이지 문구(로그아웃 상태 DOM 전체: Automated Password Change·History search, powered by AI·Help me write·Suggestions, powered by AI·Select text to ask Gemini·Skills in Chrome·Talk to type·Try it on·Google Search AI Mode and connected apps·On-device AI)가 제목만 빼고 같음 (p5 vs p6 `ai_page.py` 출력 대조). 캡처 `screens/chrome-156-menu-ai-in-chrome.webp`·`screens/chrome-156-menu-ai-innovations.webp`(무손실, 관리 브라우저 줄은 컨테이너 정책 파일 때문)
- 언어 파일 `locales/en-US.pak`(`../chrome-enhanced-autofill-gmail/pak_strings.py`): 리소스 7569 `AI innovations`, 7570 `AI in Chrome` 두 문구가 나란히 있음
- 반영: 첫 문단·요약 표·"words also differ" 문단·Chrome 절(10개 중 3개 결과 1문장)·How we checked, 그래픽 2장(`charts.py`: 요약 그래픽 Chrome 설명 + Firefox 행 추가, 경로 그래픽 Chrome 상자 "AI innovations or AI in Chrome" + Firefox 행 추가. Firefox 경로는 `turn-off-ai-in-firefox` 세션 62 화면 확인 내용). `updatedAt` 2026-10-29
- 함께 고친 글: `turn-off-gemini-in-gmail` 118행 경로 괄호에 "on some computers the AI innovations item is named AI in Chrome" (`updatedAt` 그대로). `turn-off-ai-in-chrome`은 검증 기록 V3(11-18 판정) 전이라 손대지 않음 → 판정 뒤 같은 문장 반영

## 2026-11-28 Gemini History 개정 반영 (세션 106 개선 세션, 허브 갱신)

주간 SEO 점검(11-22) 우선순위 1의 남은 글. V9(색인 요청) 판정이 11-26에 끝나 허브를 고칠 수 있게 됨. 한 가지 변경(Gemini 절 정확성 갱신)이고 노출이 없어(Discovered) `--compare` 대상 아님 → 검증 기록 없음.

| 주장 | 출처 (이번 세션 Chromium 렌더링, `source-*-2026-11-28.txt`) | 확인 |
| --- | --- | --- |
| 웹 경로 **Settings > History**, **On > Turn off** 또는 **Turn off and delete history** | https://support.google.com/gemini/answer/13278892?hl=en&co=GENIE.Platform%3DDesktop (`source-gemini-13278892-desktop-2026-11-28.txt`) | "At the bottom, click Settings   History .", "Near the top, click On  Turn off or Turn off and delete history." (11-22 사본과 본문 동일, 주소 줄만 다름) |
| History를 꺼도 약 2개월 보관 | 같은 쪽 | "Even when History is off, your conversations will be saved with your account for around two months …" |
| History가 꺼지면 쓸 수 있는 앱: Device assistance·Gemini Notebook·Messages·Phone·WhatsApp | 같은 쪽 'When History is off' | 다섯 줄 그대로 |
| 연결 해제 경로 Customize > Connectors > More options > Disconnect | https://support.google.com/gemini/answer/13695044?hl=en (`source-gemini-13695044-2026-11-28.txt`) | "On the sidebar, click Customize", "At the top, click Connectors.", "To disconnect an app, click More options   Disconnect ." |
| 연결 앱 목록 **97개**(11-28), 10월 83개 | https://support.google.com/gemini/table/17434654?hl=en (curl 원문 → `../gemini-connected-apps/parse_apps.py` → `connected-apps-2026-11-28.json`) | 97행. 11-19(90행) 대비 새 7개 Albertsons·Any.do·GoDaddy·Google Analytics·Safeway·Shaw's·Target, 빠진 앱 0. 10-23 83행은 `../gemini-connected-apps/connected-apps-2026-10-23.json` |
| 새 History 설정·"rolling out … in the coming weeks"(11-16 발표) → 옛 이름 Keep Activity가 남은 계정 1문장 | https://blog.google/innovation-and-ai/products/gemini-app/updated-controls/ (`source-blog-google-2026-11-16-updated-controls-2026-11-28.txt`) | "if you turn your new History setting off, future chats will be saved for around two months", "We'll start rolling out these changes globally in the Gemini app in the coming weeks." |
| 휴대폰·태블릿은 Google Assistant로 돌아갈 수 없음 | https://support.google.com/gemini/answer/16938321?hl=en (`source-gemini-16938321-2026-11-28.txt`) | 이번 사본 73행 "You can no longer switch to Google Assistant on phones and tablets."(11-22 사본과 같은 줄). 기본 비서 None 경로는 57~58행 |

- 바꾼 곳: Connected Apps 절 둘째 문단(Gemini Apps Activity·Keep Activity → Gemini History, 끄는 경로·2개월·남는 앱, 새 문단으로 97개 목록), Android 절 끝 문장, 'What turning off AI doesn't do'의 Gemini 줄, How we checked 11-28 줄. `updatedAt` 2026-11-28T18:00Z
- 그대로 둔 것: 요약 표·그래픽 2장(Customize > Connectors > Disconnect 경로는 그대로 맞음), Gems → skills 문장(V8 12-03 판정 대상 글 링크만)

## 2026-12-27 허브 갱신 (개선 세션, 주간 점검 12-20 우선순위 2)

Acrobat ~ Pinterest 라벨까지 새 글이 요약 표 행으로만 들어가 있던 것을 설명·첫 두 문단·그림·절까지 맞춤. 새 사실은 더하지 않고 **각 상시 글(1차 출처는 글별 tests/{slug}/factcheck.md)의 문장을 요약**했고, 요약 전에 각 글 첫 문단을 이번 세션에서 다시 읽어 대조.

- 그림: `charts.py`의 제품별 범위 그림을 2장으로 (`ai-off-switch-by-product` 브라우저·검색·컴퓨터 12행, `ai-off-switch-phones-social` 휴대폰·스피커·소셜 12행). 판정 기준: 그 제품의 AI를 설정만으로 모두 끄면 Fully off, 일부 기능만이면 Partly, AI를 끄는 설정이 없으면 No switch (Pinterest·Snapchat·AI Overviews)
- 표: Instagram·Samsung Galaxy AI 행 추가 (두 글은 표에 없었음)
- 새 절 2개: 소셜·영상 앱, Acrobat·Zoom·Google Photos·Echo. 상황별 추천 1줄, How we checked 1문장
- Firefox 162: `../turn-off-ai-in-firefox/factcheck.md` 2026-12-27
- 다시 열지 않은 것: 각 앱의 도움말·설정 화면 (본문 How we checked에 밝힘)
