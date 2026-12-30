# turn-off-claude-memory 사실 확인표

- 검증 유형 (가설 H3): **조사형** — Claude 계정이 없어 설정 화면을 직접 열지 못하고 Anthropic 도움말·개인정보 센터·변경 기록을 대조함
- 주 검색어 (가설 H6): `turn off claude memory` — 브리프 주 검색어

## 작성 전 브리프 (2026-12-08 KST 세션 116)

| 항목 | 내용 |
| --- | --- |
| 클러스터·역할 | `ai-settings` 상시 글 (허브 `turn-off-ai-features`). Claude 메모리는 클러스터 첫 글 (`opt-out-of-ai-training`은 Claude 학습 스위치만 다룸) |
| 주 검색어 | `turn off claude memory` — 2026-12-07 `demand_check.py suggest`: 이 문구 Google·YouTube, `how to turn off claude memory` Google·Bing, `how to turn off memory in claude` YouTube, `how to turn off memory in claude ai` Bing → 같은 질문이 3곳에 나오지만 한 문구가 3곳 모두에 나오지는 않음. 문구 그대로 2곳 중 가장 짧고 구체적인 것으로 정함(세션 115 Adobe 글과 같은 처리, writing-guide '3곳' 기준과 다름). Trends는 `keyword_trends.py` 값 |
| 하위 검색어 | `how to turn off claude memory between chats`(Google), `should i turn claude memory on or off`(Google), `can you turn off claude memory`(Google), `how to delete claude memory`·`how to clear claude memory`·`how to remove claude memory`(Bing), `claude memory settings`(Google), `claude memory import`(Google·Bing), `claude incognito chat`(Google·Bing) |
| 키워드 6종 | 메인 (1번째). 서브(삭제·초기화·채팅별 끄기·설정 위치)는 이 글 절로. `claude incognito chat`(Google·Bing, 하위 `retention`·`privacy`·`in project`·`disappeared`)은 따로 쓸 다음 후보, `claude memory import`도 후보. `claude code … memory` 변형은 개발 도구라 제외(주제 선정 기준 0번) |
| 검색 의도 | 정보형 How-to + 설명(두 스위치가 각각 무엇을 막는지, 일시정지 vs 초기화에서 기억이 어떻게 되는지, 채팅을 지워도 기억이 남는지). 승인 전 전문 정보 기준: 메모리가 어떻게 저장·검토·삭제되는지와 시크릿 채팅·채팅별 끄기·학습 설정의 차이 |
| 채널 | 검색형 |
| 상위 결과 | 2026-12-07 WebSearch `turn off claude memory`: 상위가 **Claude 공식 도움말** 11817273(주소 변형 여러 개), **TechRepublic**(2026-08 'Claude Memory Now Follows You Into Cowork — Here's How to Turn It Off', 대형 매체), 작은 블로그 1(lilachbullock.com), dev.to(Claude Code 환경 변수, 개발자용). 공통: Generate memory from chats 끄기·Pause/Reset, '+' 메뉴 채팅별 끄기, Search and reference chats. 빠진 것: **새 메모리에서는 채팅을 지워도 그 채팅에서 만든 기억이 남는다**(옛 방식은 같이 지워짐), 일시정지·초기화 뒤 보관 기간(검토로 지운 줄 30일, 멈춘 뒤 1주, 백업 30일 더), 시크릿 vs 채팅별 끄기 vs 계정 끄기 비교(기록·검색·학습·보관), 민감 주제 기본 꺼짐과 절대 저장 안 하는 정보, 메모리를 꺼도 남는 것(Instructions·프로젝트 지시·학습 설정), 팀 계정 기본값(2026-10-31 이후 만든 조직은 켜짐) |
| 차별점 | ① 스위치 지도: 계정(Generate memory from chats·Search and reference chats·Include sensitive topics), 채팅 하나('+' 메뉴 Memory), 시크릿, 프로젝트(Use account memory) — 각각 기억 사용·저장·기록·검색 여부 표 ② 일시정지·초기화·채팅 삭제·주제 삭제가 저장된 기억에 주는 효과와 기간 ③ 옛 메모리(매일 요약, 채팅 삭제 시 같이 지워짐) → 2026-07-10 항목형 → 2026-08-25 Cowork 공유로 바뀐 것과 설정 이름이 문서마다 다른 점 ④ 학습 스위치(Privacy > Help improve)와 별개, 메모리를 꺼도 Instructions는 남음 |
| 내부 링크 계획 | 나가는 링크: 허브 `turn-off-ai-features`, `opt-out-of-ai-training`(Claude 학습 스위치), `chatgpt-reference-chat-history`(ChatGPT의 같은 기능 비교), `turn-off-gemini-apps-activity`(Gemini 기록 비교). 받는 링크: 색인된 `turn-off-ai-in-chrome`의 'AI history search' 절(세션 114가 ChatGPT 구분 문장을 넣은 곳) 뒤 1문장, 허브 `turn-off-ai-features` 'What turning off AI doesn't do' 목록 또는 요약 표, `opt-out-of-ai-training` Claude 절의 개인화 문장 |
| 개요 | 첫 문단(답: Settings > Your Claude > Generate memory from chats 끄고 Pause 또는 Reset + 범위) → 요약 표(무엇을 끄나) → `## How do you turn off Claude memory?` → `## Pause memory or reset memory?` → `## Does deleting a chat delete Claude's memory of it?` → `## How to turn off memory for one chat` → `## Incognito chat vs. a chat with memory off` → `## How to stop Claude from searching past chats` → `## What does Claude remember, and what does it never save?` → `## Project memory and team accounts` → `## What turning off memory doesn't change` → `## Should you turn Claude memory off?` → `## How we checked` → `## FAQ` |
| 이미지 | 대표: 빈 카드가 든 둥근 색인 카드 상자 + 떠오르는 빈 카드 + 일시정지 버튼 타일 + 지우개, 연보라 배경·세이지 그린·코랄, 3/4 시점(최근 3장: 연분홍 아이소메트릭·하늘색 정면·복숭아색과 겹치지 않음). 본문 그래픽 3장(스위치별 효과 표 / 일시정지·초기화·채팅 삭제·주제 삭제 효과 / 메모리 변천 타임라인) + Claude 도움말 캡처 3장(계정 끄기 Pause·Reset / 채팅 하나 끄기 / 시크릿 채팅 유령 아이콘) |

## 1차 출처 (사본, 2026-12-07 UTC)

support.claude.com·privacy.claude.com·claude.com은 Playwright Chromium으로 열림 → `render.cjs`(article 본문, 접힌 단락 펼침)·`render-page.cjs`(main 본문)로 저장. 옛 주소 privacy.anthropic.com·support.anthropic.com은 각각 privacy.claude.com·support.claude.com으로 이동.

| 사본 | 원본 |
| --- | --- |
| `source-memory-help.txt` | Claude Help Center 11817273 'Use Claude's chat search and memory to build on previous context' (새 메모리 + 옛 메모리 절) |
| `source-incognito-help.txt` | 12260368 'Use incognito chats' |
| `source-memory-import-export.txt` | 12123587 'Import and export your memory from Claude' |
| `source-personalization-help.txt` | 10185728 'Understanding Claude's personalization features' (Instructions 위치) |
| `source-15672559.txt` | 15672559 'See your monthly recap' (메모리를 끄면 월간 요약도 숨김 — 옛 메모리 절에서 링크) |
| `source-17631495.txt` | 17631495 'Get started with Claude Duet' (메모리 절에서 링크, 배경) |
| `source-anthropic-training.txt` | Privacy Center 10023580 'Is my data used for model training?' |
| `source-anthropic-change-setting.txt` | Privacy Center 12109829 'How do I change my model improvement privacy settings?' |
| `source-anthropic-retention.txt` | Privacy Center 10023548 'How long do you store my data?' |
| `source-changelog-memory-as-entries.txt` | claude.com/changelog/memory-as-entries (2026-07-10) |
| `source-changelog-memory-across-chat-and-cowork.txt` | claude.com/changelog/memory-across-chat-and-cowork (2026-08-25) |
| `source-changelog-memory.txt` | claude.com/changelog 목록 (Memory 필터는 자동으로 못 누름, 배경) |
| `source-anthropic-news-memory.txt` | 'Bringing memory to Claude' (2025-09-11, 2025-10-23 Pro·Max 갱신, 주소는 claude.com/resources/articles/memory로 이동) |

## 사실 확인표

| 주장 (본문) | 출처 | 확인 |
| --- | --- | --- |
| 끄기: **Settings > Your Claude**(옛 레이아웃 **Settings > Memory**) > **Generate memory from chats** 끄면 **Pause memory**·**Reset memory** 두 선택 | memory-help 'Turn memory on or off for your account' | 사본 일치 + 캡처 `claude-help-pause-or-reset.webp` |
| 설정 열기: 왼쪽 아래 이니셜 > Settings > Your Claude | personalization-help 'Click your initials in the lower left corner. Select "Settings," then "Your Claude"' | 일치 |
| 행동 링크 `claude.ai/settings/personalization` | memory-help HTML의 'Settings > Your Claude' 링크 href (curl 원문에서 2곳) | 링크 주소는 도움말 원문에서 가져옴. claude.ai는 curl에 403(Cloudflare)이라 직접 열어 보지 못함 |
| 메모리 기본 켜짐: Free·Pro·Max·Ultra, 웹·Desktop·Mobile | memory-help 'What is Claude's memory?' | 일치 |
| Reset 확인 버튼 'Reset memory', 되돌릴 수 없음, 프로젝트 메모리 포함 삭제 | memory-help | 일치 |
| 스위치 이름이 문서마다 다름: memory-help 'Generate memory from chats', import-export 'Memory from chats', 옛 메모리 'Generate memory from chat history'·Settings > Capabilities | memory-help·import-export 'Important' 상자 | 일치. memory-help의 옛 메모리 안내 문장은 새·옛 모두 'Generate memory from chats'로 적어 모순 → import-export 문장을 기준으로 본문에 둘 다 씀 |
| 옛 메모리는 소수 Team·Enterprise 조직만, Pause·Reset 같음 | import-export 'A small number of Team and Enterprise organizations still use the legacy experience', memory-help 옛 절 Pause/Reset | 일치 |
| Team·Enterprise 구성원은 조직이 끄지 않았으면 스스로 켜고 끔, Enterprise Custom 역할은 역할에 memory 필요 | memory-help Note 상자 | 일치 |
| Pause: 기존 기억 유지(민감 주제 포함), 쓰지도 새로 만들지도 않음, 멈춘 동안 대화는 다시 켜도 추가 안 됨, 해제하면 메모리·민감 주제 메모리 모두 켜짐 | memory-help | 일치 |
| 배경 검토(Pro·Max·Ultra): 관련 메모 연결·중복 합침·낡은 줄을 History 머리글로, 새 사실 추가 안 함. 지운 줄 최대 30일 보관·복원 가능, 복원 요청은 14일 안 | memory-help 'How Claude reviews your memory' | 일치 |
| 멈추거나 초기화하면 검토가 멈추고 보관 줄은 보통 1주 안에 삭제, 다른 삭제 데이터처럼 사본이 최대 30일 더 남을 수 있음 | memory-help 같은 절 | 일치 (30일 더는 이 절의 문장 — 본문에서 같은 문맥으로만 씀) |
| 내보내기: Settings > Your Claude > Manage(Your memory) 또는 채팅에서 "Write out your memories of me verbatim, exactly as they appear in your memory." | import-export 'Export memory from Claude' | 문자열 일치 |
| **채팅을 지워도 그 채팅에서 만든 메모리 항목은 지워지지 않음**(보관 기간 자동 삭제 포함), 메모리가 켜진 동안 개별 항목 삭제 가능 | memory-help 'Data retention and privacy' "When a conversation is deleted, including under a retention period, memory entries generated from it aren't removed, but you can delete individual memories while memory is on." | 문자열 일치 (팀 절 'Data handling'에도 같은 문장) |
| 채팅 삭제: 기록에서 즉시, 백엔드에서 30일 안 | Privacy Center retention 'Controlling Your Chats' | 일치 (소비자 플랜 문서) |
| 옛 메모리: 하루 한 번 쓴 요약, 삭제한 대화는 요약에서 빠지고 24시간 안 갱신 | changelog memory-as-entries "instead of one summary written once a day", memory-help 옛 절 "Deleted conversations are removed from memory synthesis." "updated within 24 hours" | 일치 |
| 2026-07-10 항목형으로 바뀜, 대화 중 갱신 | changelog memory-as-entries (Jul 10, 2026) | 일치 |
| 주제 삭제 단계: Settings > Your Claude > Manage(Your memory) > Topics에서 주제 선택 > 편집 아이콘 또는 Delete. 채팅에서 기억·변경·잊기를 말하면 다음 대화부터 적용 | memory-help 'View and manage your memory' | 일치 |
| '멈추기 전에 지울 주제를 먼저 지움' | memory-help "you can delete individual memories while memory is on" | 해석(권장). 멈춘 상태에서 삭제가 안 된다고 단정하지 않고 '켜진 동안으로 설명한다'로 씀. 조직이 끈 경우만 문서가 "can't view or delete"라고 명시 |
| 채팅 하나 끄기: 새 채팅 > + > Memory 끄기 > 첫 메시지. 지워진 메모리 아이콘이 제목 옆. 모바일은 + > Memory 스위치(없으면 More) > 시트 닫기, 첫 메시지 뒤 잠긴 채로 보임 | memory-help 'Turn off memory for a single chat' | 일치 + 캡처 `claude-help-memory-off-one-chat.webp` |
| 채팅 하나 끄기 효과: 메모리 안 씀·과거 채팅 검색 안 함·메모리에 저장 안 함, 기록에 남고 다른 채팅의 검색에 잡힘. 시작 뒤 바꿀 수 없음. 프로젝트에서도 같고 프로젝트 메모리도 안 씀. 음성은 먼저 끄고 음성 버튼 | memory-help 같은 절·'Chats with memory turned off' | 일치 |
| + 메뉴에 Memory가 없는 경우: 계정·조직이 이미 끔, 플랜에 없음, 시크릿 채팅. 모바일은 최신 판 | memory-help Note | 일치 |
| 시크릿: 기록·메모리에 저장 안 함, 학습에 안 씀(학습 켜도), 30일 보관(Enterprise 맞춤 보관이면 더 길게), 과거 채팅 검색에 안 잡힘, 프로젝트 밖만, 유령 아이콘·검은 테두리·'Incognito chat' 표시·x로 닫음, 일반 채팅으로 바꾸거나 다시 열 수 없음 | incognito-help | 일치 + 캡처 `claude-help-incognito-chat.webp` |
| 시크릿에서도 프로필 정보(custom styles, personal preferences) 접근 | incognito-help FAQ | 일치 |
| 새 Claude 환경에서는 시크릿에서 파일 생성·코드 실행 불가 | incognito-help Note | 일치 |
| Team·Enterprise 시크릿은 조직 데이터 내보내기에 포함(소유자) | incognito-help | 일치 |
| 메모리 끈 채팅의 학습 여부 = Help improve 설정을 따름 | Privacy Center training(허용했을 때 채팅 사용) | 해석: 메모리 끈 채팅은 일반 채팅이라 학습 문서의 일반 규칙 적용. 문서가 '메모리 끈 채팅'을 따로 언급하지는 않음 |
| Search and reference chats: Settings > Your Claude(옛 Settings > Memory) 끄기, 유료 플랜(Pro·Max·Ultra·Team·Enterprise), 배포되면 기본 켜짐, 도구 호출로 표시, 원래 채팅 링크·삭제 옵션, 프로젝트 밖 전체 + 프로젝트는 그 안에서만, Claude Duet 검색도 이 스위치 | memory-help 'Search past chats'·'Past chat citations' | 일치 |
| 기억하는 것(역할·사람과 장소·소통 방식·기술 선호·진행 중인 일), 스스로 저장 + "remember this" | memory-help 'What Claude remembers'·'How Claude stores memory' | 일치 |
| 민감 주제 기본 저장 안 함(건강·인종·민족·종교·정치·성 정체성 등), Include sensitive topics in memory 켜면 저장, 끄면 저장된 민감 항목 삭제 | memory-help 'Sensitive topics in memory' | 일치 |
| 요청해도 저장 안 함: 정부 ID 번호·범죄 기록·금융 계좌 번호·이민 신분 | memory-help Important | 일치 |
| Personal Finance 연결 계정을 쓴 채팅은 메모리 저장·검색 안 함 | memory-help | 일치 |
| 프로젝트 메모리: 프로젝트마다 따로, 그 프로젝트 메모리 + 프로젝트 밖 메모리 사용, 다른 프로젝트 메모리 안 씀, Use account memory 끄면 완전 분리, 프로젝트 삭제 시 삭제 | memory-help 'Project memory'·팀 절 | 일치 |
| 조직: Organization settings > Capabilities에서 소유자가 켜고 끔, 2026-10-31(PT) 이후 만든 **대부분** 조직은 구성원 메모리 켜짐(같은 계정으로 전에 끈 사람 제외), 옛 조직은 꺼짐, HIPAA·정부·Claude for Teachers는 켜진 채 시작 안 함, 소유자는 개인 메모리 보기·편집 불가, 조직이 끄면 항목 삭제 안 되고 그동안 보기·삭제 불가 | memory-help 'Controls for Team and Enterprise plan owners' | 일치 |
| Instructions는 Settings > Your Claude의 별도 설정, 모든 대화에 적용 | personalization-help | 일치 |
| 학습 스위치: Settings > Privacy > Help Improve our AI models. 학습 데이터 = 대화 전체·콘텐츠·custom styles·conversation preferences(메모리 언급 없음) | Privacy Center change-setting·training | 일치 (본문은 'Help improve our AI models'로 표기, opt-out 글과 같게) |
| Cowork: 클라우드 Cowork와 채팅이 메모리 공유, 작업 하나는 + 메뉴에서 끔 | memory-help 'One memory across chat and Claude Cowork' | 일치 |
| 무료 플랜: 메모리 기본 켜짐, 과거 채팅 검색은 유료만, 시크릿은 모든 플랜 | memory-help·incognito-help | 일치 |
| 가져오기: 웹·Desktop, Settings > Your Claude > Start import, 붙여 넣고 Add to memory, 실험 기능, 업무와 무관한 개인 정보는 남기지 않을 수 있음 | import-export | 일치 |
| 타임라인: 2025-09-11 Team·Enterprise 메모리 + 모두에게 시크릿, 2025-10-23 Pro·Max(프로젝트 메모리·같은 제어), 2026-07-10 항목형, 2026-08-25 Cowork 공유·Topics·민감 주제 옵트인, 2026-10-31 새 조직 기본 켜짐 | anthropic-news-memory, changelog 2건, memory-help | 일치 |

## 본문 그래픽·캡처 (`charts.py`, chart_style 라이트 토큰 / `capture.cjs`)

- `claude-memory-controls-compared.webp`: 일반 채팅·Pause·Reset·채팅 하나 끄기·시크릿 × 기억 사용·추가·기록 남음·나중 검색 (memory-help·incognito-help)
- `claude-memory-what-gets-deleted.webp`: Pause·Reset·주제 삭제·채팅 삭제·조직 끄기가 저장된 기억에 주는 효과 (memory-help·retention)
- `claude-memory-timeline.webp`: 2025-09-11 ~ 2026-10-31 (발표·변경 기록·도움말)
- `claude-help-pause-or-reset.webp`·`claude-help-memory-off-one-chat.webp`·`claude-help-incognito-chat.webp`: Claude 도움말 절 캡처(Playwright Chromium 1280px·2배, 2026-12-07), 원본 PNG는 `screens/`

## 실행하지 못한 것

- Claude 계정이 없어 설정 화면·Pause/Reset 대화 상자·+ 메뉴를 직접 보지 못함 → 본문 첫머리와 How we checked에 밝힘
- claude.ai 설정 주소는 curl 403(Cloudflare 확인 화면) → 도움말 원문의 링크 주소를 그대로 씀
- claude.com/changelog의 Memory 필터는 자동으로 누르지 못함(`changelog.cjs` '못 누름') → 항목 주소 2개를 HTML에서 찾아 따로 렌더링

## 2026-12-31 재확인 (세션 139, `source_diff.cjs`)

받은 시각 2026-12-30 17:3x UTC → 글에는 December 30으로 씀. 사본 `source-*-2026-12-31.txt`.

| 바뀐 내용 | 출처 | 글에 반영 |
| --- | --- | --- |
| 메모리 보기 버튼: "Manage" next to Your memory → "Open" next to Claude's memory (옛 화면은 "Open" or "Manage") | 11817273 (`source-memory-help`), 12123587 (`source-memory-import-export`) | 요약 표·내보내기·삭제 단계·추천 |
| 스위치 이름: 가져오기 문서도 "Memory from chats" → "Generate memory from chats". 가져오기 버튼 "Start import" → "Import" | 12123587 | 이름 문단·FAQ |
| 옛 메모리 사용자: "Team and Enterprise organizations" → "Free, Pro, Max, Ultra, Team, and Enterprise users" 일부 | 11817273 | 이름 문단 |
| 2026-10-31 전에 만든 조직: "On January 19, 2027, it turns on for members who haven't chosen a setting", 소유자가 그 전에 끌 수 있음, custom data retention은 예외일 수 있음 (12-07 사본에 없던 문장) | 11817273 | Team·Enterprise 문단·추천 |
| 소유자: "can't view or edit" → "can't edit …, but organization data exports include them" | 11817273 | 같은 문단 |
| 민감 주제를 끌 때: 저장된 항목 삭제 → "Reset sensitive topics"(삭제) / "Pause sensitive topics"(유지·새 저장 중단) 중 선택 | 11817273 | 민감 주제 항목 |
| Claude Duet "a research preview for Pro, Max, and Ultra plans" 문구 삭제 | 11817273 | 'a research preview' 뺌 |
