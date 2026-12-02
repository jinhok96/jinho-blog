# 사실 확인표 — remove-bg-alternative-free

- 검증 유형 (가설 H3): **검증형** — AIM-500 사진 20장으로 배경 제거 도구 직접 측정(How we tested)
- 주 검색어 (가설 H6): `remove.bg alternative free` — 브리프 주 검색어

확인일: 2026-10-21 (컨테이너 Chromium(Playwright)으로 각 사이트 화면을 직접 조작, 1차 출처는 같은 브라우저로 본문 텍스트 저장 → `results/*.txt`)

## 작성 전 브리프 (기획, 2026-10-21)

- 주 검색어: `remove.bg alternative free`
- 하위 검색어 (`demand_check.py suggest`, 2026-10-21): remove bg alternative · remove.bg alternative free · best remove bg alternative · remove bg alternative hd · remove bg free hd · remove bg free high quality · remove bg free no sign up · remove background from image free no sign up · remove background free canva
- 수요 (`trends_compare.py`, 미국 1개월): `remove background` 40.0 · `background remover` 21.2 · `remove bg` 14.4 · `remove background from image` 3.2 · 비교 `webp to jpg` 2.5
- 채널: 검색형 (상시 수요 비교 글, remove.bg 12-01 종료로 대체 수요 발생). 제목 56자
- 차별점: 정답 알파 매트가 있는 AIM-500 20장으로 웹 도구 4개 정확도(IoU)·경계 오차를 직접 측정, 무료 다운로드 해상도(iLoveIMG만 원본 크기·무가입), Pixlr 하루 3회 한도 직접 확인, remove.bg 종료 FAQ(크레딧 만료·환불·청구서 내보내기)
- 적용한 노하우: 검색형 제목(노하우 1), 측정 규모를 제목·첫 문단에(노하우 2, 제목은 `Tested`), 이미지 6장 = 그래프 2·예시 비교 1·사이트 화면 3, 대표 이미지는 1200×675 측정 그래프(노하우 7), 내부 링크 5개
- 내부 링크: 새 글 → `convert-heic-to-jpg-free`·`compress-image-to-100kb`·`best-free-pdf-tools`·`free-offline-ai-tools`·`check-if-image-is-ai-generated`. 역링크: `compress-image-to-100kb`·`convert-heic-to-jpg-free` 마지막 문단 뒤 각 1문장 (`updatedAt` 변경 없음)

## 출처

| 주장 | 출처 | 확인 방법 |
| --- | --- | --- |
| remove.bg 독립 웹사이트 2026-12-01 09:00 CET부터 이용 불가, 기능은 Canva로, API는 Leonardo.ai로, Enterprise API 계약은 유지 | remove.bg/faq | Chromium으로 FAQ 항목을 펼쳐 본문 저장 (`results/faq_full.txt`), 업로드 화면 배너 스크린샷 |
| remove.bg는 2021년 Canva에 편입 | remove.bg/faq ("became part of Canva in 2021"), 푸터 "a Canva Austria GmbH brand" | 같은 파일 |
| PAYG 크레딧 12-01 만료, 연간 구독 일할 환불, 월간 구독 11-01 이후 마지막 갱신 무료, 계정 12-01 이후 접근 불가·청구서와 사용 보고서 사전 내보내기, Photoshop 플러그인·기타 연동 12-01 종료 | remove.bg/faq | 같은 파일 |
| Canva Background Remover가 remove.bg와 같은 기술 사용 | remove.bg/faq | 같은 파일 |
| Affinity는 무료지만 배경 제거는 Canva Pro 필요 | remove.bg/faq | 같은 파일 |
| Canva 무료 요금제 포함 여부 | canva.com (help·features·pricing) | **확인 불가**: curl 403, Chromium 차단 페이지, WebFetch 403 → 글에 "확인하지 못함"으로 씀 |
| remove.bg 무료 다운로드 = Preview(1620×1080 사진에서 612×408), Max는 Unlock | 직접 실행 | 20장 모두 Preview 다운로드, 메뉴 스크린샷(공개용은 퍼블릭 도메인 고양이 사진 확대본 1620×1077 → 613×407) |
| remove.bg 요금: PAYG 3크레딧 $3, 구독 40크레딧 $9/월, 크레딧 12-01 만료 | remove.bg/pricing (`results/removebg_pricing.txt`) | Chromium 본문 (글에는 가격 미기재) |
| iLoveIMG: Select images → Remove background → Download file, JPG·PNG만 (`accept=.jpg,.jpeg,.png`) | iloveimg.com/remove-background | 직접 실행 + 페이지 본문 "Remove the background of your JPG and PNG images" |
| iLoveIMG 무료 다운로드 원본 크기, 20장 연속 처리에 한도 없음 | 직접 실행 | 20장 모두 원본 해상도 PNG(팔레트 모드, 알파 단계 중앙값 59) |
| iLoveIMG 무료 "Limited document processing", Premium $5/월(연 $60) | iloveimg.com/pricing (`results/iloveimg_pricing.txt`) | Chromium 본문 |
| removal.ai 무료 Download 600×400 수준, Download HD는 원본(1620×1077) | 직접 실행 | 결과 화면 스크린샷 |
| removal.ai "Unlimited free previews", 1 image = 1 credit or less, 3 credits $1.89 | removal.ai/pricing (`results/removalai_pricing.txt`) | Chromium 본문 |
| Pixlr: Browse → Save, 원본 크기 PNG, 4번째 저장에서 "Snap! You have used all of your daily free saves!" | 직접 실행 | 3장 저장 후 팝업 스크린샷 (한도 우회 시도 안 함) |
| Pixlr Plus $2.49/월 (연간 결제 시 20% 할인 = $1.99), 팝업 Plus $1.99·Premium $7.99·Ultra $19.99 | pixlr.com/pricing (`results/pixlr_pricing.txt`), 팝업 스크린샷 | Chromium 본문 |
| Mac Preview: Remove Background 버튼, PNG 변환 질문(Cancel → File > Duplicate / Convert), Edit > Undo | support.apple.com/guide/preview/remove-a-background-prvw15636/mac (macOS 27 선택 가능) | Chromium 본문 (`results/apple_preview.txt`) |
| iPhone: 주제를 길게 눌러 Copy·Share·Add Sticker | support.apple.com/guide/iphone/…iphfe4809658/ios | Chromium 본문 (`results/apple_iphone.txt`) |
| Windows Paint: 툴바 Remove background 버튼, 사각형 선택 영역에도 적용, 2023-09 Insider 배포 | blogs.windows.com/windows-insider/2023/09/07/background-removal-in-paint-begins-rolling-out-to-windows-insiders/ | curl 본문 |
| AIM-500: 500장, 수작업 알파 매트, MIT | huggingface.co/datasets/nobg/AIM-500 README | curl raw README (세션 2026-10-13 기록과 일치) |
| 예시 사진: Chelsea(CC0, Stefan van der Walt), astronaut(NASA, 퍼블릭 도메인) | scikit-image `skimage.data` docstring | 컨테이너에서 출력 |

## 측정 (직접 실행)

- 환경: Playwright 1.x(Python) + Chromium 1194(`/opt/pw-browsers`), Linux, 데스크톱 UA, 로그인 없음, 2026-10-21 03:30~04:00 UTC
- 입력: AIM-500에서 범주별 층화 무작위 20장 (seed 20261021: 동물 6·인물 5·식물 3·가구 2·장난감 2·과일 2, 투명 물체 제외). 약 1080×1620(1.75MP). `extract.py` → `results/picked.txt`
- 실행: `run_rb.py`(remove.bg), `run_il.py`(iLoveIMG), `run_ra.py`(removal.ai), `run_px.py`(Pixlr, 3장 후 한도) — 각 사이트 버튼을 클릭해 무료 다운로드 저장
- 평가: `evaluate.py` → `results/results.json`·`summary.json`
  - 정확도: 출력 알파를 정답 크기로 확대(bilinear) 후 0.5 이진화 IoU. 깨끗 ≥ 0.95, 실패 < 0.8
  - 경계 오차: 정답 윤곽 ±15px 띠에서 |예측 알파 − 정답 알파| 평균
- 결과 (20장)

| 도구 | 무료 다운로드 (MP 중앙값) | 깨끗 | 실패 | IoU 중앙값 | 경계 오차 중앙값 |
| --- | --- | --- | --- | --- | --- |
| remove.bg | 0.25 (612×408) | 19 | 1 | 0.985 | 0.062 |
| iLoveIMG | 1.75 (원본) | 17 | 2 | 0.983 | 0.084 |
| removal.ai | 0.24 (600×400) | 18 | 2 | 0.987 | 0.055 |
| Pixlr (3장) | 1.75 (원본) | 2 | 1 | 0.972 | 0.090 |

- 실패는 모두 식물: `o_009542a4`(화면 전체에 퍼진 식물, NS) 4개 도구 모두 0.60~0.69, `o_527e5a54` remove.bg 0.983 · removal.ai 0.323 · iLoveIMG 0.491
- 그래픽: `charts.py`(라이트 모드 `chart_style.py`) → free-download-size(대표), cutout-accuracy, same-photo-three-removers. 스크린샷 3장은 퍼블릭 도메인 사진 업로드 후 촬영·잘라냄 (`results/rb_menu.png`·`ra_shot.png`·`pixlr_limit.png` 원본)
- 공개하지 않은 것: AIM-500 사진 자체(저작권은 원저작자) — 수치만 사용

## 2026-12-02 전환 (세션 109 개선 세션, 콘텐츠 정리 7번 — remove.bg 종료 뒤)

remove.bg 12-01 종료 뒤 '지금 할 일' 기준으로: 제목 `Free remove.bg Alternatives, Tested Before It Shuts Down` → `Free remove.bg Alternatives After Its Move to Canva`(51자, 자동완성 `remove.bg alternative free`·`remove.bg canva`(Google)·`remove.bg shutdown`(YouTube), 2026-12-02 `demand_check.py suggest "remove.bg"`), 설명·첫 문단·요약 표(Canva 행 추가, remove.bg 행 '종료')·'What happens to remove.bg on December 1' 절 → `What happened to remove.bg?` + 새 절 `Is Canva's background remover free?`, 상황별 추천·FAQ, 가격 시점 December 2026. 10-21 측정값은 그대로. 1차 출처 사본은 이 폴더 `source-*-2026-12-03.txt`(`source_diff.cjs`가 다시 비교), 재시험 스크립트·화면·리디렉트 기록은 `recheck-2026-12-02/` (Chromium, 로그인 없음, 2026-12-02 17:26~17:40 UTC)

| 주장 | 출처 | 확인 방법 |
| --- | --- | --- |
| remove.bg 주소가 Canva로 301: `/` → canva.com/features/background-remover, `/faq` → canva.com/help/removebg-migrated-to-canva, `/api` → docs.leonardo.ai/docs/remove-bg, `/upload`·`/pricing`도 Canva | 직접 요청 | `recheck-2026-12-02/removebg-redirects.txt` (curl 헤더 `HTTP/2 301`·`location`) |
| "As of 1 December 2026, remove.bg's background removal functionality has migrated to Canva", Canva 소유 2021년부터, 기술은 Canva Background Remover·Leonardo.Ai API로 | Canva Help "remove.bg officially migrated to Canva" | `source-canva-removebg-migrated-2026-12-03.txt` |
| 연간 구독 남은 기간 자동 환불(원래 결제 수단), 월간 구독 12-01 종료, 남은 크레딧 12-01 만료, 계정 데이터·사용 보고서·청구서 직접 내려받기 불가 → 지원팀 문의, API 12-01부터 요청 안 받음 → Leonardo.ai, 내려받은 이미지는 같은 조건으로 계속 사용(개인·상업·고객 작업 가능, AI 학습 데이터 등 금지) | 같은 문서 | 같은 파일 |
| Canva 배경 제거 페이지 배너 "Most remove.bg services moved to Canva on 1 December 2026", FAQ "you can try the background remover with a limited number of free high-resolution downloads. Upgrade to a paid plan to unlock unlimited downloads", 단계 1 "Log in or create a Canva account if prompted" | canva.com/features/background-remover | `source-canva-background-remover-2026-12-03.txt`(FAQ 펼침), 본문 그림 `remove-bg-now-opens-canva.webp`(remove.bg 주소로 연 화면, 로고 줄 잘라냄) |
| "Background remover is included with paid plans", 9MB 미만, 10MP 넘으면 제거 뒤 10MP로 줄임 | canva.com/help/background-remover | `source-canva-help-background-remover-2026-12-03.txt` |
| Canva 무가입 시도: 업로드(POST 201)는 되지만 결과가 안 뜨고 Download에 "Something went wrong while downloading your image. Please try again." (퍼블릭 도메인 고양이 1620×1077·우주인 512×512 두 번) → 점수 매기지 않음 | 직접 실행 | `canva2.js`, `canva-upload-error.png`, `canva-upload-no-account.txt` |
| iLoveIMG 무가입 다운로드 1620×1077 PNG 그대로 (12-02) | 직접 실행 | `recheck.js iloveimg`, `recheck-log.txt`, `iloveimg-result.png` |
| removal.ai 무료 Download 600 × 398 px, Download HD 1620 × 1077 px (12-02) | 직접 실행 | `recheck.js removalai`, `removalai-result.png` |
| iLoveIMG Premium $5/월·연 $60, Basic "Limited document processing" / removal.ai 3 credits $1.89·"Unlimited free previews" / Pixlr Plus $2.49 — 10월과 같음 | 각 가격 페이지 | `source-iloveimg-pricing-2026-12-03.txt`·`source-removalai-pricing-2026-12-03.txt`·`source-pixlr-pricing-2026-12-03.txt` |
| 허브 `free-image-converter-photo-tools` 배경 제거 절의 '12-01 종료 예정' 문장 → 종료·Canva 무료 한도 문장 (`updatedAt` 그대로) | 위 Canva 두 쪽 | 같은 파일 |

- 쓰지 않은 것: 10월 FAQ의 Photoshop 플러그인 종료·Affinity 배경 제거 Canva Pro 필요(옛 FAQ가 Canva 문서로 바뀌어 지금 다시 확인할 수 없음), Canva 무료 다운로드 횟수(문서에 숫자 없음), Canva Pro 가격(canva.com/pricing이 자동화 브라우저에 Cloudflare 확인 화면)
