# whatsapp-private-processing 사실 확인표

- 검증 유형 (가설 H3): **조사형** — WhatsApp 앱 설치·계정 로그인 없이 WhatsApp Help Center 문서와 Meta 기술 백서 V4, Trail of Bits 감사 보고서를 대조함
- 주 검색어 (가설 H6): `whatsapp private processing` — 브리프 주 검색어

## 작성 전 브리프 (2026-12-18 KST 세션 126)

| 항목 | 내용 |
| --- | --- |
| 클러스터·역할 | `ai-settings` 상시 글 (허브 `turn-off-ai-features`). WhatsApp 2번째 글. `turn-off-meta-ai-whatsapp`(12-16)은 '끄는 법'(설정·명령) 글이고 Private Processing은 설정 1절·보고서 1문단뿐 → 이 글은 **방식 설명**(무엇을 어떻게 보호하나, 무엇이 밖으로 나가나, 외부 감사가 무엇을 찾았나)으로 의도를 나눔. 끄는 단계는 그 글로 링크 |
| 주 검색어 | `whatsapp private processing` — 2026-12-17 `demand_check.py suggest`: **Google·Bing·YouTube 3곳** 그대로(2026-12-15 세션 124 조사와 같음). `trends_compare.py`는 429 3회로 실패(이번 세션), `keyword_trends.py` 0.0(기준 평균 28.62) → 롱테일, 근거는 자동완성 3곳 |
| 하위 검색어 | `whatsapp ai private processing`·`whatsapp private processing ai features`·`… not available`·`… not showing`·`… not working`·`… report`·`… whitepaper`·`… reddit`(Google), `whatsapp private processing feature`(YouTube) |
| 키워드 6종 | 메인(이 글). 서브 `… report`·`… whitepaper`·`… ai features`는 이 글의 절, `… not available`·`… not showing`은 FAQ 1개로 묶음. 관련 질문 '안전한가'·'Meta가 읽나'는 소제목. 동의어 `whatsapp ai private processing`(Google)도 같은 의도. 오타·사이트 주소형은 승인 뒤. 미래형 없음 |
| 검색 의도 | 정보형(Explainer): 무엇인가, 어떻게 동작하나, 정말 Meta가 못 읽나, 어떤 기능이 쓰나, 보고서·백서, 안 보일 때. AdSense 승인 전 '전문 정보' 기준(데이터를 어떻게 다루는지·방식 간 차이)에 맞음 |
| 채널 | 검색형 |
| 상위 결과 | 2026-12-17 WebSearch `whatsapp private processing`: Meta 엔지니어링 블로그(2025-04-29)·Meta 기술 백서 PDF·Bitdefender 블로그·The Hacker News·Yahoo·Business Today·Beebom(비판)·WABetaInfo·India TV — **2025-04~05 출시 소식이 대부분**, 공통은 'TEE·OHTTP·Apple Private Cloud Compute와 비슷'. 빈틈: 2026-12 백서 V4의 **웹 검색 질의는 TEE 밖으로 평문 전송**(기본 켜짐), 보고서에 담기는 항목, Trail of Bits 감사(2026-04-07 공개) 결과 — 28건·높음 8건 중 2건 부분 해결·일반인 재현 어려움, Incognito chat·side chat·그룹·홀로그램으로 넓어진 기능 범위, 'Meta가 못 읽는다'와 Meta AI 일반 채팅의 차이 |
| 차별점 | ① 백서 V4(2026-12-09) 기준 전 과정 쉬운 말 5단계 + '누가 무엇을 보나' 그림 ② **밖으로 나가는 것**: 웹 검색 질의(평문·100자·5개·계정과 연결 안 함, 기본 켜짐), Meta AI 일반 채팅·@언급과의 차이 ③ Trail of Bits 감사 숫자(28건, 심각도·상태별, 스크립트로 셈)와 남은 한계(물리 공격·재현성·출력 크기) ④ 보고서 필드 표(전화번호 국가 코드·대화 이름·메시지 내용·증명 정보, 잠긴 채팅 제외, 지운 메시지 가림) ⑤ 쓰는 기능 6가지와 켜는 방식(요약·글쓰기는 설정 스위치, Incognito·side chat은 채팅 시작 자체, 그룹은 관리자) ⑥ 백서 위협 모델이 범위 밖으로 둔 것(하드웨어 업체 공모) |
| 내부 링크 계획 | 나가는 링크: 허브 `turn-off-ai-features`, `turn-off-meta-ai-whatsapp`(끄는 단계·Restricted chat), `galaxy-ai-process-data-on-device`(기기 안 처리와 차이), `free-offline-ai-tools`(완전 오프라인), `claude-incognito-mode`(다른 앱 시크릿 채팅 보관 비교). 받는 링크: **색인된 `turn-off-ai-in-chrome`**('Turning off AI in other browsers and on your phone' 절 WhatsApp 문단 끝 1문장 — 문단 링크 1개), `turn-off-meta-ai-whatsapp`(요약·글쓰기 절 Private Processing 문단 1문장), `galaxy-ai-process-data-on-device`(기기 처리 vs 클라우드 문단 1문장) |
| 개요 | 행동 링크(WhatsApp 'About Private Processing'·보고서·설정 문서) → 첫 문단(답: Meta 서버의 봉인된 칸 TEE, 메시지 내용은 Meta가 못 봄, 웹 검색 질의는 밖으로) → 확인 범위 → `## What is WhatsApp Private Processing?` → `## Which WhatsApp features use Private Processing?`(표) → `## How Private Processing works, step by step` → `## Can Meta read messages sent to Private Processing?` → `## What leaves the sealed server: web search` → `## What the independent security audit found` → `## What's in a Private Processing report` → `## Private Processing vs on-device AI and regular Meta AI chats` → `## Should you turn on Private Processing features?` → `## How we checked` → `## FAQ`(안 보일 때 / Apple Private Cloud Compute와 같나 / 끄는 법) |
| 이미지 | 대표: 왼쪽에 빈 화면 휴대폰, 자물쇠 달린 빈 말풍선이 짧은 유리관을 지나 오른쪽 봉인된 유리 상자로, 상자 안 낮은 서버 블록 위 빛나는 구슬, 앞에 작은 열쇠. 따뜻한 피치 배경·딥 틸·차콜 네이비, 아이소메트릭(최근: 민트 측면·버터크림 3/4·파우더 블루 정면과 겹치지 않음). WhatsApp 로고·Meta 고리 없음. 본문 5장: 그래픽 3(요청이 가는 길·누가 무엇을 보나 / 밖으로 나가는 것과 남지 않는 것 / Trail of Bits 감사 28건 심각도·상태, `charts.py`) + 캡처 2(WhatsApp 'About Private Processing' How it works 절, 백서 37쪽 보고서 필드 표) |

## 1차 출처 (사본, 2026-12-17 UTC)

faq.whatsapp.com은 Playwright Chromium `render.cjs`(세션 124 것 복사)로 저장. 문서 번호는 'About Private Processing' 본문 링크(`links-*.tsv`)와 세션 124 사본의 원본 주소에서 찾음. 백서·감사 보고서는 PDF를 받아 `pdftotext`로 추출(백서는 두 단이라 `pdf_columns.sh`로 쪽마다 왼쪽 → 오른쪽 단). PDF 원본은 `raw/`(커밋하지 않음, SHA-256 아래).

| 사본 | 원본 |
| --- | --- |
| `source-wa-about-private-processing.txt` | faq.whatsapp.com/2089630958184255 'About Private Processing' (TEE, 요약·글쓰기·Incognito·홀로그램, 저장 안 함, 기능별 끄기, Restricted chat, 웹 검색, 보고서, 언어 4개) |
| `source-wa-private-processing-setting-android.txt`·`-iphone.txt`·`-web.txt`·`-windows.txt` | faq.whatsapp.com/757041863725594 (기본 꺼짐, Settings > Chats > Private Processing. Web 'only available on certain devices', Windows 'isn't available on this plaform'(원문 오타). Mac 탭은 리디렉트 반복 오류로 저장 못 함) |
| `source-wa-private-processing-report.txt` | faq.whatsapp.com/1633311857350571 'How to download your Private Processing report' (Android 탭, 기본 꺼짐, 15분·3일, ZIP·JSON, 끄면 삭제) |
| `source-wa-message-summaries.txt`·`source-wa-summarize-messages-how.txt` | faq.whatsapp.com/876471037953289 'About message summaries', 9004571389643912 'How to use Meta AI to summarize messages' (Android, `{Number} unread messages`, 약관 Continue) |
| `source-wa-writing-help.txt` | faq.whatsapp.com/9952024574925448 'About writing help' (Rephrase·Professional·Funny·Supportive·Proofread, 초안 암호화 전송) |
| `source-wa-incognito-chat.txt`·`source-wa-side-chat.txt` | faq.whatsapp.com/1657920171834350·1509739667466095 (Incognito chat·Side chat with Meta AI가 Private Processing 사용) |
| `source-wa-groups-meta-ai-member.txt`·`source-wa-restricted-chat.txt`·`source-wa-web-search.txt`·`source-wa-ai-experiences.txt` | faq.whatsapp.com/1504605284095230(Android)·715385484388016(Android)·1462468411932488·1111412106858632 |
| `source-wa-blog-incognito.txt` | blog.whatsapp.com 'Introducing Incognito Chat with Meta AI' (2026-05-13, Private Processing 위, side chat 예고) |
| `source-meta-eng-blog.txt` | engineering.fb.com/2025/04/29/security/whatsapp-private-processing-ai-tools/ (2025-04-29 첫 공개, 원칙·5단계·위협 모델) |
| `source-meta-whitepaper.txt` | ai.meta.com/static-resource/private-processing-technical-whitepaper — 'Private Processing for WhatsApp Overview' PDF 50쪽, **V4 updated on December 9, 2026**(V3 2026-10-20, V2 2026-03-16, V1 2025-06-10). SHA-256 `e32d08ae…7031764` |
| `source-tob-blog.txt` | blog.trailofbits.com/2026/04/07/…auditing-whatsapps-private-inference/ (2026-04-07 공개, 28건·높음 8건, 16 해결·4 부분·8 미해결) |
| `source-tob-audit.txt` | github.com/trailofbits/publications/…/2025-08-meta-whatsapp-privateprocessing-securityreview.pdf (raw.githubusercontent.com로 받음, 119쪽, 'Comprehensive Report with Fix Review'. 검토 2025-02-03~02-28·6명·12 engineer-weeks, 수정 검토 04-23~25·05-22~23, 최종 2025-08-26). SHA-256 `19cb1779…4a120d9` |

## 사실 확인

| 주장 (본문) | 출처 사본 | 확인 방법 |
| --- | --- | --- |
| 'Private Processing is a secure technology from Meta that enables certain optional features, like summarizing messages, providing writing help, and Incognito chats with Meta AI and holograms' | `source-wa-about-private-processing.txt` | 문자열 대조 |
| 'no one, not even Meta or WhatsApp, can read or access your messages or calls', 세션·Incognito·홀로그램 통화가 끝나면 저장 안 함 | 같은 파일 | 문자열 대조 |
| 지원 언어 영어·인도네시아어·포르투갈어·스페인어, 일부 국가만 | 같은 파일·설정·보고서·요약 문서 | 문자열 대조 ('only English, Indonesian, Portuguese, and Spanish are supported') |
| 요청에는 처리에 쓸모 있는 데이터만, 기기와 Private Processing 사이 암호화, 세션 뒤 접근·저장 안 함, 백서 링크 | `source-wa-about-private-processing.txt` 'How it works' | 문자열 대조 |
| 웹 검색: 질의를 만들어 '계정과 연결하지 않고' 일부 검색 엔진에 보냄, 검색 결과 개선에 쓰일 수 있음, 기본 켜짐 | 같은 파일 'Web search in Private Processing' | 문자열 대조 |
| 웹 검색 질의는 TEE 밖 Meta 인프라로 **평문(plaintext)** 전송, 100자 제한, 질문당 5개까지, 사용자 신원과 연결 안 함, 질의어는 화면·보고서에서 볼 수 있음 | `source-meta-whitepaper.txt` 38쪽 'Enabling web search in Private Processing' | 문자열 대조 ('sends it in plaintext to Meta infrastructure outside of the TEE', 'limited to 100 characters', 'Only up to 5 search queries per user prompt') |
| Private Processing features 스위치 기본 꺼짐, 요약·글쓰기 도움을 제어, Settings > Chats > Private Processing | `source-wa-private-processing-setting-android.txt`·`-iphone.txt` | 문자열 대조 ('This setting is turned off by default') |
| Web: 일부 기기만, Windows: 이 플랫폼에서 안 됨 | `-web.txt`·`-windows.txt` | 문자열 대조 |
| 요약은 `{Number} unread messages`를 누름, 처음엔 약관 Continue, 요약은 나만 보고 스크롤하거나 채팅을 나가면 사라짐 | `source-wa-summarize-messages-how.txt`·`source-wa-message-summaries.txt` | 문자열 대조 |
| 글쓰기 도움 옵션 Rephrase·Professional·Funny·Supportive·Proofread, 초안이 암호화돼 Meta AI 서버로 | `source-wa-writing-help.txt` | 문자열 대조 |
| Incognito chat·Side chat with Meta AI가 Private Processing(TEE) 사용 | `source-wa-incognito-chat.txt`·`source-wa-side-chat.txt` | 문자열 대조 ('Incognito chats with Meta AI use Private Processing', 'Side chat with Meta AI uses Private Processing') |
| Incognito Chat 출시 2026-05-13, 'rolling out … over the coming months', side chat 예고 | `source-wa-blog-incognito.txt` | 문자열 대조 |
| 일반 Meta AI 채팅·공유: Meta가 프롬프트·AI 메시지·피드백을 받아 AI 품질 개선에 씀 / Private Processing 기능에 공유한 메시지는 Meta가 못 읽음 | `source-wa-ai-experiences.txt` | 문자열 대조 ('Meta receives your prompts, AI messages, and feedback … to improve its AI quality', 'Some AI experiences from Meta use Private Processing technology, which means Meta can't read or access') |
| 보고서: Settings > Account > Request account info, Allow Private Processing reports 기본 꺼짐, Last 15 minutes·Last 3 days, ZIP·JSON, 끄면 기존 보고서 삭제, 나만 열 수 있음 | `source-wa-private-processing-report.txt` | 문자열 대조 |
| 보고서 필드: 요청 종류·UUID·시각, 앱 버전, 언어·지역, 시간대, **전화번호 국가 코드**, 메시지 내용(최신 상태, 없어진 메시지는 가림, **잠긴 채팅 메시지는 제외**), 대화 종류·이름, 웹 검색 동의 상태, 응답, 증명(attestation) 보고서·인증서 체인(AMD), Cloudflare 서명·시각, epoch | `source-meta-whitepaper.txt` 37쪽 표(-layout 추출) | 문자열 대조 |
| 2025-04-29 Meta 엔지니어링 블로그가 첫 공개, 원칙(Optionality·Transparency·User control) | `source-meta-eng-blog.txt` | 문자열 대조 ('POSTED ON APRIL 29, 2025') |
| 5단계: 익명 자격 증명 → 제3자 CDN(현재 Fastly)에서 HPKE 키 → 제3자 중계로 OHTTP 연결(Meta·WhatsApp에게 IP 숨김) → 로드 밸런서가 사용자를 모른 채 고른 TEE와 RA-TLS, 측정값을 제3자 로그(현재 Cloudflare)와 대조 → 기기와 TEE만 아는 임시 키로 암호화된 요청 → 응답도 같은 키, 세션 뒤 접근 안 함 | `source-meta-whitepaper.txt` 4~5쪽 | 문자열 대조 ('currently Fastly', 'currently Cloudflare', 'hides requester IP from Meta and WhatsApp') |
| 하드웨어: AMD SEV-SNP CPU + NVIDIA H100 confidential computing | 백서 7쪽 | 문자열 대조 |
| TEE는 저장소를 관리하지 않음 ('does not manage any storage') | 백서 6쪽 | 문자열 대조 |
| 위협 모델: 하드웨어 업체와의 공모로 증명을 무력화하는 공격은 범위 밖 ('would require collusion with our hardware vendors and is therefore out of scope') | 백서 31쪽 | 문자열 대조 |
| 'Sensitive IP executables'는 공개 로그 대신 제3자 감사(배포 전 보고서 공개) | 백서 35쪽 System-level threats | 문자열 대조 |
| 버그 바운티 bugbounty.meta.com | 백서 39쪽 Conclusion | 문자열 대조 |
| 백서 판 기록 V1 2025-06-10 ~ V4 2026-12-09 | 백서 1쪽 | 문자열 대조 |
| Trail of Bits: 출시 전 감사, 28건, 높음 8건, Meta가 16건 해결·4건 부분 해결·저·정보 수준 8건은 의도적으로 미해결(부록 F에 이유) | `source-tob-blog.txt` + `count_findings.py` 결과 `count_findings.out` (감사 보고서 표를 셈: 심각도 High 8·Medium 4·Low 4·Informational 12, 상태 Resolved 16·Partially 4·Unresolved 8) | 문자열 대조 + 스크립트 |
| 높음 8건 중 부분 해결 2건: SEV-SNP 증명이 Meta 전용 기기에 묶이지 않음(TOB-WAPI-10), CVM 이미지 재현성 부족(TOB-WAPI-18) | `count_findings.out` | 스크립트 |
| 감사 결론: 'we did not find any indication that user data is available to Meta during server-side processing or retained after processing is complete', 클라이언트가 변조 흔적 있는 TEE에 연결 거부, 승인 코드는 공개 append-only 원장 | `source-tob-audit.txt` Observations and Impact | 문자열 대조 |
| 'advanced attackers may be able to use physical methods to compromise specific CPU chips', CVM 이미지는 공개 소스로 재현 빌드 불가 → 일반인 종단 검증 어려움 | 같은 파일 | 문자열 대조 |
| 감사 일정: 6명, 2025-02-03~02-28, 12 engineer-weeks, 최종 보고서 2025-08-26 | 같은 파일 Executive Summary·Project Timeline | 문자열 대조 |
| 미해결 예: 지역별 표적화 가능(정보), LLM 출력 크기 가리지 않음(낮음), 양자 컴퓨터 SNDL(정보), 바이너리 투명성이 중앙 정직한 당사자에 의존(정보) | `count_findings.out` | 스크립트 |
| 블로그 예: 환경 변수 주입으로 악성 코드(TOB-WAPI-13), ACPI 표(17), 패치 수준을 인증서로 확인 안 함(8), 증명 재사용(7) — 모두 수정 | `source-tob-blog.txt` | 문자열 대조 |
| Apple Private Cloud Compute 발표 2024-06-10, 같은 목표(stateless computation·verifiable transparency), 출시 때 모든 운영 빌드의 소프트웨어 이미지를 연구용으로 공개하겠다고 함, Apple silicon 서버 | `source-apple-pcc-blog.txt` (security.apple.com/blog/private-cloud-compute/) | 문자열 대조 |
