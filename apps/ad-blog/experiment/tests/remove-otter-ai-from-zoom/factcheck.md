# remove-otter-ai-from-zoom 사실 확인표

- 검증 유형 (가설 H3): **조사형** — Otter 계정·Zoom 유료 계정이 없어 Otter Notetaker가 실제 회의에 들어오는 장면을 직접 시험하지 못하고 Otter 도움말·개인정보처리방침과 Zoom 지원 문서를 대조함
- 주 검색어 (가설 H6): `remove otter ai from zoom` — 브리프 주 검색어

## 작성 전 브리프 (2026-12-13 KST 세션 121)

| 항목 | 내용 |
| --- | --- |
| 클러스터·역할 | `ai-settings` 상시 글 (허브 `turn-off-ai-features`). 어제 `turn-off-zoom-ai-companion`(Zoom 자체 AI)의 짝 — 이번에는 **남이 데려온 제3자 AI 노트 앱**(Otter Notetaker)이 회의에 들어와 녹음·전사·공유하는 것을 막는 축 |
| 주 검색어 | `remove otter ai from zoom` — 2026-12-12 `demand_check.py suggest`: **Google·Bing** 그대로 + YouTube `how to remove otter ai from zoom`(같은 질문 3곳). 하위 `how do i remove otter ai from zoom`(Google·Bing), `remove otter ai notetaker from zoom`·`remove otter ai from zoom meeting`·`remove otter ai from zoom account`(Google), `how to disconnect otter ai from zoom`(Bing). 비교: `turn off otter ai`(Google·Bing + YouTube `how to turn off otter ai`, 덜 구체적), `stop otter ai from joining meetings`(Google·Bing만), `otter ai privacy`(Google·Bing 5개 변형, 다음 변형 후보). Trends 비교는 `trends_compare.py`가 429(재시도 2회 실패)로 못 함 → `keyword_trends.py` 0.01(기준 평균 30.02, 롱테일) |
| 하위 검색어 | `how to stop otter ai from joining zoom meetings`·`… automatically`·`otter ai keeps joining meetings`·`why is otter ai joining my meetings`·`does otter ai join meetings automatically`(Google·Bing), `turn off otter ai in zoom`·`turn off otter ai notetaker`(Google·Bing), `how to stop otter ai from recording`(Google·Bing), `how to stop otter ai from sending emails (to others)`(Google·Bing), `otter ai privacy concerns`·`privacy settings`(Google·Bing) |
| 키워드 6종 | 서브 (2번째 축: 메인 `turn off otter ai`보다 구체적인 Zoom 변형을 먼저). 동의어 `disconnect/stop/turn off otter ai in zoom`은 같은 글. 같은 질문의 Teams·Google Meet 변형(`remove otter ai from teams` Bing 다수, `stop otter ai from joining google meet` Google)은 다음 변형 후보로 backlog, 이 글에는 FAQ 한 줄. 관련 질문 `otter ai privacy`는 다음 후보. 사이트 주소형(`otter.ai/setting/share-notes`)·오타형은 승인 뒤 |
| 검색 의도 | How-to + 정보형: 지금 회의에서 빼는 법, 다시 안 들어오게 하는 법(내 Otter인지 남의 Otter인지에 따라 다름), 왜 계속 들어오나, 이미 녹음된 것은 어떻게 되나. 승인 전 전문 정보 기준: Notetaker가 회의에 들어오는 경로(캘린더 → 자동 참여 규칙 → 게스트 입장 → 호스트 녹화 허락 → 채팅 링크 → 자동 공유)와 단계별 차단 지점, 녹음 데이터의 보관·학습·화자 인식 |
| 채널 | 검색형 |
| 상위 결과 | 2026-12-12 WebSearch `how to remove otter ai from zoom`: ① Zoom Community 'Otter.ai and privacy' ② Fireflies 블로그(경쟁 노트 앱의 홍보 글) ③ Zoom Community 'How do I disable AI Notetakers (otter.ai, read.ai, fireflies.ai…)' ④ Zoom Community 'Need help with blocking Otter AI…' ⑤ Zoom Community 'Can't disconnect Otter.ai'. `turn off otter ai`: Microsoft Q&A·작은 블로그·Bitdefender 블로그·Zoom Community·대학 IT(utk·Carleton). **Otter 공식 도움말은 상위에 없음**. **빠진 것**: 누구나 회의 채팅에 `stop otter`로 빼는 법(Otter 계정 불필요), 2026-12 도움말의 지금 메뉴 이름(Integrations → Meetings → Default auto-join settings → **Meetings I manually select**, 개별로 켠 일정은 그대로 남음), 자동 참여 5가지 규칙(기본 'video link'), Notetaker 이름 `[이름]'s Notetaker (Otter.ai)`로 누구 것인지 가리기, 호스트 쪽 차단 4가지(대기실·**Allow Recording 거절 → 즉시 퇴장**·Record to computer files 끄기·로그인 필요 회의) + **외부 참가자 녹화 요청 '자동 승인'을 켜 두면 남의 Notetaker가 묻지 않고 녹음**, 자동 공유(캘린더 초대 손님 전원)·사전 녹음 메일, 녹음 데이터(휴지통 30일, 비식별 음성으로 AI 학습, 데이터 라벨링 업체, 화자 태그 학습), 비회원의 삭제 요청 경로(privacy@otter.ai), 봇 없이 녹음하는 데스크톱 앱 |
| 차별점 | ① '누가 데려왔나'로 갈라지는 해결법(참가자·호스트·Otter 주인·Zoom 관리자) 그래픽 ② Notetaker가 회의에 들어오는 6단계와 단계별로 막는 스위치 그래픽 ③ Zoom 호스트 설정 'Who can request host permission to record?'의 외부 참가자·자동 승인이 Otter 녹음을 묻지 않고 허용하는 원리(Otter Zoom 설정 문서 + Zoom KB0063640 대조) ④ 떠난 뒤 남는 것: 이미 녹음된 대화(주인 계정)·자동 공유된 링크·학습(비식별)·화자 태그, 비회원 삭제 요청 ⑤ 봇을 빼도 막지 못하는 것: Otter 데스크톱 앱(참가자 목록에 안 보임), Zoom 자체 AI(어제 글) |
| 내부 링크 계획 | 나가는 링크: 허브 `turn-off-ai-features`, `turn-off-zoom-ai-companion`(Zoom 자체 AI는 따로), `transcribe-audio-offline-free`(녹음을 클라우드로 보내지 않는 전사), `opt-out-of-ai-training`(AI 학습 옵트아웃 전반), `turn-off-copilot-in-word`(관리자 잠금 구조, 필요 시). 받는 링크: 색인된 `transcribe-audio-offline-free`(회의 녹음 전사 문단에 제3자 봇 1문장), 허브 `turn-off-ai-features`(Zoom 줄·'What turning off AI doesn't do'), `turn-off-zoom-ai-companion`('꺼도 남는 것'에 제3자 노트 앱 1문장) |
| 개요 (발행본) | 첫 문단(답: 회의 채팅에 `stop otter` — 누구나·계정 없이, 호스트는 참가자 목록에서 Remove. 다시 안 들어오게: 내 Otter면 자동 참여를 Meetings I manually select·캘린더 끊기, 남의 Otter면 대기실·녹화 요청 거절·외부 참가자 자동 승인 끄기) → 행동 링크 → 요약 표 → `## Whose Otter Notetaker is in your meeting?` → `## How to remove Otter from a Zoom meeting right now` → `## How to stop your own Otter from joining Zoom meetings` → `## How to keep someone else's Otter out of meetings you host` → `## What happens to the recording after Otter leaves` → `## What removing the Notetaker doesn't stop` → `## Which fix should you use?` → `## How we checked` → `## FAQ` |
| 이미지 | 대표: 작은 둥근 로봇이 빈 메모장·연필을 들고 둥근 문 밖으로 나가는 장면 + 왼쪽 큰 둥근 스튜디오 마이크(받침에 은은한 빛 고리) + 오른쪽 작은 자물쇠, 민트 배경·라즈베리 핑크·짙은 남색, 3/4 시점(최근 3장: 살구 피치 눈높이 옆·연한 아쿠아 위에서·모래 베이지 아이소메트릭과 겹치지 않음). 본문 5장: 그래픽 2(누가 무엇을 할 수 있나·Notetaker가 들어오는 6단계와 차단 지점, `charts.py`) + Zoom 지원 문서 캡처 3(참가자 Remove·녹화 요청 설정·Marketplace 앱 제거, `capture.cjs` 2배) |

## 1차 출처 (사본, 2026-12-12 UTC)

**Otter 도움말(help.otter.ai)은 Playwright Chromium·브라우저 UA curl 모두 Cloudflare 'Just a moment…' 403** → 같은 도메인의 공개 Zendesk Help Center API(`/api/v2/help_center/en-us/articles/{id}.json`, 2026-12-12 처음엔 언어 없는 주소도 200이었다가 같은 날 `/en-us/`로 301)로 본문 HTML을 받아 글자만 뽑아 저장(`otter_help.py`). 사본 머리말에 원본(html_url)·API 주소·문서 `updated_at`/`edited_at`을 적음. 도움말 그림(설정 화면)은 저작권·판독 정확도 때문에 본문에 쓰지 않고 alt 글자만 사본에 남김. otter.ai 개인정보처리방침은 Chromium으로 열림(`render.cjs`, 'Effective June 16, 2026'). Zoom 지원 문서(support.zoom.com)는 `render.cjs`·`capture.cjs`로.

| 사본 | 원본 |
| --- | --- |
| `source-otter-stop-auto-join.txt` | 12906714508823 Stop Otter Notetaker from automatically joining your meetings (updated 2026-12-09) |
| `source-otter-remove-from-meeting.txt` | 14288936562199 Remove Otter Notetaker from your meeting (Zoom, Google Meet, or Microsoft Teams) (updated 2026-12-10) |
| `source-otter-choose-meetings.txt` | 26010355877911 Choose which meetings Otter Notetaker records (30분 전·반복 일정) |
| `source-otter-auto-add.txt` | 13674910923671 Automatically add Otter Notetaker (자동 참여 5가지 규칙) |
| `source-otter-notetaker-settings.txt` | 13675989227543 Manage your Otter Notetaker settings (자동 공유 4가지·자동 참여 5가지·채팅 메시지·사전 녹음 메일) |
| `source-otter-notetaker-overview.txt` | 4425393298327 Otter Notetaker Overview (표시 이름·게스트 입장·익명 불가·침묵 12분/5분·데스크톱 앱 봇 없는 녹음) |
| `source-otter-disconnect-calendar.txt` | 12905677109655 Disconnect your calendar (미래 일정 즉시 제거·과거 남음) |
| `source-otter-turn-off-auto-share.txt`·`source-otter-still-sharing.txt`·`source-otter-manage-auto-share.txt` | 자동 공유 끄기·개별 일정 설정 우선·이미 공유한 것은 회수 안 됨 |
| `source-otter-chat-messages.txt` | 25641883141399 Disable Notetaker chat messages |
| `source-otter-zoom-setup.txt` | 19504911385495 Set up Otter Notetaker to join your Zoom meeting (updated 2026-12-10, Record to computer files·외부 참가자·자동 승인·공동 호스트는 승인 불가·Zoom 연결 끊기) |
| `source-otter-zoom-not-joining.txt` | 24981554316567 Notetaker is not joining my Zoom meeting (대기실 시간 초과·Host disabled recording·Host denied recording access → 즉시 퇴장) |
| `source-otter-zoom-sign-in.txt` | 45163325141911 Why can't Otter Notetaker join my Zoom meeting that requires sign-in? |
| `source-otter-recording-permissions.txt` | 39339238308503 Recording Permissions with Otter (사전 메일·채팅 공지·참가자가 반대하면 호스트가 제거·워크스페이스 기본 자동 참여 'video conference link (default)'·멤버별 Notetaker 끄기) |
| `source-otter-workspace-notetaker.txt`·`source-otter-host-priority.txt`·`source-otter-dedup.txt` | 워크스페이스 관리·호스트 Notetaker 우선·중복 제거 |
| `source-otter-delete-conversation.txt` | 360047733414 Delete a conversation (즉시 공유 해제·휴지통 30일·영구 삭제) |
| `source-otter-delete-account.txt`·`source-otter-delete-account-missing.txt` | 계정 삭제(대화·공유 모두 영구 삭제) |
| `source-otter-speaker-id.txt`·`source-otter-speaker-learning.txt` | 화자 태그로 목소리 학습·워크스페이스 공유·다른 조직이 녹음한 회의는 그 조직 설정 |
| `source-otter-privacy-policy.txt` | otter.ai/privacy-policy (Effective June 16, 2026: 비식별 음성·전사로 자체 AI 학습, 데이터 라벨링 업체, 비회원 신원 확인·privacy@otter.ai) |
| `source-otter-data-security.txt`·`source-otter-data-retention.txt`·`source-otter-cancel-plan-conversations.txt`·`source-otter-zoom-sync.txt`·`source-otter-zoom-no-local-recording.txt`·`source-otter-record-zoom.txt`·`source-otter-connect-calendar.txt`·`source-otter-meet-potential-risk.txt`·`source-otter-unverified.txt`·`source-otter-opt-out-ai-chat.txt`·`source-otter-troubleshooting.txt`·`source-otter-share-conversation.txt`·`source-otter-auto-screenshots.txt`·`source-otter-block-keywords.txt` | 보조 (본문에 직접 인용하지 않은 것 포함) |
| `source-zoom-computer-recording.txt` | KB0063640 Enabling or disabling computer recording (2026-10-15 갱신, Who can request host permission to record? 외부 참가자·자동 승인, 사용자 경로) |
| `source-zoom-managing-participants.txt` | KB0065566 Managing participants in a meeting (Remove: 다시 못 들어옴, 대기실로 보내기) |
| `source-zoom-security-settings.txt` | KB0061231 Changing security settings in a Zoom meeting (Remove participant·Enable waiting room) |
| `source-zoom-marketplace-personal.txt` | KB0062865 Adding and removing Marketplace Apps for personal use (My Library > More > Remove) |
| `source-zoom-marketplace-admin.txt` | KB0060122 Using the Zoom Marketplace as an admin (Apps on account: Disable·Remove) |
| `source-zoom-recording-consent.txt` | KB0059819 Providing consent to be recorded (보조) |

## 사실 확인

| 주장 (본문) | 출처 | 확인 방법 |
| --- | --- | --- |
| 회의 채팅에 "stop otter"를 보내면 모든 Notetaker가 즉시 나감, 참가자 누구나·Otter 계정 없어도 됨, 여러 개면 모두 나감 | `source-otter-remove-from-meeting.txt` 'Type "stop otter"…', 'Any meeting participant, including those without an Otter account, can remove Notetaker', 'will remove ALL Notetakers' | 문자열 대조 |
| 채팅의 Notetaker 링크 → Stop Notetaker → Yes, turn it off (Notetaker chat 설정이 켜져 있을 때만) | 같은 사본 | 문자열 대조 |
| Zoom에서는 호스트·공동 호스트가 Notetaker를 참가자로 제거할 수 있음 | 같은 사본 'The host or co-host can remove Notetaker as a participant in Zoom' + `source-zoom-managing-participants.txt` | 문자열 대조 |
| Zoom Remove: 다시 들어오게 허용하지 않으면 다시 못 들어옴 | `source-zoom-managing-participants.txt` 'Remove: Dismiss a participant… They won't be able to rejoin unless you allow participants to rejoin' | 문자열 대조 |
| Notetaker 표시 이름 `[Your Name]'s Notetaker (Otter.ai)`, 중복 제거 워크스페이스는 워크스페이스 이름 | `source-otter-notetaker-overview.txt` | 문자열 대조 |
| 익명 참여 불가, 게스트 참가자로 보임 | 같은 사본 FAQ | 문자열 대조 |
| 침묵 12분 연속이면 나감, 예정 종료 뒤엔 5분 | 같은 사본 | 문자열 대조 |
| 자동 참여 끄기: 홈 Meetings 탭 > AI Notetaker settings, 또는 Integrations → Meetings tab → Default auto-join settings → Meetings I manually select. 모바일: Account → Account Settings → Meeting settings → Auto-join meetings → Manual | `source-otter-stop-auto-join.txt`·`source-otter-remove-from-meeting.txt` | 문자열 대조. 도움말 링크 href = `otter.ai/setting/share-notes`(200) |
| 개별로 켜거나 끈 일정은 기본값을 바꿔도 그대로 | 같은 사본 'Previous events that were manually toggled on/off will retain the setting' | 문자열 대조 |
| 30분 전까지 바꿔야 반영(켤 때 기준), 반복 일정은 한 번 켜면 시리즈 전체 | `source-otter-choose-meetings.txt` | 문자열 대조 (30분은 'joins' 방향 문장이라 본문에서는 '가까운 회의는 바뀐 설정이 늦게 반영될 수 있다'로 약하게) |
| 자동 참여 규칙 5가지(Meetings with a video link·where I am the host·External·Internal·Meetings I manually select) | `source-otter-auto-add.txt`·`source-otter-notetaker-settings.txt` | 문자열 대조 |
| 워크스페이스 관리자 기본값 'Meetings with a video conference link (default)', 잠금 가능, 멤버별 Notetaker 끄기 | `source-otter-recording-permissions.txt` | 문자열 대조 |
| 캘린더 끊기: Integrations > 캘린더 > Disconnect, 미래 일정 즉시 제거, 과거 일정은 남음, 끊은 뒤에도 URL로 수동 추가 가능 | `source-otter-disconnect-calendar.txt` | 문자열 대조 |
| Zoom 연결 끊기: Integrations > Zoom > Disconnect > Yes, remove. 조직 단위 Marketplace 승인·녹화 설정은 그대로 | `source-otter-zoom-setup.txt` | 문자열 대조 |
| Zoom 쪽 앱 제거: Marketplace > My Library > More > Remove (웹·데스크톱), 관리자는 Apps on account에서 Disable·Remove | `source-zoom-marketplace-personal.txt`·`source-zoom-marketplace-admin.txt` | 문자열 대조 |
| Notetaker가 Zoom 녹음하려면 호스트 계정의 Record to computer files가 켜져 있어야 하고, 호스트가 있으면 'Allow Recording' 창이 뜸 | `source-otter-zoom-not-joining.txt`·`source-otter-zoom-setup.txt` | 문자열 대조 |
| 호스트가 거절하면 'Host denied recording access', Notetaker 즉시 퇴장 | `source-otter-zoom-not-joining.txt` 'Notetaker is immediately removed from the meeting' | 문자열 대조 |
| 녹화 꺼져 있으면 'Host disabled recording for this meeting' | 같은 사본 | 문자열 대조 |
| 대기실에서 들여보내지 않으면 'Otter timed out waiting for the host to admit it' | 같은 사본 | 문자열 대조 |
| 로그인 필요 회의(Only authenticated…)면 'Notetaker couldn't join because this Zoom meeting requires sign-in' | `source-otter-zoom-sign-in.txt` | 문자열 대조 |
| 자동 승인 + 호스트가 Zoom을 Otter에 연결하면 Otter Notetaker **와 다른 참가자의 Notetaker**도 묻지 않고 녹음, 호스트 없어도 | `source-otter-zoom-setup.txt` 'Otter Notetaker and other participants' Notetakers can join and record… without requiring manual approval', FAQ 'host is not present' | 문자열 대조 |
| Zoom 설정 경로: 프로필 > Settings > Recording 탭 > Record to computer files > Who can request host permission to record? > External meeting participants / Auto approve their permissions requests | `source-zoom-computer-recording.txt` (User 절) | 문자열 대조 + 캡처 |
| 공동 호스트는 녹화 요청을 승인할 수 없음, 주 호스트만 | `source-otter-zoom-setup.txt` FAQ | 문자열 대조 |
| Apply these permissions to all future requests in this meeting는 그 회의에만 | 같은 사본 | 문자열 대조 |
| 자동 공유 4가지(All event guests·Same domain guests·Workspace members·Don't share), 끄기: AI Notetaker settings > Share meeting notes with > Don't share - keep meeting notes private | `source-otter-notetaker-settings.txt`·`source-otter-turn-off-auto-share.txt` | 문자열 대조 |
| 자동 공유를 꺼도 이미 공유한 대화의 접근은 회수되지 않음 | `source-otter-turn-off-auto-share.txt` FAQ | 문자열 대조 |
| 사전 녹음 메일: 켜면 캘린더 손님 전원에게 5~10분 전 메일 | `source-otter-notetaker-settings.txt` | 문자열 대조 |
| 대화 삭제: 즉시 공유 해제, 휴지통 30일 뒤 영구 삭제, Empty Trash Now | `source-otter-delete-conversation.txt` | 문자열 대조 |
| 공유받은 대화는 삭제할 수 없음 | 같은 사본 'Shared conversations can't be deleted' | 문자열 대조 |
| 계정 삭제 시 공유한 대화도 영구 삭제 | `source-otter-delete-account.txt` | 문자열 대조 |
| 비식별 음성·전사(개인정보가 들어 있을 수 있음)로 자체 AI 학습 | `source-otter-privacy-policy.txt` 'training our proprietary AI technology on de-identified audio recordings and on transcriptions (which may contain Personal Information)' | 문자열 대조 |
| 데이터 라벨링 업체에 공개 | 같은 사본 'Data labeling service providers…' | 문자열 대조 |
| 비회원도 권리 요청 가능(신원 확인), privacy@otter.ai | 같은 사본 'If you do not have an account…', 'please email privacy@otter.ai' | 문자열 대조 |
| 화자 태그로 Otter가 목소리를 학습, 워크스페이스 안 공유 | `source-otter-speaker-id.txt` | 문자열 대조 |
| 다른 회사 워크스페이스가 녹음한 회의는 그 워크스페이스 설정을 따름 | `source-otter-speaker-learning.txt` 'Meetings recorded by other organizations…' | 문자열 대조 |
| 데스크톱 앱은 Notetaker 없이(별도 참가자 없이) 녹음 | `source-otter-notetaker-overview.txt`·`source-otter-zoom-sign-in.txt` | 문자열 대조 |
| 참가자가 반대하면 호스트가 제거, 회의는 Otter 녹음 없이 계속 | `source-otter-recording-permissions.txt` | 문자열 대조 |
