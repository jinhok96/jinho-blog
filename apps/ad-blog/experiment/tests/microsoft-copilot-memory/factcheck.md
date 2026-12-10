# microsoft-copilot-memory 사실 확인표

- 검증 유형 (가설 H3): **조사형** — Microsoft 계정·업무 계정으로 Copilot에 로그인하지 못해 설정 화면을 직접 열지 못하고 Microsoft Support·Learn 문서를 대조함
- 주 검색어 (가설 H6): `microsoft copilot memory` — 브리프 주 검색어

## 작성 전 브리프 (2026-12-11 KST 세션 119)

| 항목 | 내용 |
| --- | --- |
| 클러스터·역할 | `ai-settings` 상시 글 (허브 `turn-off-ai-features`). Copilot 메모리는 클러스터 첫 글 (`opt-out-of-ai-training`은 Copilot 학습 스위치가 없다는 것만, `turn-off-copilot-in-word`·`turn-off-copilot-in-edge`는 앱 안 Copilot 끄기만 다룸). 메모리 글 시리즈 4번째(ChatGPT Reference chat history·Claude 메모리·Claude 시크릿 다음) |
| 주 검색어 | `microsoft copilot memory` — 2026-12-10 `demand_check.py suggest`: **Google·Bing·YouTube 3곳**. `copilot memory`도 3곳이지만 하위가 GitHub·VS Code(개발 도구) 위주라 덜 구체적이고 README 0번과 섞임. `turn off copilot memory`는 Google·Bing 2곳, `how to turn off copilot memory` Google 1곳 → 3곳에 나오는 가장 구체적인 변형으로 `microsoft copilot memory`. Trends는 `keyword_trends.py`로 |
| 하위 검색어 | `microsoft 365 copilot memory`(Google·Bing), `microsoft copilot memory retention policy`(Google·Bing), `microsoft copilot memory retention`·`not working`·`feature`·`usage`(Google), `microsoft copilot memory settings`(Bing), `turn off copilot memory`(Google·Bing), `how do i turn off copilot memory`·`how to clear/delete/erase copilot memory`(Bing), `turn on copilot memory`(Google), `copilot memory vs custom instructions`(Google) |
| 키워드 6종 | 메인 (1번째). 서브(끄기·지우기·보관 기간·업무 계정)는 이 글 절로. 동의어 `clear/delete/erase copilot memory`(Bing)는 같은 절. 사이트 주소형(`copilot.com` 설정)·오타형은 승인 뒤. 미래형은 Copilot 새 앱 'Home' 배포 완료 뒤 후보 |
| 검색 의도 | 정보형 설명 + How-to: Copilot이 무엇을 기억하나, 끄면 지워지나, 언제 실제로 지워지나(보관), 업무 계정은 무엇이 다른가. 승인 전 전문 정보 기준: 메모리 종류별 저장 위치·삭제 규칙·관리자 보관 정책 적용 여부 |
| 채널 | 검색형 |
| 상위 결과 | 2026-12-10 WebSearch `microsoft copilot memory`: ① Microsoft Tech Community 블로그 'Introducing Copilot Memory'(공식, 2025-07) ② microsoft.com 소비자 글 'AI that doesn't just remember'(공식, 2025-05) ③ Thurrott(작은 매체, 2025) ④ 대학 도서관 소식(작은 블로그) ⑤ Neowin(매체, 2025). `microsoft copilot memory turn off`: 상위가 모두 Microsoft Support 문서(개인정보 제어·메모리 관리·개인화) + Learn 관리자 문서. **빠진 것**: 2026-08-18 새 앱에서 '끄기 = 지우기'가 바뀐 것(옛 앱은 끄면 잊음, 새 앱은 끄면 남음), 메모리 종류 4가지별 삭제 규칙, Chat history 끄기 30일 안에 다시 켜면 복원, 채팅을 모두 지우면 7일, 관리자 Purview 보관 정책이 메모리에 적용되지 않음, 저장 위치(Exchange 사서함 숨은 폴더), 개인화 광고가 저장된 메모리를 쓸 수 있음 |
| 차별점 | ① 옛 앱 vs 새 앱 비교(끄기의 의미가 뒤집힘) ② 메모리 4종(저장된 기억·채팅 기록 추론·맞춤 지시·업무 인사이트) × 스위치 효과 표 ③ 실제로 지워지는 시점 그래픽(7일·30일·지울 때까지) ④ 업무 계정: 관리자 Enhanced personalization, 보관 정책 미적용, eDiscovery로 검색 가능, 임시 채팅도 관리자 열람 가능, 감사 로그 없음 ⑤ 메모리를 꺼도 남는 것: 광고 개인화(저장된 메모리 사용 가능)·One shared experience·임시 채팅 |
| 내부 링크 계획 | 나가는 링크: 허브 `turn-off-ai-features`, `turn-off-copilot-in-edge`(Edge의 Copilot 버튼), `turn-off-copilot-in-word`(Word의 Copilot), `opt-out-of-ai-training`(Copilot 학습), `turn-off-claude-memory`(채팅을 지워도 기억이 남는 같은 동작). 받는 링크: 색인된 `turn-off-ai-in-chrome` '다른 브라우저·휴대폰' 절 Microsoft Edge 줄(링크 1 → 2), 허브 `turn-off-ai-features` 'What turning off AI doesn't do', `opt-out-of-ai-training` Copilot 절('What you can still do' 문단), `turn-off-copilot-in-edge` |
| 개요 | 첫 문단(답: Settings > Personalization > Saved memories 끄기 + 끄기는 지우지 않음 + Delete all memories + Chat history) → 요약 표 → `## What does Microsoft Copilot memory remember?` → `## How do you turn off Microsoft Copilot memory?` → `## Does turning off Copilot memory delete it?` → `## How do you fully delete what Copilot knows?` → `## How long does Copilot keep memories?` → `## What's different with a work or school account?` → `## What memory settings don't change` → `## Older Copilot app versus the new app` → `## Which setting should you use?` → `## How we checked` → `## FAQ` |
| 이미지 | 대표: 빛나는 빈 종이쪽이 든 둥근 유리병 + 위에 뜬 말풍선 + 빈 종이를 쓸어 담는 쓰레받기·솔, 연한 아쿠아 배경·탠저린·슬레이트 블루, 위에서 내려다본 시점(최근 3장: 모래 베이지 아이소메트릭·버터 노랑 정면·연보라 3/4와 겹치지 않음). 본문 6장: 그래픽 3(기억 4종과 스위치·지워지는 시점·옛 앱 vs 새 앱, `charts.py`) + Microsoft 문서 캡처 3(개인 계정 Memory 절·두 단계 완전 삭제 절·Learn 보관 절, `capture.cjs` 2배) |

## 1차 출처 (사본, 2026-12-10 UTC)

support.microsoft.com·learn.microsoft.com은 Playwright Chromium으로 열림 → `render-main.cjs`(main 본문, 접힌 단락 펼침)로 저장. 소비자 Copilot의 옛 topic 주소(b3231eae·cba7b79a)는 업무 계정 쪽 'Manage memory in Microsoft Copilot'·'Personalize what Microsoft Copilot remembers' 주소로 이동해 같은 문서(사본 비교로 확인, 중복 사본은 지움). Learn `microsoft-365/copilot/copilot-personalization-memory`는 `copilot/manage/copilot-personalization-memory`로 이동. account.microsoft.com(개인정보 대시보드)은 기본 curl로 연결 안 됨(000)이지만 `extlink_check.py`(브라우저 UA)는 200 — 로그인 리디렉트(`/account/privacy?silentSignInAttempt=1`)라 Microsoft 문서의 짧은 href `https://account.microsoft.com/privacy` 그대로 씀.

| 사본 | 원본 |
| --- | --- |
| `source-individuals-privacy-controls.txt` | Microsoft Copilot for individuals: your privacy controls and choices (새 앱, 개인 Microsoft 계정) |
| `source-individuals-activity-history.txt` | Microsoft Copilot for individuals: your activity history (새 앱, 학습 문장) |
| `source-individuals-overview.txt` | Microsoft Copilot for individuals: your data, privacy, and responsible AI (새 앱 2026-08-18) |
| `source-consumer-privacy-controls.txt` | Microsoft Copilot privacy controls (옛 앱 전용이라고 명시) |
| `source-older-app-privacy-faq.txt` | Privacy FAQ for Microsoft Copilot (옛 앱 전용, 12-31 이전 안내) |
| `source-m365-manage-memory.txt` | Manage Copilot Memory in Microsoft Copilot (업무 계정 단계, 기본 켜짐) |
| `source-m365-personalize.txt` | Personalize what Microsoft Copilot remembers (메모리 4종·완전 삭제 두 단계·30일 복원·임시 채팅) |
| `source-m365-chat-history.txt` | How Microsoft Copilot Chat history works (모든 Copilot에 적용, Chat history 끄기 30일) |
| `source-m365-custom-instructions.txt` | Customize how Microsoft Copilot responds to you |
| `source-learn-personalization-memory.txt` | Microsoft Learn Manage Copilot personalization and memory (관리자, 2026-11-03 갱신) |
| `source-privacy-dashboard-activity.txt` | Manage your Copilot activity history in the privacy dashboard (개인 계정 전체 기록 내보내기·삭제) |

## 사실 확인표

| 주장 (본문) | 출처 | 확인 |
| --- | --- | --- |
| 새 Copilot 앱은 2026-08-18부터, 개인 계정 문서는 새 앱에만 적용 | individuals-overview·privacy-controls 'Important' | 사본 문자열 |
| 개인 계정 끄기: Settings > Personalization > Saved memories 끄기 | individuals-privacy-controls Memory 절 | 사본 문자열 + 캡처 |
| 개별 삭제 Manage > Delete 아이콘, 전체 Delete all memories | individuals-privacy-controls | 사본 문자열 + 캡처 |
| 'Turning off Copilot Memory doesn't automatically delete already saved memories' | individuals-privacy-controls, m365-manage-memory | 사본 문자열 (인용) |
| 메모리 저장은 기본 켜짐 ('Saving memories is On by default') | m365-manage-memory | 사본 문자열 (업무 계정 문서) |
| 'Copilot, remember that…'로 저장, 'Memory updated' 알림 | m365-manage-memory | 사본 문자열 |
| 'What do you know about me?' 요약, 'Forget …'로 항목 삭제 | m365-personalize(업무, work insights 포함), older privacy-controls(옛 앱 예시) | 사본 문자열 |
| 개인화 방식 5가지(저장된 기억·채팅 기록 추론·업무 인사이트·맞춤 지시·임시 채팅에서 잊기) | m365-personalize | 사본 문자열 |
| 메모리가 적용되는 곳: Copilot 앱 Chat, Excel·Outlook·PowerPoint·Teams·Word의 Copilot, Edge의 Copilot, Workspaces, Learning Agent. Cowork·Code·Autopilot 제외 | m365-personalize | 사본 문자열 |
| Saved memories를 끄면 chat history·work insights도 쓸 수 없음 | m365-personalize ('If you turn off saved memories, chat history and work insights won't be available') | 사본 문자열 |
| 완전 삭제 두 단계: 저장된 기억 삭제 + Chat history 끄기(추론 삭제) | m365-personalize 'How do I fully delete' | 사본 문자열 + 캡처 |
| 업무 계정은 'Chat history & work insights' 스위치, 업무 내용 기반 기억도 삭제 | m365-personalize, m365-chat-history | 사본 문자열 |
| Chat history를 30일 안에 다시 켜면 지운 기억을 되돌림 | m365-personalize, m365-chat-history | 사본 문자열 + 캡처 |
| Chat history 끄기 뒤 30일이 지나면 추론 삭제 | m365-chat-history ('After 30 days, inferences … are deleted'), learn ('deleted after 30 days') | 사본 문자열 |
| 정보가 나온 채팅을 모두 지우면 7일 안에 chat history 세부에서 흔적 삭제 | learn Chat history 절 | 사본 문자열 |
| 채팅을 지워도 그 채팅에서 만든 저장된 기억은 남음 | learn Saved memories 절 | 사본 문자열 + 캡처 |
| 저장된 기억은 사용자가 Settings > Personalization에서 지울 때까지 보관 | learn Saved memories 절 | 사본 문자열 + 캡처 |
| 맞춤 지시 스위치를 꺼도 지시 내용은 지워지지 않음 | learn Custom instructions 절 | 사본 문자열 |
| Chat history 문서는 개인 계정(Personal·Family·Premium·Pro)·업무 계정·무료 Copilot Chat 모두에 적용 | m365-chat-history 'This article applies to' | 사본 문자열 |
| 임시 채팅: 메모리 쓰지도 저장하지도 않음, 기록에 안 남음, 조직 보관 정책으로 남을 수 있고 관리자 접근 가능 | m365-personalize, learn FAQ 'Are temporary chats discoverable' | 사본 문자열 |
| 기억(저장된 기억·채팅 기록 추론·맞춤 지시)은 사용자 Exchange 사서함 숨은 폴더에 저장 | learn | 사본 문자열 |
| Purview 보관 정책·레이블은 Copilot 메모리에 적용 안 됨, 메모리 전용 보관 관리자 제어 없음 | learn | 사본 문자열 + 캡처 |
| 관리자 Enhanced personalization 기본 켜짐, 끄면 사용자 스위치 3개가 꺼진 채 켤 수 없음 | learn | 사본 문자열 |
| 관리자는 eDiscovery·Content Search로 기억 검색, Graph Explorer로 삭제 가능. 맞춤 지시는 검색 안 됨 | learn | 사본 문자열 |
| 메모리·개인화 동작은 Purview 감사 로그 없음, 관리자는 저장 내용 종류를 제한할 수 없음 | learn FAQ | 사본 문자열 |
| 업무 인사이트: 이메일·Teams 채팅·회의 기록, 보낸 메일로 글투 학습해 초안 | m365-personalize | 사본 문자열 |
| Copilot 메모리는 Copilot 라이선스 유무와 관계없이 Copilot Chat 사용자에게 제공, 미리 보기(preview) | learn | 사본 문자열 |
| 업무 계정 경로: ... Settings and more > Chat settings > Personalization > Saved memories 타일 > Manage saved memories | m365-manage-memory | 사본 문자열 |
| 개인화 광고는 채팅 기록·저장된 기억 등을 쓸 수 있음, Allow ads personalization 스위치, 18세 미만 없음 | individuals-privacy-controls | 사본 문자열 |
| One shared experience: Bing·Edge·MSN과 Copilot 경험 공유 스위치 | individuals-privacy-controls | 사본 문자열 |
| 새 앱: 프롬프트·응답·파일 내용은 기초 모델 학습에 안 씀 | individuals-activity-history | 사본 문자열 |
| 개인 계정 전체 기록: 개인정보 대시보드 Privacy > Empower your productivity > Copilot > Your Copilot app activity history, Export/Delete all activity history | privacy-dashboard-activity | 사본 문자열 |
| 옛 앱: Memory > Personalization and memory, 끄면 'Copilot will forget its memories', Delete all Memory는 대화 기록을 지우지 않음 | consumer-privacy-controls(옛 앱) | 사본 문자열 |
| 옛 앱: 민감한 주제(나이·성별·인종·성적 지향·건강·정치)로 개인화하지 않게 설계 | older-app-privacy-faq | 사본 문자열 |
| 옛 앱 사용자는 2026-12-31까지 새 앱에 로그인해야 채팅·콘텐츠 보존 | older-app-privacy-faq 'Action required' | 사본 문자열 |
| 개인 계정 새 앱의 임시 채팅·민감 주제 처리 | - | 개인 계정 문서에 없음 → 본문에 업무 계정 문서 기준이라고 밝힘 |

## 시험 범위

- Copilot에 Microsoft 계정·업무 계정으로 로그인하지 않음(계정 없음). 설정 이름·경로는 Microsoft 문서 문장과 캡처로만
- 개인 계정 문서(Settings > Personalization)와 업무 계정 문서(... Settings and more > Chat settings > Personalization)의 경로가 다름 → 본문에 두 경로를 계정별로 씀
- copilot.microsoft.com은 copilot.com으로 이동(curl 200) → 행동 링크는 copilot.com
