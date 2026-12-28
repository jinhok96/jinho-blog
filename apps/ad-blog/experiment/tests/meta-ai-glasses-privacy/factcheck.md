# meta-ai-glasses-privacy 사실 확인표

- 검증 유형 (가설 H3): **조사형** — 안경과 로그인한 Meta AI 앱이 있어야 설정 화면이 열려 직접 실행하지 못하고 Meta 도움말·음성 고지·기기 개인정보 방침을 대조함
- 주 검색어 (가설 H6): `meta ai glasses privacy` — 브리프 주 검색어

## 작성 전 브리프 (2026-12-29 KST 세션 137)

| 항목 | 내용 |
| --- | --- |
| 클러스터·역할 | `ai-settings` 상시 글 (허브 `turn-off-ai-features`). 사이트 첫 웨어러블 글, Meta 글로는 다섯 번째(앱 4편 뒤 기기) |
| 주 검색어 | `meta ai glasses privacy` — 2026-12-28 `demand_check.py suggest`: Google·Bing·YouTube **3곳 같은 문구**. 비슷한 `ray ban meta privacy`도 3곳. Trends 상대량 0.0(`keyword_trends.py`, 기준 `remove background` 평균 76.25) |
| 하위 검색어 | `meta ai glasses privacy settings`(Google, 제목), `… privacy concerns`·`… privacy policy`(Google·Bing), `… privacy update`(Google, FAQ 2027-01-11), `can i turn off ai on meta glasses`(Google), `meta glasses recording light`(3곳, 빛 절), `meta glasses recording without permission`(Google) |
| 키워드 6종 | 메인. 동의어(ray ban meta privacy)·관련 질문(turn off meta ai on glasses)은 따로 쓸 후보로 backlog에. 불빛을 끄거나 가리는 검색어(`… light cover`·`… light turn off`)는 다른 사람 몰래 찍는 방법이 되므로 쓰지 않음 |
| 검색 의도 | 정보형(설정이 실제로 무엇을 막고 무엇은 못 막나). AdSense 승인 전 '전문 정보' 기준에 맞음 |
| 채널 | 검색형 |
| 상위 결과 | 2026-12-28 WebSearch: Engadget 2편(설정 4개, 10-25 / 새 스위치 소식), Android Central, Meta 도움말·개인정보 페이지, TechCrunch 2025, Notebookcheck(10-26), 포럼. 공통: 스위치 경로와 '미국은 음성 저장을 못 끔'. 빈틈: 새 스위치의 예외 5개(특히 이미지 설명 글), 12-16 새 음성 고지, 12월에 들어온 Muse의 별도 스위치, 2027-01-11 새 방침 비교, 보관 기간 한눈에 |
| 차별점 | ① 스위치마다 '막는 것 / 못 막는 것' 표 ② Meta가 언론에 말한 'gone' vs 도움말 예외 'AI-generated textual descriptions' ③ 음성 저장 스위치는 Ray-Ban Stories용이고 AI 안경의 Meta AI에는 없음(12-16 고지), 영국판은 선택 가능 ④ Muse 학습 스위치는 다른 앱·이전 대화까지 적용 ⑤ 새 방침(2027-01-11)과 현재 방침 전문 비교 ⑥ 문서끼리 다른 메뉴 이름(AI assistant vs Meta AI) |
| 내부 링크 계획 | 나가는 링크: 허브, `turn-off-meta-ai-instagram`·`-facebook`·`-whatsapp`, `opt-out-of-ai-training`. 받는 링크: **색인된 `image-to-text-offline-free`**(Google Lens 문단), `opt-out-of-ai-training`(Meta AI 절), 허브 표 새 행 |
| 개요 | 첫 문단(답) → 확인 범위 → 행동 링크 → 표 → 데이터 4종 → 시각 데이터 끄기 → 음성 저장 → 보관 기간 → Cloud media·Additional data → Muse → 주변 사람 → 상황별 추천 → How we checked → FAQ 5개 |
| 이미지 | 대표(AI) + 그래픽 2(무엇이 막나·보관 기간) + 도움말·고지 캡처 3(강조 상자 accent) |

## 1차 출처 (사본, 2026-12-28 UTC, `render.cjs` Chromium)

| 본문 주장 | 출처 | 확인 |
| --- | --- | --- |
| 시각 데이터의 뜻, 저장·학습·사람 검토, 끄면 저장·학습·검토 안 함, 단계(Settings > Experiences > AI assistant), visual reminders 제한, 예외 5개, 이미 처리된 데이터 제외, 설정(setup) 때 선택, 보관 기한 없음 | `source-help-visual-data.txt` | 원문 일치. 기한은 문서에 숫자가 없음을 확인 |
| 같은 화면을 **Meta AI**라고 부름, Hey Meta > preferences 경로, 터치패드는 남음 | `source-engadget-settings.txt` (2026-10-25), `source-help-without-hey.txt`, `source-help-microphone.txt` | 도움말끼리도 AI assistant·Meta AI가 섞임 → 둘 다 적음 |
| "it's gone" | `source-engadget-optout.txt` (Meta 말 인용) | Engadget 인용으로만 씀 |
| 미국: 녹음·전사 저장, 학습·검토자, 음높이 변경, 최대 1년, 오작동 90일, 앱에서 삭제. 저장 끄기는 Ray-Ban Stories 절에만 | `source-voice-notice.txt` (2026-12-16 시행) | 원문 일치. AI 안경 절에 저장 끄기 문장이 없음을 절 단위로 읽어 확인 |
| 영국: 저장을 고를 수 있고 꺼도 Meta AI 사용 가능 | `source-voice-notice-gb.txt` (2025-07-22 시행) | 원문 일치 |
| Voice activity log 경로 | `source-help-voice-log.txt` | 원문 일치 |
| Respond without "Hey Meta" 기본 켜짐, 요청 뒤 마이크 유지·그동안 말하면 녹음 | `source-help-without-hey.txt` | 원문 일치 |
| Vanguard 음성 단축 명령은 Hey Meta 필요 | `source-help-voice-shortcuts.txt` | 원문 일치 |
| Cloud media 30일, 경로, 음성 공유 | `source-help-cloud-media.txt` | 원문 일치 |
| 자동 촬영은 Cloud media 필요 | `source-help-autocapture.txt` | 원문 일치 |
| Additional Data·Essential Data, 연결한 기기 전체 적용, 사진·영상 제외 | `source-help-control-info.txt` | 원문 일치 |
| 질문하면 사진을 Meta 클라우드로, Chats에서 요청·이미지·답 확인 | `source-help-see.txt` | 원문 일치 |
| 라이브 AI 동안 카메라·마이크 켜짐 | `source-help-live-ai.txt` | 원문 일치 |
| 기억: 미국·캐나다, 하나씩 지우기, 넓은 요청은 안 될 수 있음 | `source-help-memory.txt` | 원문 일치 |
| 사진·질문을 제3자와 공유할 수 있음, 번역 녹음은 끝나면 삭제, 광고가 사용 목적에 있음 | `source-mpt-privacy-policy.txt` (2026-12-10 시행) | 원문 일치 |
| 2027-01-11 새 방침: 웨어러블 절은 문구만, VR 절에서 'depending on your settings' 삭제 | `source-mpt-privacy-policy-2027.txt` | `diff`로 전문 비교: 웨어러블 절 2문단(쉼표·어순·대문자), VR 절 3곳 삭제 + 제3자 공유 문단 추가 |
| Muse: 미국 베타(일리노이·텍사스 제외, 18세 이상), 한 번에 하나, Device settings > AI assistant, 음성은 같은 고지, Data controls에서 삭제 | `source-help-muse-glasses.txt` | 원문 일치 |
| Muse 학습 스위치: Settings > Data controls > Help improve our AI models, 처음에 켜짐, 이전 대화에도 적용 | `source-muse-help-settings.txt`, `source-muse-privacy.txt` (2026-12-22 시행) | 두 문서 일치 |
| 촬영 LED 끄는 스위치 없음, 2세대부터 가리면 카메라 꺼짐 | `source-newsroom-questions.txt` (2026-07-07) | 원문 일치 |
| 얼굴·번호판 자동 흐림, 버튼·음성으로만 녹화, 병원·탈의실·학교에서 끄기 권고 | `source-privacy-page-faq.txt`·`source-privacy-page.txt` | 접힌 문답을 `render-faq.cjs`로 펼쳐 저장 |
| 라이브 AI 동안 촬영 LED 켜짐 | `source-sunglasshut-faq.txt` (매장 직원용 FAQ, PDF 생성일 2026-06-18) | Meta 도움말에는 없음 → 출처를 밝혀 씀 |
| AI 대화를 광고 개인화에 사용(2025-12-16) | `source-newsroom-ai-ads.txt` | 안경 언급 없음을 grep으로 확인하고 본문에 밝힘 |
| 공장 초기화 단계(5번 누르기) | `source-help-factory-reset.txt` | 원문 일치. 매장 직원용 FAQ는 '7번'이라 적음 → Meta 도움말을 따름 |

## 쓰지 않은 것

- 10월 '말하지 않았는데 녹음됨' 신고(`source-9to5google-bug.txt`): Meta가 원인을 설명하지 않았고 해결됐다고 함 → 설정 글의 근거로 쓰지 않음
- 얼굴 인식("Name Tag") 보도: 출시되지 않음, 루머·유출 보도
- 하청 검토 인력 보도(스웨덴 언론): 원 기사를 직접 읽지 않음 → 'Meta가 사람이 검토할 수 있다고 적음'까지만
- 불빛을 가리거나 끄는 방법: 다루지 않음
