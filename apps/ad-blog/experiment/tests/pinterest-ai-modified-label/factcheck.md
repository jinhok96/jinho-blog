# pinterest-ai-modified-label 사실 확인표

- 검증 유형 (가설 H3): **일부** — 핵심은 Pinterest 도움말·뉴스룸·창작자 페이지와 IPTC 표준·Google·Apple·Samsung 문서 대조이고, 직접 실행은 IPTC 무료 도구와 Apple 확인 페이지에 시험 그림을 올려 본 것
- 주 검색어 (가설 H6): `pinterest ai modified` — 브리프 주 검색어

## 작성 전 브리프 (2026-12-26 KST 세션 134)

| 항목 | 내용 |
| --- | --- |
| 클러스터·역할 | `ai-settings` 상시 글 (허브 `turn-off-ai-features`). 사이트 두 번째 Pinterest 글(`pinterest-turn-off-ai` 12-22 다음). 앞 글의 'How Pinterest decides a Pin is AI' 절은 판정 3가지를 한 문단으로만 다루고 끄기·학습이 주제였음 → 이 글은 **라벨 자체**(뜻·어떤 파일 표시가 라벨을 부르나·잘못 붙었을 때)만. 어제(12-25) Meta Messenger, 그제 YouTube라 다른 회사 |
| 주 검색어 | `pinterest ai modified` — 2026-12-25 `demand_check.py suggest`: **Google·Bing·YouTube 3곳** 그대로. 더 구체적인 변형 `… meaning`·`… tag`는 Google·Bing 2곳, `… appeal`·`… images`·`… label`·`… reddit`·`… remove`·`… turn off`·`… wrong`은 Google만 → 3곳 기준으로 이 검색어. `trends_compare.py`(미국 3개월): 평균 0.0·최근 0.0(같은 요청 `turn off ask youtube`·`alexa plus privacy`·`snapchat my selfie` 모두 0.0, 기준 `remove background` 77.0). 세션 132 기록의 최근 8.6은 짧은 요청에서 잰 값. 짧은 검색어 재비교는 429 |
| 하위 검색어 | `pinterest ai modified meaning`·`… tag`(Google·Bing), `what is ai modified on pinterest`·`pinterest how to hide ai modified`(Bing), `pinterest ai modified label`·`… wrong`·`… appeal`·`… remove`·`… turn off`·`… images`·`… reddit`(Google) |
| 키워드 6종 | 서브(앞 글 `pinterest turn off ai`의 자동완성 서브 `… modified`, 3곳). 이 글 안에서 `meaning`·`tag`·`label`(뜻), `wrong`·`appeal`(잘못 붙었을 때), `remove`·`turn off`·`hide`(숨길 수 있나)를 절·FAQ로. 동의어 `ai generated label pinterest`는 같은 의도. 오타·사이트 주소형은 승인 뒤 |
| 검색 의도 | 정보형(Explainer + Fix): 라벨이 무슨 뜻인가(생성과 편집을 구분하나), 무엇이 라벨을 붙이나(파일 표시·분류기·올린 사람), 내 진짜 사진에 왜 붙었나, 없앨 수 있나·이의 제기. AdSense 승인 전 '전문 정보'(AI 판정이 어떤 데이터로 어떻게 동작하나) 기준에 맞음 |
| 채널 | 검색형 |
| 상위 결과 | 2026-12-25 WebSearch `pinterest ai modified`·`pinterest ai modified label meaning`·`why does my pinterest pin say ai modified wrong`: **Pinterest 자체 문서가 상위**(Help Center 'Gen AI labels'·'AI at Pinterest', 창작자 사이트 'Pinterest AI and you', 뉴스룸 2025-04-30), 그다음 TechCrunch·Engadget(2025-04 출시)·404 Media·Tom's Guide·Neowin·metricool, Pinterest Business Community 오탐 글타래 2개, 제휴 블로그(Wealthy Affiliate). 공통: '메타데이터 + 분류기, 왼쪽 아래, 이의 제기'. 빈틈: ① 라벨이 읽는 **IPTC Digital Source Type이 실제로 무엇인지**(20개 용어 중 생성형 AI 용어, '생성'과 '편집'이 따로 있는데 라벨은 하나) ② **어떤 휴대폰·앱 편집이 그 표시를 남기나**(Google Photos Magic Eraser 등 IPTC, Apple Clean Up 등 SynthID·서명 메타데이터 27.3, Samsung 생성형 편집 워터마크) ③ 올리기 전에 내 파일의 표시를 **직접 확인하는 무료 도구**와 그 결과(IPTC Get Photo Metadata는 보여 주고 Apple 확인 페이지는 '없음') ④ 이의 제기 양식이 로그인 없이 열리고 무엇을 묻나 ⑤ 미국판·영국판 도움말 문구 차이(광고 표시) |
| 차별점 | ① IPTC 어휘 20개를 스크립트로 받아 생성형 AI 관련 용어와 이름('Created using Generative AI'·'Edited using Generative AI'·'Composite including generative AI elements')을 표로, Pinterest는 어느 값으로 라벨을 붙이는지 밝히지 않음 ② 편집 앱별 표시(문서 근거) ③ **직접 시험**: 같은 그림에 Digital Source Type만 다르게 넣은 3장을 IPTC 도구·Apple 확인 페이지에 올림 + 이 글 대표 그림(무료 오픈 모델로 만든 AI 그림)에 표시가 있는지 ④ 이의 제기 양식 첫 단계(로그인 없이, 'Non-user' 안내)·운영자가 요구한 정보·창작자 FAQ '승인되면 몇 분 안에' ⑤ 창작자 포럼 오탐 사례는 '사용자 보고'로만 |
| 내부 링크 계획 | 나가는 링크: 허브 `turn-off-ai-features`, `pinterest-turn-off-ai`(see fewer·학습 끄기), `check-if-image-is-ai-generated`(C2PA·SynthID 확인), `turn-off-gemini-in-google-photos`(Magic Eraser 등 Google Photos AI), `turn-off-apple-intelligence-iphone`(Clean Up). 받는 링크: **색인된 `check-if-image-is-ai-generated`**(소셜 미디어 메타데이터 FAQ 근처 1문장), `pinterest-turn-off-ai` 'How Pinterest decides a Pin is AI' 절 끝 1문장, 허브 요약 표 Pinterest 행 아래 |
| 개요 | 대표 이미지 → 첫 문단(답: 'AI modified'는 Pinterest가 그림이 생성형 AI로 만들어졌거나 고쳐졌을 수 있다고 본 표시, 생성·편집 구분 없음, 세 가지 근거) → 확인 범위 → 행동 링크 → 요약 표(근거별: 무엇·누가·확인법·고치는 법) → `## What does AI modified mean on Pinterest?` → `## What in your file can trigger the label` → `## Which phone and app edits leave an AI tag` → `## How to check your image before you pin it` → `## Why a real photo can get the AI modified label` → `## Can you remove or hide the AI modified label?` → `## How to appeal a wrong AI modified label` → `## What the label changes for viewers and creators` → `## What to do in your situation` → `## How we checked` → `## FAQ` |
| 이미지 | 대표: 둥근 코르크판에 압정 2개로 꽂힌 빈 사진 카드, 카드 왼쪽 아래에 매단 작은 빈 꼬리표(반짝이 별), 앞에 돋보기, 카드 뒤 반투명 얇은 판 3장(숨은 파일 정보). 연한 라벤더 배경·머스터드 옐로·틸, 오른쪽에서 본 아이소메트릭(최근: 피치 아이소메트릭 왼쪽·아쿠아 3/4·세이지 정면). 본문: 그래픽 2(IPTC 값 → 하나의 라벨 / 앱별 AI 표시) + 캡처 3(IPTC Get Photo Metadata 결과·Apple 확인 페이지 'No metadata detected'·이의 제기 양식 첫 단계) |

## 1차 출처 (사본, 2026-12-25 UTC)

help.pinterest.com은 세션 130처럼 curl 원문의 `<article>`을 추출(`curl_text.py`). 12-21 사본(`../pinterest-turn-off-ai/`)과 diff: Gen AI labels·AI at Pinterest·See fewer AI Pins·Tune your home feed·뉴스룸 2편 **모두 같음**. 영국판 Gen AI labels(`en-gb`)는 광고 표시 문단이 옛 문구('may be modified with AI if Pinterest's systems flagged the content')로 미국판과 다름

| 파일 | 원본 | 비고 |
| --- | --- | --- |
| `source-help-gen-ai-labels.txt` | help.pinterest.com/en/article/gen-ai-labels | 미국판 |
| `source-help-gen-ai-labels-en-gb.txt` | help.pinterest.com/en-gb/article/gen-ai-labels | 영국판(광고 문단 다름) |
| `source-help-ai-at-pinterest.txt` | help.pinterest.com/en/article/ai-at-pinterest | 'Generative AI and labeling' 절 |
| `source-help-see-fewer-ai-pins.txt`·`source-help-tune-your-home-feed.txt` | 도움말 2쪽 | see fewer |
| `source-help-contact-gen-ai-appeal.txt` | help.pinterest.com/en/contact?appeals=gen_ai_appeal | Playwright `appeal-form.cjs`, 로그인 없이 'Appeal a Gen AI label' 양식 첫 절. 입력·제출하지 않음, 다음 절은 DOM에 없음(`appeal-hidden.cjs`) |
| `source-create-pinterest-ai.txt` | create.pinterest.com/product-features/pinterest-ai/ | 창작자 사이트 FAQ |
| `source-newsroom-gen-ai-labels-2025-04.txt`·`source-newsroom-gen-ai-controls-2025-10.txt` | 뉴스룸 2025-04-30·2025-10-16 | |
| `source-pbc-thread-33108-illustrators.txt`·`source-pbc-thread-39690-pizza.txt` | community.pinterest.biz 글타래 2개 | 공개 JSON(`pbc_thread.py`). 사용자 보고 + Pinterest 운영자 답 |
| `source-iptc-digitalsourcetype.txt` | cv.iptc.org/newscodes/digitalsourcetype (JSON) | `iptc_vocab.py`, 용어 20개, dateReleased 2024-10-23, CC BY 4.0 |
| `source-gphotos-16496549-how-made.txt`·`source-gphotos-15532903-info-stored.txt` | Google Photos 도움말 2쪽 | `curl_help.py` |
| `source-google-blog-ai-editing-transparency.txt` | blog.google 2024-10-24 | |
| `source-apple-149520-synthid.txt` | support.apple.com/en-us/149520 | 'About watermarks and metadata…', Published 2026-12-14 (`render-main.cjs`) |
| `source-apple-ml-signed-metadata.txt` | machinelearning.apple.com/apple-intelligence-signed-image-metadata | Apple 확인 페이지 |
| `source-apple-mac-photos-clean-up.txt` | Mac Photos 사용 설명서 Clean Up | macOS 27.2 SynthID 문장 |
| `source-apple-security-releases.txt` | support.apple.com/en-us/100100 | iOS 27.3.1 2026-12-21 → 27.3 배포됨 |
| `source-samsung-ca-generative-edit.txt` | samsung.com/ca 생성형 편집 도움말 | 미국판 같은 주소 404 |
| `source-samsung-us-s25-available.txt` | news.samsung.com/us Galaxy S25 판매 시작 | Content Credentials 문장 |

## 직접 시험 (2026-12-25 UTC)

- 시험 그림 3장(`fixtures/`, `make_fixtures.py`): PIL로 그린 같은 풍경 1200×800 JPEG에 exiftool 12.76으로 `XMP-iptcExt:DigitalSourceType`만 다르게 — 없음 / `compositeWithTrainedAlgorithmicMedia` / `trainedAlgorithmicMedia` (측정 보조, 독자 방법 아님)
- **IPTC Get Photo Metadata**(getpmd.iptc.org, 2025.1, Option B 업로드, `getpmd.cjs`): 태그 없는 파일은 Digital Source Type 줄 없음, 나머지 두 장은 `Digital Source Type {XMP}` 줄에 URI 그대로 표시(이름으로 풀어 주지 않음) → `results/getpmd-*.txt`·`screens/getpmd-*.png`
- **Apple 확인 페이지**(machinelearning.apple.com, `apple-viewer.cjs`): 태그 없는 파일·`compositeWithTrainedAlgorithmicMedia` 파일 모두 'No metadata detected' → Apple 서명 메타데이터만 읽고 일반 IPTC 표시는 보여 주지 않음 → `results/apple-viewer-*.txt`
- **이 글 대표 그림**(Z-Image-Turbo Q8_0, stable-diffusion.cpp master-987-a77d362가 쓴 원본 PNG 1280×720, 1,083,509바이트): exiftool 12.76로 보면 PNG 글자 칸 `Parameters`(프롬프트)뿐이고 XMP·IPTC·Exif 없음, IPTC Get Photo Metadata도 IPTC 필드 0개 → `results/exiftool-hero-raw-sdcpp.txt`·`results/getpmd-hero-raw-sdcpp.txt` (발행본 WebP는 `hero_image.py`가 PIL로 다시 저장해 메타데이터 없음)

## 사실 확인

| 주장 (본문) | 출처 사본 | 확인 방법 |
| --- | --- | --- |
| 'AI modified' = Pinterest 시스템이 생성형 AI로 생성·편집됐을 수 있다고 본 이미지 Pin, 생성·편집 같은 라벨 | `source-create-pinterest-ai.txt`(What does the GenAI label mean?)·`source-help-gen-ai-labels.txt` | 인용 대조. 완전 생성 전용 라벨은 도움말 4쪽·창작자 FAQ·뉴스룸 2편 어디에도 없음 |
| 근거 3가지: IPTC 메타데이터·분류기('even if the content doesn't have obvious markers')·올린 사람 표시 | `source-help-gen-ai-labels.txt`·`source-help-ai-at-pinterest.txt` | 인용 대조 |
| close-up 왼쪽 아래, 이미지 Pin, 광고는 ⋯ 상세·광고 문구 3가지·미국·캐나다 How this ad was made → AI Content Check | `source-help-gen-ai-labels.txt` | 인용 대조 |
| 영국판 광고 문단은 옛 문구('may be modified with AI if Pinterest's systems flagged the content'), 미국판만 'voice' | `source-help-gen-ai-labels-en-gb.txt` vs 미국판 | diff |
| 2025-04-30 전 세계 배포·몇 달 시험·'these systems aren't perfect'·이의 제기 같은 때 | `source-newsroom-gen-ai-labels-2025-04.txt` | 인용 대조 |
| 2025-10-16 'more noticeable over the coming weeks, as we ramp up our detection tools', see fewer는 'eligible image Pins' | `source-newsroom-gen-ai-controls-2025-10.txt` | 인용 대조 |
| IPTC Digital Source Type 20개, dateReleased 2024-10-23, 이름에 Generative AI가 든 것 3개(trainedAlgorithmicMedia·compositeWithTrainedAlgorithmicMedia·compositeSynthetic), composite·virtualRecording 2개는 AI일 수도, 나머지 15개 | `source-iptc-digitalsourcetype.txt` | `iptc_vocab.py` 개수 + prefLabel·정의 문자열 대조 (prefLabel에 'generative ai' 3개) |
| Pinterest는 어느 IPTC 값으로 라벨을 붙이는지 밝히지 않음 | Pinterest 사본 전부 | 'trainedAlgorithmicMedia' 등 값 이름 0건 grep |
| Google Photos Magic Editor·Magic Eraser·Zoom Enhance → IPTC 메타데이터, Best Take·Add Me도 IPTC(비생성형 합성) | `source-google-blog-ai-editing-transparency.txt` (2024-10-24) | 인용 대조 |
| Google Photos AI 편집 저장 시 Content Credentials 추가(Android·iOS), About > How this was made | `source-gphotos-16496549-how-made.txt` | 문자열 대조 |
| 'Note that IPTC metadata can be modified.' | `source-gphotos-15532903-info-stored.txt` | 인용 대조 |
| Apple: Clean Up·Extend·Spatial Reframing·Image Playground·Image Wand, iOS 27.2 SynthID, 27.3 서명 메타데이터 'in addition to IPTC metadata', 2026-12-14 게시 | `source-apple-149520-synthid.txt` | 인용 대조. (iPhone 사용 설명서는 'Reframe'으로 적음 — `turn-off-apple-intelligence-iphone` 10-27 기록, 본문은 149520 이름) |
| iOS 27.3.1 2026-12-21 | `source-apple-security-releases.txt` | 표 첫 행 |
| Apple 확인 페이지: 브라우저 안에서만 확인·업로드 안 함 | `source-apple-ml-signed-metadata.txt` | 문자열 대조 |
| Samsung 생성형 편집 'include an AI watermark in the bottom-left corner' | `source-samsung-ca-generative-edit.txt` (미국판 같은 주소 404) | 인용 대조 |
| Galaxy S25 첫 Content Credentials 지원 스마트폰 라인업 | `source-samsung-us-s25-available.txt` | 문자열 대조 |
| Pinterest가 SynthID·Content Credentials를 읽는지는 문서에 없음 | Pinterest 사본 전부 | 'SynthID'·'C2PA'·'Content Credentials' 0건 grep |
| Get IPTC Photo Metadata Option B → 'Get Photo Metadata of Local Image', 결과에 값 있는 필드만, URI 그대로, 'Uploaded local files are not displayed' | `results/getpmd-*.txt`·`screens/getpmd-*.png` + 페이지 HTML | 직접 시험 3장 |
| Apple 확인 페이지: IPTC 태그 파일도 'No metadata detected' + 안내 문장 | `results/apple-viewer-*.txt` | 직접 시험 2장 |
| 라벨 숨기는 설정 없음, 이의 승인 뒤 'a matter of a few minutes' | `source-create-pinterest-ai.txt`·Pinterest 사본 전부 | 인용 대조 + 숨기기 설정 문장 0건 |
| 이의 양식: Topic 'Appeal a Gen AI label', About you(이름·성·Username 'Non-user'·이메일·접근 여부) → Describe the issue → Additional information, 로그인 없이 열림 | `source-help-contact-gen-ai-appeal.txt`·`screens/appeal-form-raw.png` | Playwright 렌더링(입력·제출 안 함) |
| 포럼: 일러스트레이터(Illustrator 벡터)·음식 계정(Canva 크기 조정·글자) 오탐 보고, 운영자 답은 지원 티켓 링크, 티켓에 이름·사용자 이름·이메일·문제 설명·기기 종류·오류 메시지 | `source-pbc-thread-33108-illustrators.txt`·`source-pbc-thread-39690-pizza.txt` | 문자열 대조(사용자 보고로만 씀) |
| 커뮤니티 가이드라인 'apply to all forms of content, including content created using Gen AI tools' | `source-help-ai-at-pinterest.txt` | 인용 대조 |
| 노출 영향: 창작자 FAQ는 'prioritize content that is inspirational, actionable'·'still learning how to detect this content'만 | `source-create-pinterest-ai.txt` | 인용 대조 |
| 무료 AI 모델(Z-Image-Turbo·stable-diffusion.cpp) 원본 PNG에 IPTC 필드 없음, 글자는 프롬프트뿐 | `results/exiftool-hero-raw-sdcpp.txt`·`results/getpmd-hero-raw-sdcpp.txt` | 직접 시험 |
| 영상 라벨 언급 없음 | Pinterest 사본 전부 | 'video' grep — 라벨 문맥 0건 |

본문 큰따옴표 인용문 29개는 `quote_check.py`(사본 + `results/*.txt`)로 대조 — 모두 일치. 직접 쓴 따옴표 표현 2개('AI was probably…')는 따옴표를 뺌.
