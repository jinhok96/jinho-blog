# opt-out-of-ai-training — 브리프·사실 확인표

- 검증 유형 (가설 H3): **조사형** — 회사 도움말·개인정보 문서 대조, 공식 페이지 캡처 3장. 계정 화면 확인 못 함
- 주 검색어 (가설 H6): `opt out of ai training` — 브리프 주 검색어

slug: `opt-out-of-ai-training` (2026-12-04, 사용자 요청 수동 세션)

## 작성 전 브리프

| 항목 | 내용 |
| --- | --- |
| 클러스터·역할 | `ai-settings` 상시 글 (backlog 18번 'AI 챗봇 학습 데이터 사용 끄기') |
| 주 검색어 | `opt out of ai training` — 2026-12-04 `demand_check.py suggest`: Google·Bing 2곳. 하위 21개가 서비스별로 갈림(google·gmail·linkedin·meta·facebook·instagram·github·substack·twitch). `stop chatgpt from training` 계열: `chatgpt turn off training`(Bing)·`disable chatgpt training`(Google)·`how to opt out of chatgpt training`(Bing). `disable meta ai from training on my data december 16`(Google) |
| 하위 검색어 | opt out of ai training linkedin / meta / google, chatgpt turn off training, disable chatgpt training |
| 승인 전 주제 기준 | 전문 정보 글: 학습·저장·사람 검토·개인화의 차이, 서비스별 스위치가 덮는 범위와 예외 (README 결정사항 ①-1) |
| 독자 | 비개발자, 개인 계정 사용자 |
| 검색 의도 | 내 대화·게시물이 AI 학습에 쓰이지 않게 하는 스위치 위치와 그 범위 (정보·설정) |
| 채널 | Google·Bing 검색 (Microsoft·LinkedIn 주제라 Bing 비중 기대) |
| 상위 결과 | 서비스별 단계 나열 위주. 학습·저장·사람 검토·개인화 구분과 '끈 뒤에도 남는 사용'(피드백·안전)을 한 표로 정리한 글은 드묾 |
| 차별점 | 서비스별 '끈 뒤에도 학습에 쓰이는 것' 칸, 새 Copilot 앱에 학습 스위치가 없다는 문서 확인, Meta 12-16 변경을 학습과 개인화로 구분 |
| 내부 링크 계획 | → `turn-off-gemini-apps-activity`·`turn-off-meta-ai-instagram`·`turn-off-copilot-in-edge`·허브 `turn-off-ai-features`. 역링크: 허브·Gemini 글 |
| 개요 | 요약 답 → 표 → 학습이 덮는 범위 → ChatGPT → Gemini → Claude → Copilot → LinkedIn → Meta → 회사·학교 계정 → FAQ |
| 이미지 | 공식 도움말 캡처 4장 (ChatGPT Data controls·Claude 설정 단계·Copilot 새 앱 제어 목록·LinkedIn 설정 설명), 대표 이미지 없음(`--no-hero`) |
| 직접 실행 | 계정 없음 → 메뉴 이름은 회사 문서 기준이라고 본문에 밝힘. 캡처는 공식 도움말 페이지 3장(agent-browser, 2026-12-04). OpenAI 도움말은 헤드리스 브라우저에 Cloudflare 봇 확인이 떠서(우회하지 않음) 사용자가 직접 받은 전체 페이지 캡처(Desktop PNG 3818×12966)에서 'Web (signed in)'·Data controls 그림 부분을 잘라 씀 — 캡처 4장 |
| 공개 시각 | `createdAt` 2026-12-04T10:46:00Z (19:46 KST, 임의 시각) |

## 1차 출처 (사본 `source-*.txt`, curl 2026-12-04)

| 사실 | 출처 |
| --- | --- |
| ChatGPT: Settings > Data controls > Improve the model for everyone, 개인 Free·Plus·Pro 기본 켜짐, 로그아웃 사용은 브라우저에 저장, Codex 포함, 음성 모드 별도 제어, 임시 채팅 학습 안 함·최대 30일 보관, Business·Enterprise·Edu 기본 학습 안 함 | `openai-data-controls-faq` (Updated: 2 days ago) |
| ChatGPT: Privacy Portal 'Do not train on my content'으로도 충분, 피드백(엄지) 시 대화 전체 학습 가능, API 기본 학습 안 함 | `openai-improve-model` |
| Claude: Settings > Privacy > Help improve our AI models (컴퓨터·모바일 4단계), 꺼도 이미 시작된 학습에는 포함, 안전 분류기에 걸린 대화는 안전 모델에 사용 | `anthropic-change-setting` (2026-08-03) |
| Claude: 안전 검토 대화·피드백(최대 5년 보관, 학습 가능)·Incognito 학습 안 함, 커넥터 원본 제외 | `anthropic-training` (2026-03-16) |
| Claude: 2025 약관 변경으로 가입 시·팝업에서 선택, 켜면 5년·끄면 30일 보관, Claude Code 포함, Claude for Work·Education·API 제외 | `anthropic-consumer-terms` |
| Copilot 새 앱(2026-08-18): 개인정보 제어 5개(Memory·Shared experiences·Chat history·Web search·Personalized advertising), 학습 스위치 없음. Settings > Personalization의 Saved memories·Allow ads personalization | `copilot-new-privacy-controls` |
| Copilot 옛 앱 FAQ: 이 문서는 옛 앱에만 적용, 12-31까지 새 앱 로그인해야 대화 보존, 학습 제외 대상(로그아웃·18세 미만·Entra·M365 Personal/Family 앱·6개국) | `copilot-privacy-faq` |
| Microsoft 개인정보처리방침(November 2026): Copilot "uses prompts and related data to provide and improve services, including relevant advertising" | `ms-privacy-statement` |
| LinkedIn: Data for Generative AI Improvement 기본 켜짐, 계열사 포함, 콘텐츠 생성 모델만, 피드백·비생성 모델은 Objection form, 이미 한 학습 영향 없음 | `linkedin-setting-help` (a6278444) |
| LinkedIn: 학습 데이터 범주(프로필·게시물·댓글·이력서·AI 입력), 제외(메시지·비밀번호·결제·급여) | `linkedin-genai` (a5538339) |
| Meta: 2025-12-16부터 Meta AI 상호작용으로 콘텐츠·광고 개인화, 대부분 지역 | `meta-recommendations-ai` (about.fb.com 2025-10) |
| Meta 개인정보 페이지 문장(비공개 메시지는 AI와 공유하지 않으면 학습 안 함) | 기존 글 `turn-off-meta-ai-instagram`의 확인값. 2026-12-04 facebook.com/privacy/genai는 본문이 클라이언트 렌더링이라 curl·WebFetch로 본문 확인 불가 |
| Gemini: Settings > History, Chat content including text & attachments 체크 해제, 약 2개월 보관, 검토된 대화 최대 3년 | 기존 글 `turn-off-gemini-apps-activity` (2026-11-21 Google 문서 13개 재확인) |

## 정정 (2026-12-11 세션 119)

- FAQ "Does Microsoft Copilot train on my chats?"의 "help pages … don't say either way"는 틀림: 새 앱 활동 기록 문서(Microsoft Copilot for individuals: your activity history)에 "Prompts, responses, and your file contents when using the Microsoft Copilot app aren't used to train foundation models." → 문장 정정 (사본 `tests/microsoft-copilot-memory/source-individuals-activity-history.txt`, 2026-12-10 UTC). 학습 스위치가 없다는 본문·표는 그대로 맞음. 한 문장 정정이라 `updatedAt` 그대로
