# claude-incognito-mode 사실 확인표

- 검증 유형 (가설 H3): **조사형** — Claude 계정이 없어 시크릿 채팅을 직접 열지 못하고 Anthropic 도움말·Privacy Center와 Chrome 도움말을 대조함
- 주 검색어 (가설 H6): `claude incognito mode` — 브리프 주 검색어

## 작성 전 브리프 (2026-12-09 KST 세션 117)

| 항목 | 내용 |
| --- | --- |
| 클러스터·역할 | `ai-settings` 상시 글 (허브 `turn-off-ai-features`). Claude 글 2번째(`turn-off-claude-memory` 12-08), 그 글의 '시크릿 vs 채팅 하나 끄기' 절보다 시크릿이 **무엇을 남기는지**에 집중 |
| 주 검색어 | `claude incognito mode` — 2026-12-08 `demand_check.py suggest`: 이 문구 **Google·Bing·YouTube 3곳**(`claude incognito`도 3곳이지만 덜 구체적). Trends는 `keyword_trends.py` 값(같은 날 `trends_compare.py`는 429로 실패) |
| 하위 검색어 | `claude incognito mode shortcut`(Google·Bing), `claude incognito chat`(Google·Bing), `what does claude incognito mode do`·`does claude have incognito mode`(Bing), `claude incognito mode privacy`·`… safe`·`… history`·`… meaning`·`… desktop`·`… mac`·`… not working`(Google) |
| 키워드 6종 | 관련 질문 변형 (Claude 메모리 메인 글 `turn-off-claude-memory`의 하위 질문을 따로 쓴 1번째). `claude incognito mode cli`·`incognito mode claude code`는 개발 도구라 제외(주제 선정 기준 0번), `claude incognito reddit`은 사이트 키워드라 승인 뒤 |
| 검색 의도 | 정보형 설명(무엇을 하나·안전한가) + How-to(켜기·단축키·안 보일 때). 승인 전 전문 정보 기준: 시크릿 채팅이 Anthropic 쪽에서 얼마나·왜 보관되고, 학습·안전 검토·피드백·조직 내보내기에 어떻게 다뤄지는지 |
| 채널 | 검색형 |
| 상위 결과 | 2026-12-08 WebSearch `claude incognito mode`: **Claude 공식 도움말** 12260368(주소 변형 여러 개), **TechRadar·Yahoo**(2025-09 발표 소식, 대형 매체), Medium 개인 글 2, guideflow(클릭 튜토리얼 도구), digitalcitizen.life·ai-toolbox.co·vibecodingacademy(작은 블로그). 공통: 유령 아이콘·기록·메모리에 안 남음·30일. 빠진 것/틀린 것: 한 가이드는 'Help improve Claude를 따로 꺼야 한다'고 씀(Privacy Center는 켜져 있어도 시크릿은 학습 안 함), **안전 플래그 예외(입출력 2년·점수 7년)**, **피드백 버튼 5년**, 시크릿에서 만든 아티팩트가 Artifacts 탭에 남음, 프로필 설정은 읽음, 월간 요약 사용 시간에 포함, 새 Claude 환경에서 파일·코드 불가·연결 앱 파일 전송 불가, 단축키(도움말 그림 ⇧⌘I), 브라우저 비공개 창과 차이 |
| 차별점 | ① 닫은 뒤 시간표: 화면에서 즉시 사라짐 → 30일(Enterprise 맞춤 보관이면 더 길게) → 플래그되면 2년/7년, 피드백 5년 ② 꺼지는 것 vs 남는 것 지도(기록·메모리·검색·학습 vs 서버 30일·프로필·아티팩트·사용 시간·조직 내보내기·Compliance API) ③ 'Help improve' 스위치 오해 정리 ④ Chrome Incognito 창과 비교(브라우저 비공개 창에서 로그인한 Claude 채팅은 계정에 저장됨) ⑤ 단축키 ⇧⌘I(도움말 그림 판독)와 아이콘이 안 보이는 이유 |
| 내부 링크 계획 | 나가는 링크: 허브 `turn-off-ai-features`, `turn-off-claude-memory`(메모리 끄기·채팅 하나 끄기), `opt-out-of-ai-training`(학습 스위치), `chatgpt-reference-chat-history`(ChatGPT 비교). 받는 링크: 색인된 `turn-off-ai-in-chrome` 'History search' 절 끝 문단(ChatGPT·Claude 메모리 구분 문장 뒤에 Chrome Incognito 창 vs Claude 시크릿 1문장, 링크 3개째), `turn-off-claude-memory` 시크릿 절 끝, `opt-out-of-ai-training` FAQ '임시·시크릿 채팅' 답 |
| 개요 | 첫 문단(답: 유령 아이콘·⇧⌘I, 기록·메모리·학습에 안 남지만 30일 보관 등) → 요약 표(꺼지는 것 vs 남는 것) → `## How to turn on Claude incognito mode` → `## What happens to an incognito chat after you close it?` → `## Does incognito keep chats out of AI training?` → `## What Claude can still see in an incognito chat` → `## What doesn't work in incognito mode` → `## Incognito on Team and Enterprise accounts` → `## Claude incognito vs. a private browser window` → `## Why you don't see the ghost icon` → `## When to use incognito, and when not to` → `## How we checked` → `## FAQ` |
| 이미지 | 대표: 반투명 둥근 유령이 빈 말풍선을 든 장면 + 왼쪽 모래시계 + 오른쪽 빈 서랍 캐비닛, 연한 버터 노랑 배경·자두색·슬레이트 회색, 정면(최근 3장: 연보라 3/4·연분홍 아이소메트릭·하늘색 정면과 색이 겹치지 않음). 본문: 그래픽 3장(꺼지는 것 vs 남는 것 / 닫은 뒤 시간표 / 브라우저 비공개 창 비교) + 캡처 3장(도움말 'What are incognito chats?'와 Use incognito ⇧⌘I 툴팁 / Privacy Center 학습 문서 Incognito·Feedback / 도움말 Team·Enterprise 절) |

## 1차 출처 (사본, 2026-12-08 UTC)

support.claude.com·privacy.claude.com은 Playwright Chromium으로 열림 → `render.cjs`(article 본문, 접힌 단락 펼침)로 저장. 12260368은 12-07 세션 116 사본과 본문이 같음(diff 없음).

| 사본 | 원본 |
| --- | --- |
| `source-incognito-help.txt` | Claude Help Center 12260368 'Use incognito chats' |
| `source-memory-help.txt` | 11817273 'Use Claude's chat search and memory to build on previous context' (시크릿 절·팀 절) |
| `source-one-claude.txt` | 16761823 'Claude Cowork and chat are one Claude' (새 Claude 환경 제한) |
| `source-artifacts.txt` | 17153992 'What are artifacts and how do I use them?' (Ask Claude 베타는 시크릿 불가) |
| `source-connected-apps-files.txt` | 18534325 'Send files to connected apps and save files from them' (시크릿에서 파일 전송 안 됨) |
| `source-move-account.txt` | 9267400 'Move your personal Claude account to a Team or Enterprise organization' (Artifacts 탭의 시크릿 채팅 아티팩트) |
| `source-monthly-recap.txt` | 15672559 'See your monthly recap' (시크릿 제외, 사용 시간은 기록) |
| `source-who-can-view.txt` | 8325621 'I would like to input sensitive data into my chats with Claude. Who can view my conversations?' |
| `source-privacy-training.txt` | Privacy Center 10023580 'Is my data used for model training?' (소비자) |
| `source-privacy-retention.txt` | Privacy Center 10023548 'How long do you store my data?' (소비자) |
| `source-privacy-org-retention.txt` | Privacy Center 7996866 'How long do you store my organization's data?' (업무용) |
| `source-privacy-change-setting.txt` | Privacy Center 12109829 'How do I change my model improvement privacy settings?' |
| `source-compliance-api.txt` | Claude Help Center 13015708 'Access the Compliance API' (incognito-help의 Compliance API 링크) |
| `source-chrome-private-browsing.txt` | Google Chrome Help 95464 'Browse in Incognito mode' (9845881 주소가 이리로 이동) |

## 사실 확인표

| 주장 (본문) | 출처 | 확인 |
| --- | --- | --- |
| 시크릿 채팅 = 기록·메모리에 저장 안 되는 임시 대화, 모든 플랜(Free·Pro·Max·Ultra·Team·Enterprise) | incognito-help 'What are incognito chats?' | 문자열 일치 + 캡처 `claude-help-what-incognito-chats-are.webp` |
| 켜기: 프로젝트 밖 새 채팅, 오른쪽 위 유령 아이콘 클릭 → 검은 테두리·왼쪽 위 'Incognito chat' 표시 → 끝나면 오른쪽 위 x | incognito-help 'How to start an incognito chat' | 일치 |
| 단축키: 도움말 그림의 툴팁 'Use incognito ⇧⌘I' (Shift+Command+I, Mac 표기) | incognito-help 그림 (캡처 2배 판독) | **판독**. 글자는 HTML에 없고 그림에만 있음. Windows 키는 문서에 없음 → 본문에 'Mac 키만 보여 줌, Windows 키는 Anthropic이 적지 않음'으로 씀 |
| 학습에 안 씀, **Model Improvement를 켜 둬도** | privacy-training 'Incognito chats', privacy-retention, who-can-view | 문자열 일치 + 캡처 `claude-privacy-incognito-and-feedback.webp` |
| 시크릿은 Help improve 스위치를 바꾸지 않음(스위치 위치 Settings > Privacy > Help Improve our AI models) | privacy-change-setting 단계 | 일치. '시크릿이 스위치를 바꾸지 않는다'는 해석(문서가 '켜져 있어도 학습 안 함'이라고 하므로 스위치와 무관) |
| 보관: 기본 30일, Enterprise 맞춤 보관 설정이면 더 길게 | incognito-help 첫 목록 | 일치 |
| 과거 채팅 검색에 안 잡힘, 기존 메모리 안 씀, 새 메모리 항목에 안 들어감 | incognito-help | 일치 |
| 월간 요약은 시크릿을 빼지만 사용 시간(Time spent)에는 시크릿 시간 포함, 내용이 아니라 시간만 | incognito-help, monthly-recap 'leave out some conversations … Incognito chats' | 일치 |
| 프로필 정보(custom styles, personal preferences 등)는 시크릿에서도 읽음 | incognito-help FAQ | 일치 |
| 일반 채팅으로 바꾸거나 기록에 저장 불가, 닫으면 다시 못 엶 | incognito-help FAQ | 일치 |
| 프로젝트 안에서는 유령 아이콘 없음 → 프로젝트에서는 + 메뉴 Memory 끄기 | incognito-help FAQ | 일치 |
| 새 Claude 환경에서는 시크릿에서 파일 생성·코드 실행 불가 | incognito-help Note, one-claude 'Incognito chats still work, but Claude can't create files or run code in them.' | 일치 |
| 연결 앱 파일 전송은 시크릿에서 안 됨 | connected-apps-files 'File transfers don't work in: Incognito chats' | 일치 |
| 아티팩트 안 'Ask Claude'(베타)는 시크릿에서 안 됨 | artifacts 'It isn't available in incognito chats' | 일치 |
| + 메뉴 Memory 옵션은 시크릿에 없음 | memory-help Note "It doesn't appear in incognito chats either." | 일치 |
| Artifacts 탭에 '시크릿 채팅으로 만든 아티팩트'가 있음 (계정 이동 때 함께 옮겨짐) | move-account 'Artifacts in your Artifacts tab, including artifacts created using incognito chats' | 일치. 본문은 '계정 이동 문서가 Artifacts 탭 항목으로 적는다'고 출처를 밝히고, 채팅이 닫혀도 아티팩트가 남는다는 뜻으로 읽음(해석) |
| 안전 시스템이 사용 정책 위반으로 플래그하면 입출력 최대 2년·분류 점수 최대 7년 보관 | privacy-retention 'Usage Policy Violations', privacy-org-retention | 일치. 소비자 문서는 시크릿 예외를 따로 적지 않음, 업무용 문서는 'Incognito chats are automatically deleted within 30 days unless flagged as a Usage Policy violation' → 본문은 두 문장을 그대로 나란히 씀 |
| 플래그된 대화는 학습을 꺼도 안전 모델 개선 등에 쓰일 수 있음 | privacy-training(안전 검토로 플래그된 경우 사용), who-can-view Note, privacy-change-setting 'Please note' | 일치. 문서가 시크릿을 이 예외에서 빼지 않는다는 것은 '적지 않음'으로만 씀 |
| 피드백(엄지 위·아래): 관련 대화 전체(콘텐츠·custom styles·conversation preferences)를 최대 5년 저장, 사용자 ID와 분리, 학습에 쓸 수 있음 | privacy-training 'Feedback', privacy-retention 'Feedback Data' | 일치. **시크릿에서 피드백 버튼이 어떻게 다뤄지는지는 문서에 없음** → 본문은 '문서가 시크릿을 따로 다루지 않으니 지우고 싶은 채팅은 평가하지 말라'로(해석·권장) |
| 법적 요구·분쟁·정책 위반 대응으로 더 보관할 수 있음 | privacy-retention 'In all cases…' | 일치 |
| 학습 사용 시 보호: 사용자 ID 분리, 소수 인원 접근 (학습에 쓰이는 채팅 설명, 시크릿은 해당 없음) | who-can-view | 배경. 본문에서는 쓰지 않음 |
| Team·Enterprise: 조직 데이터 내보내기(소유자)에 포함, 30일 안전 보관 또는 조직 보관 정책대로 더 길게, Enterprise Compliance API에 포함 | incognito-help 'Important information for Team and Enterprise plans', memory-help 팀 절(at least 30 days) | 일치 + 캡처 `claude-help-incognito-team-enterprise.webp` |
| Compliance API = 조직이 활동 기록·채팅 데이터·파일을 자체 도구로 가져가 감시·감사·규정 준수에 씀, Enterprise | compliance-api 첫 문단 | 일치 (본문 'pull chat data into its own monitoring and audit tools') |
| 일반 채팅: 학습 허용 시 비식별 형태로 최대 5년, 기록에서 지우면 이후 학습에 안 씀 | privacy-retention 'If You Allow Us…' | 일치 (FAQ '바로 지운 일반 채팅과 같나') |
| 업무용: 시크릿은 30일 안에 자동 삭제(플래그 예외) | privacy-org-retention | 일치 |
| 기록에서 지운 일반 채팅도 백엔드에서 30일 안 삭제 | privacy-retention 'Controlling Your Chats' | 일치 (일반 채팅과 비교할 때만) |
| 시크릿 채팅을 닫으면 다시 메모리가 켜진 일반 채팅으로 (Close your current incognito chat when you're ready for Claude to start remembering) | memory-help 시크릿 절 | 일치 |
| Chrome Incognito: 기기에 남는 정보를 줄임, 웹사이트에 자동 로그인 안 함, 세션이 끝나면 사이트 데이터·방문 기록 안 남김, 북마크·다운로드는 남음, 방문한 웹사이트·네트워크 관리자(학교·회사·ISP)는 활동을 볼 수 있음 | chrome-private-browsing | 문자열 일치 |
| '비공개 창에서 Claude에 로그인하면 그 채팅은 계정 기록에 저장됨' | chrome-private-browsing('doesn't make you invisible', 웹사이트 수집은 바뀌지 않음) + incognito-help(기록 저장은 Claude 계정 쪽 기능) | 해석: 두 문서를 합친 결론. 직접 로그인해 보지 않음 → 본문에 'Chrome says websites still see what you do'를 근거로 씀 |
| 모바일 앱에서 유령 아이콘 위치 | incognito-help는 플랫폼을 나누지 않고 'upper right corner of your screen' | **확인 못 함** → 본문은 '도움말이 플랫폼을 나누지 않음, 앱에 안 보이면 브라우저 claude.ai'로 씀 |

## 실행하지 못한 것

- Claude 계정이 없어 시크릿 채팅·툴팁·피드백 버튼을 직접 보지 못함 → 본문 첫머리와 How we checked에 밝힘
- 단축키는 도움말 그림의 툴팁으로만 확인(⇧⌘I). Windows 키·모바일 앱 화면은 문서에 없음
- `trends_compare.py`는 Trends 429로 실패(2026-12-09 02:2x KST) → 후보 비교는 자동완성 출처 수로, 주 검색어 값은 `keyword_trends.py`로
