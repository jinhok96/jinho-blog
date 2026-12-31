# muse-ai-privacy 사실 확인표

- 검증 유형 (가설 H3): **조사형** — Muse 앱·웹은 로그인해야 설정 화면이 열려 직접 실행하지 못하고 Meta 방침·약관·도움말·보안 글을 대조함
- 주 검색어 (가설 H6): `muse ai privacy` — 브리프 주 검색어

## 작성 전 브리프 (2027-01-01 KST 세션 140)

| 항목 | 내용 |
| --- | --- |
| 클러스터·역할 | `ai-settings` 상시 글 (허브 `turn-off-ai-features`). Meta 제품 글로는 여섯 번째(앱 4편·안경 1편 뒤 AI 에이전트) |
| 주 검색어 | `muse ai privacy` — 2026-12-31 `demand_check.py suggest`: Google·Bing·YouTube **3곳 같은 문구**(12-28·12-29에도 3곳). 하위 13개 |
| 하위 검색어 | `meta muse ai privacy`(Google·YouTube), `muse ai data privacy`·`muse ai privacy policy`·`muse ai privacy issues`·`muse ai privacy risk`·`muse ai app privacy`·`muse ai privacy concerns` |
| 키워드 6종 | 메인. 서브 후보: `muse interests connector`·`muse confidential vm`(출시 뒤)은 backlog에 |
| 검색 의도 | 정보형(설정 4개가 각각 무엇을 막고 무엇은 못 막나). AdSense 승인 전 '전문 정보' 기준에 맞음 |
| 채널 | 검색형 |
| 상위 결과 | 2026-12-31 WebSearch: Meta 도움말(privacy·safety), EPIC 분석(10-02), Axios 3편(9-25·9-28·12-19), 지역 방송, Tuta 블로그, 12월 Interests 끄는 법 기사(iDrop News·Digital Trends·allaboutcookies 등). 공통: 학습 스위치 경로, Interests 끄는 단계. 빈틈: Interests를 꺼도 계속되는 콘텐츠 추천(도움말에 명시), 3월 31일은 광고만의 날짜, 미국판과 유럽판 방침 차이, Confidential VM을 두고 Meta 문서끼리 다른 말, 삭제·잊기·초기화 차이 |
| 차별점 | ① 쓰임 5가지 × 기본값 × 막는 방법 표 ② Interests를 꺼도 같은 Meta 계정이면 추천에 계속 씀 → 별도 계정 ③ 학습 스위치가 연결 앱·Mac 화면 캡처까지 덮음, 유럽판에만 있는 '사적 대화·민감 정보 제외' 문장 ④ Meta 보안 글의 '접근을 막지 않는다' 문장 ⑤ Confidential VM 문서 3개 대조 ⑥ 삭제·잊기·수정·연결 해제·초기화 비교 표 |
| 내부 링크 계획 | 나가는 링크: 허브, `opt-out-of-ai-training`, `whatsapp-private-processing`, `turn-off-meta-ai-instagram`·`-facebook`, `meta-ai-glasses-privacy`, `free-offline-ai-tools`. 받는 링크: **색인된 `turn-off-ai-in-chrome`**(확장 문단), `opt-out-of-ai-training`(Meta AI 절), `meta-ai-glasses-privacy`(Muse 절), 허브 표 새 행 |
| 개요 | 첫 문단(답) → 표 → 학습 끄기 → Interests Connector → 꺼도 남는 것 → Meta가 볼 수 있나 → 다른 앱 읽기 → 삭제 vs 잊기 vs 초기화 → 상황별 추천 → How we checked → FAQ 3개 |
| 이미지 | 대표(AI) + 그래픽 2(쓰임과 설정·날짜) + 도움말 캡처 3(강조 상자 accent) |

## 1차 출처 (사본, 2026-12-31 UTC, `render.cjs` Chromium)

| 본문 주장 | 출처 | 확인 |
| --- | --- | --- |
| 학습 스위치: Settings > Data controls > Help improve our AI models > Turn off, 처음에 켜짐, 이전 대화에도 적용, 'future development and improvement' | `source-help-manage-data.txt`, `source-muse-privacy.txt` (2026-12-22 시행) | 원문 일치. 이미 학습한 모델에 대한 문장은 방침·도움말에서 찾지 못함 |
| 상호작용에 연결 앱·기기 정보, Muse가 남과 주고받은 대화 포함 | `source-muse-privacy.txt` | 원문 일치 |
| Mac 화면 캡처도 상호작용에 포함, Full Disk Access가 모든 파일, 앱별 Off·Read only·Read and interact | `source-help-mac.txt` | 원문 일치 |
| 학습 전 이름·이메일·전화번호·SSN 제거, 계정과 분리 | `source-help-manage-data.txt` | 원문 일치 |
| 유럽판: 사적 대화·특수 범주 데이터가 없는 상호작용만 학습 | `source-muse-privacy-eu.txt` (2026-12-07 시행) | 원문 일치. 미국판에 같은 문장이 없음을 grep으로 확인 |
| 특수 범주 = 건강·종교·정치 견해·성적 지향 등 | `source-gdpr-art9.txt` | 원문 일치 |
| Interests: 요약만 공유(대화 전체 아님), 대화 기반, 매우 개인적인 정보 제외, 새 사용자 기본 켜짐, 광고는 3월 31일 전에는 안 씀 | `source-muse-blog-interests.txt` (2026-12-18) | 원문 일치 |
| Interests에 Muse 브라우저 검색·구매도 들어감 | `source-muse-privacy.txt` | 'interests, preferences and purchases', 'if you or Muse search … in your Muse browser' |
| 12-22 전 가입자는 요약 없음·직접 켜기, 이후 가입자는 자동 연결, 끊는 단계, 파일을 지우면 자동으로 끊김, 커넥터 파트너 데이터 제외 | `source-help-manage-data.txt` | 원문 일치 |
| 3월 31일은 광고에만 붙은 날짜 | 위 세 문서 | 콘텐츠·제안에는 날짜 문장이 없음을 확인 |
| Interests 외에는 광고 시스템과 공유 안 함 | `source-muse-privacy.txt`, `source-help-privacy-safety.txt` | 원문 일치 |
| 켜면 이전 대화도 쓰고, 끈 뒤에도 이미 모은 정보는 쓸 수 있음 (Vishal Shah, Axios) | `source-press-idrop.txt` (2026-12-21) | Axios 원문은 Cloudflare 확인 화면(403) → 우회하지 않고 iDrop News 요약으로만 쓰고 본문에 밝힘 |
| Interests와 상관없이 같은 Accounts Center면 콘텐츠·추천에 씀, 다른 Account Center로 옮길 수 있음 | `source-help-privacy-safety.txt`, `source-help-connectors.txt` | 두 문서 일치 |
| 다른 계정에 두면 상호작용·VM 데이터를 다른 제품과 공유 안 함 | `source-muse-privacy.txt` | 원문 일치 |
| 이메일·전화번호로 새 Meta 계정 만들기 | `source-help-start.txt` | 원문 일치 |
| 프로필을 빼면 7일 안에 결합 중단, 이미 결합된 것은 그대로 | `source-help-accounts-center.txt` | 원문 일치 |
| Muse의 웹 방문은 사용자의 활동으로 보임, 확장은 로그인된 사이트를 씀 | `source-muse-privacy.txt`, `source-help-browse.txt` | 원문 일치 |
| 격리된 VM, 직원 접근은 정책으로 제한, 필요하면 접근을 막지 않음 | `source-muse-blog-safety.txt` (2026-09-08) | 원문 일치 |
| 약관: Muse의 행동을 monitor·log·review할 권리 | `source-muse-terms.txt` | 원문 일치('Subject to your applicable Muse configuration') |
| Confidential VM: 방침 'In the future' vs 도움말 '전환 방법' vs 아직 시험 중 | `source-muse-privacy.txt`, `source-help-947796291517569.txt`('Updated: 4 weeks ago'), `source-press-idrop.txt` | 세 문서가 달라 나란히 씀. 구독자 전용은 언론의 숨은 화면 보도뿐이라 쓰지 않음 |
| Confidential VM에서도 Meta가 보는 것, 안 되는 기능 | `source-help-947796291517569.txt` | 원문 일치 |
| Facebook·Instagram·Threads 자동 연결 | `source-help-connectors.txt` | 원문 일치 |
| 새 이메일 자동 읽기, 설정에서 끔, 받은편지함 전체는 안 받음 | `source-help-connectors.txt`, `source-help-privacy-safety.txt` | 원문 일치 |
| 사적 메시지는 메시지 커넥터나 Muse on Mac 권한이 있을 때만 | `source-muse-security-faq.txt` | 접힌 문답을 `faq.cjs`로 펼쳐 저장 |
| 허락하지 않았는데 메시지를 읽었다는 칼럼니스트 | `source-epic.txt` (2026-10-02) | EPIC이 인용한 것으로만 씀 |
| 삭제해도 배운 것은 기억, 잊기는 최선만, 기억 파일 경로, 초기화 단계·취소 불가, 데이터 내려받기 | `source-help-manage-data.txt` | 원문 일치 |
| 백업을 유지함, 초기화 뒤 백업 기간은 문서에 없음 | `source-help-privacy-safety.txt`, `source-muse-blog-safety.txt` | grep 'backup' 두 문서뿐, 기간 없음 |
| 받은 사람의 메일 사본은 남음 | `source-help-email.txt` | 원문 일치 |
| Always ask 권한 | `source-help-approvals.txt` | 원문 일치 |
| 비사용자 정보·@muse.ai 답장·학습 사용·계정에 연결 안 함 | `source-help-nonusers.txt` | 원문 일치 |
| 비밀번호는 별도 저장소, 모델이 보지 않음. Android 앱 취약점 $50,000·수정 | `source-help-privacy-safety.txt`, `source-muse-blog-securing.txt` (2026-11-02) | 원문 일치 |
| 학습 스위치가 안경의 Muse도 덮음 | `source-voice-notice.txt`, `source-help-muse-glasses.txt` | 'For the Muse service, you can change whether we use your interactions … in Settings in the Muse App' |

## 쓰지 않은 것

- 집 주소를 알려 줬다는 사용자 사례·경쟁사보다 많은 데이터 종류(Surfshark): 원 자료를 직접 확인하지 않음
- 구독 가격·Confidential VM 가격: 1차 출처 없음
- 정치·성적 지향 정보 제외(Axios → iDrop): Meta 문서의 'highly personal information is excluded'만 씀
- Instagram 공개 사진을 쓰던 Muse Image: 출시 사흘 만에 중단된 별개 기능(EPIC 글)
