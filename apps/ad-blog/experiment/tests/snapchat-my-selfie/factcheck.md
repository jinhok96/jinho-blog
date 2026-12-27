# snapchat-my-selfie 사실 확인표

- 검증 유형 (가설 H3): **조사형** — My Selfie는 로그인한 Snapchat 휴대폰 앱에서만 설정돼 직접 실행하지 못하고 Snapchat 도움말·My Selfie 약관·개인정보 문서를 대조함
- 주 검색어 (가설 H6): `snapchat my selfie` — 브리프 주 검색어

## 작성 전 브리프 (2026-12-28 KST 세션 136)

| 항목 | 내용 |
| --- | --- |
| 클러스터·역할 | `ai-settings` 상시 글 (허브 `turn-off-ai-features`). 사이트 두 번째 Snapchat 글(앞 글 12-23 My AI) |
| 주 검색어 | `snapchat my selfie` — 2026-12-27 `demand_check.py suggest`: Google·YouTube에 같은 문구, Bing은 `my selfie snapchat`·`what is my selfie on snapchat`. 3곳 같은 문구는 아니지만 3곳 모두 같은 질문이 나옴. **Trends 상대량은 재지 못함**: 후보 비교 명령(`trends_compare.py`)이 세션의 자동 권한 검사에 막혀 `keyword_trends.py`도 돌리지 않음 → `keyword-trends.json`에 이 검색어 값이 없음 |
| 하위 검색어 | `what does snapchat my selfie do`(Google, 제목), `snapchat delete my selfie`(Google, 제목), `what is my selfie on snapchat`(Bing), `snapchat update my selfie`(Google·YouTube)·`… meaning`(YouTube, FAQ), `snapchat my selfie not working`(Google, FAQ), `snapchat create my selfie`(Google·YouTube) |
| 키워드 6종 | 메인. 서브·관련 질문은 같은 의도라 이 글의 절·FAQ로. 오타·사이트 주소형은 AdSense 승인 뒤 |
| 검색 의도 | 정보형(설명 + How-to): My Selfie가 무엇이고 누가 내 얼굴을 쓰나, 막는 설정, 지우는 법과 지운 뒤 남는 것. AdSense 승인 전 '전문 정보' 기준에 맞음 |
| 채널 | 검색형 |
| 상위 결과 | 2026-12-27 WebSearch 3회(`what is My Selfie on Snapchat how is it used AI ads delete` 등): 404 Media·Malwarebytes(언어판 여러 개)·PetaPixel·TechRadar·Tech.co·Slashdot — **거의 모두 2024-09 '광고에 얼굴' 소식**. 공통: See My Selfie in Ads 끄기 한 줄. 빈틈: 친구가 만드는 이미지와 막는 설정, 약관의 취소 불가 사용권, 지워도 남는 것, 얼굴 데이터 보관 기간, Cameos 셀피가 자동으로 쓰임, 2026년 메뉴 이름 |
| 차별점 | ① 누가 무엇에 쓰고 어떤 설정이 막나 표·그림 ② 약관 2b '취소 불가·영구' 사용권 + 7c 종료 뒤에도 유지 ③ 친구 생성은 '알림 없이'(약관) vs Duet은 @ 멘션 스티커(도움말) ④ 문서끼리 다른 이름: **Clear Selfie** vs **Delete Selfie**(같은 날 편집), 메뉴 위치 2곳 ⑤ 옛 Cameos 셀피가 My Selfie로 쓰이고 삭제 항목이 따로 ⑥ 학습 끄기 스위치는 공개 콘텐츠용 ⑦ 얼굴 데이터 3년(콜로라도 2년) |
| 내부 링크 계획 | 나가는 링크: 허브, `turn-off-my-ai-snapchat`, `turn-off-meta-ai-instagram`(Imagine yourself), `check-if-image-is-ai-generated`. 받는 링크: **색인된 `check-if-image-is-ai-generated`** Snapchat 워터마크 문단, `turn-off-my-ai-snapchat` My Selfie 항목, 허브 표 새 행 + Snapchat 항목 |
| 개요 | 첫 문단(답) → 확인 범위 → 행동 링크 → 표 → What does My Selfie do → Can friends make AI images of you? → ads → How to delete → What stays after → How long Snapchat keeps face data → 상황별 추천 → How we checked → FAQ 4개 |
| 이미지 | 대표(AI) + 그래픽 2(누가 쓰나·지운 뒤) + 캡처 4(What is·Friends/Ads 설정·약관 2b·보관 기간, 강조 상자 accent) |

## 1차 출처 (사본, 2026-12-27 UTC)

도움말은 `snap_help.py`(공개 Help Center API), 약관·개인정보 문서는 `render.cjs`(Chromium). 도움말 전체 675개(en-us `articles.json` 7쪽)를 받아 selfie·cameo·dreams·AI snap·face data 등으로 걸러 관련 문서를 빠짐없이 찾음. 12-22 사본이 있던 5개(What is My Selfie·change or clear·privacy settings·generative AI·delete data)는 본문이 같음.

| 본문 주장 | 출처 (편집일) | 확인 |
| --- | --- | --- |
| 'one stop shop … including ads', 'enable you, Snap and your friends to generate novel images of you', Cameos 셀피도 쓰임, AI Snaps 토글, Only Me·See My Selfie in Ads 단계, Clear Selfie | `source-help-my-selfie.txt` 25312335775380 (2026-06-10) | 원문 일치 |
| Delete Selfie 이름, Settings > My Account > My Selfie | `source-help-change-clear-my-selfie.txt` 18714606111124 (2026-06-10, 위와 같은 날) | 원문 일치 |
| App & Privacy > My App > My Selfie | `source-help-privacy-settings.txt` 7012343074580 (2026-05-20) + What is My Selfie | 두 문서 일치. 기본값은 문서에 없음 |
| AI Snaps 첫 팩 20~30분, 자동으로 AI Snaps 탭에 저장 | `source-help-ai-snaps-memories.txt` 18494402767252 (2025-10-20) | 원문 일치 |
| 친구의 Snap Feed에 나올 수 있음, Only Me로 막음 | `source-help-snap-feed.txt` 26022277252756 (2026-06-10) | 원문 일치 |
| Imagine Lens @ 멘션, 설정·허용한 친구만 보임, 오류 때 할 일 | `source-help-imagine-lens.txt` 41681335401108 (2026-11-13) | 원문 일치 |
| Duet: 친구에게 @ 멘션 스티커 | `source-help-ai-snaps-creative-tool.txt` 21153430785812 (2026-10-23) | 원문 일치 |
| Cameos in Chat 종료 | `source-help-cameos-chat.txt` 7012369036308 (2024-10-30) | 원문 일치 |
| Cameos는 짧은 반복 영상 | `source-privacy-by-product.txt` | 원문 일치 |
| My Cameo Selfie 별도 삭제 항목 | `source-help-delete-data-snapchat.txt` 12324650978964 (2026-06-10) | 원문 일치 |
| 알림 없이 친구·Snap 이미지에 나올 수 있음, 광고는 본인에게만·보상 없음, ML 모델 개선, 취소 불가·영구 사용권(생성 이미지), 본인 사진만·딥페이크 금지, 2~6절은 종료 뒤에도 유지 | `source-my-selfie-terms.txt` 2a·2b·2d·2e·7c (2024-04-29 시행) | 원문 일치. 사용권은 '생성된 이미지' 범위로만 씀 |
| 학습 끄기는 공개로 올린 콘텐츠용, 워터마크는 일부만 | `source-help-generative-ai.txt` 25494876770580 (2026-11-13) | 원문 일치. My Selfie 언급 없음을 grep으로 확인 |
| 얼굴 데이터 3년(콜로라도 2년), 계정 삭제 시 삭제, 일리노이·텍사스 | `source-help-information-from-camera.txt` 7012366118676 (2025-06-27) | 원문 일치. My Selfie를 이름으로 적지 않음 → 본문에 밝힘 |
| 계정 30일 비활성 + 30일 뒤 삭제 | `source-help-delete-account.txt` 7012328360596 (2026-06-10) | 원문 일치 (인도 예외는 미국 독자라 생략) |
| 삭제 시점을 약속하지 않음 | `source-privacy-policy.txt` (2026-09-21 시행) | 원문 일치 |
| AI Snap은 다시 못 하지만 셀피를 바꿔 새 팩 생성 | `source-help-redo-ai-snap.txt` 18699868795412 (2025-01-24) | 원문 일치 |
| See My Selfie in Ads가 기본으로 켜짐 | `source-404media-ads.txt` (404 Media, published_time 2024-09-17) | 언론 보도 → '404 Media reported'로만, 지금 기본값은 문서에 없다고 씀 |

## 쓰지 않은 것

- 18세 미만의 My Selfie·광고 제한: My Selfie 약관·도움말에 없음. 개인정보처리방침은 '일부 기능을 제공하지 못할 수 있음'만 → 본문에 단정하지 않음
- 404 Media 유료 본문의 Snap 대변인 말: 직접 읽지 못해 쓰지 않음
