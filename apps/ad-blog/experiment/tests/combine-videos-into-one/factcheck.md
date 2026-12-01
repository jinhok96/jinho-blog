# combine-videos-into-one 사실 확인표

- 검증 유형 (가설 H3): **검증형** — 무료 데스크톱 앱 2개와 웹 도구 4곳으로 같은 시험 클립을 직접 합치고 결과 파일을 원본 프레임·소리와 대조
- 주 검색어 (가설 H6): `combine videos into one` — 브리프 주 검색어

## 작성 전 브리프 (2026-12-01 UTC, 세션 108 일반 세션)

| 항목 | 내용 |
| --- | --- |
| 클러스터·역할 | `photo-video` (우선순위 2) 상시 글, 검색형. 카테고리 `software` |
| 주 검색어 | `combine videos into one` — `demand_check.py suggest` 2026-12-01: **Google·Bing·YouTube 3곳**. 하위 24개: `… free`·`… online free`(Google·Bing), `… iphone`·`… mac`·`… android`·`… vlc`(Google), `… windows 11`·`… file`(Bing), `combine two videos into one`·`combine multiple videos into one`(YouTube). backlog 후보의 `merge videos without losing quality`는 Google·Bing 2곳(YouTube는 `merge video without losing quality`)이라 소제목·설명으로. `combine videos on iphone`도 3곳이지만 iPhone 앱은 컨테이너에서 실행할 수 없어 소제목(세션 104·107 선례). Trends 3개월(미국, 기준 `remove background` 32.2): `combine videos` 1.2 · `remove audio from video` 0.3 · `combine videos into one` 0.0 · `merge videos without losing quality` 0.0 → 롱테일 |
| 하위 검색어 | merge videos without losing quality · combine videos into one online free · can you merge videos with vlc / combine videos into one vlc · combine videos on iphone · combine videos into one mac · combine videos windows 11 · merge videos online without watermark |
| 검색 의도 | 정보형(How-to) + 비교형(어느 무료 도구) |
| 채널 | 검색형 |
| 상위 결과 (WebSearch 2026-12-01 `combine videos into one`, `merge videos without losing quality free`) | 공식 문서: Microsoft Clipchamp 'How to combine videos'(같은 글 지역판 4개). 업체·도구 페이지: Adobe(combine mp4), Kapwing, VEED, WeVideo, invideo, Wyzowl, uscreen(블로그 '9 ways'), HubSpot KB, Cloudinary(개발자 글·도구), Descript·Filmora·VideoProc·MiniTool·Riverside(자사 도구 소개), ezgif 도구 페이지, Microsoft Tech Community 포럼 1건. **공통**: 타임라인에 놓고 내보내기, "no quality loss" 주장. **빠진 것**: 결과 파일을 원본과 비교한 글 없음 — 해상도·프레임 속도가 바뀌는지, 소리가 이음매에서 밀리는지, 세로 클립이 어떻게 들어가는지, VLC로 정말 합쳐지는지 |
| 차별점 | 같은 휴대폰식 설정의 클립 3개(H.264 1920×800 24fps + AAC)와 iPhone식 세로 HEVC .mov를 무료 도구 6개로 합쳐 프레임 MD5·PSNR·SSIM·해상도·fps·이음매 소리 시작 위치·태그를 원본과 대조. **LosslessCut만 960/960프레임 그대로**, 대신 이음매마다 소리가 약 23 ms씩 늦어짐(클립 10개 합치면 마지막 클립 233 ms). **ezgif만 웹에서 1920×800·24fps 유지**(PSNR 43.4 dB), 단 업로드 뒤 순서를 1·3·2로 바꿔 보여 줌(3회 모두). 123apps 무료 1728×720·30fps, Cloudinary 기본 1280×720으로 양옆 자름, Rotato 1280×720 검은 띠·30fps·위치 태그 남김. 세로 클립: LosslessCut 경고 뒤 화면 빠짐(20초 정지 화면), 123apps 늘림, Cloudinary 가운데만 잘라 확대, ezgif·Rotato 바로 세워 검은 띠. **VLC 3.0.20 Convert/Save는 파일마다 따로 변환**(합치지 않음) |
| 내부 링크 계획 | 나가는 링크: 허브 `free-image-converter-photo-tools`, `trim-video-without-losing-quality`(복사 방식·LosslessCut), `convert-iphone-video-to-mp4`(iPhone .mov를 먼저 MP4로 맞추기), `rotate-video-without-losing-quality`(세로 회전 표시), `compress-video-for-discord-email`(합친 파일 크기 줄이기), `remove-metadata-from-photos`(위치 태그). 받는 링크: **색인된 `convert-heic-to-jpg-free`**(iPhone 영상 문단, 링크 3 → 4개), 허브 요약 표 1행, `trim-video-without-losing-quality` LosslessCut 문단 1문장 |
| 개요 | 첫 문단(결론·측정 범위) → 요약 표 → Can you combine videos without losing quality? → Which free tools kept the original quality?(결과 표) → How to combine videos in LosslessCut → Why the sound drifts after many joins → Combine videos online with ezgif → What happens when you mix a vertical and a horizontal clip → Does VLC combine videos into one? → Combine videos on iPhone, Mac, Windows or Android → Other tools we looked at → How we tested → Which method should you use? |
| 이미지 | 대표: 둥근 필름 띠 두 개가 받침 위에서 끝과 끝이 이어지고 이음매에 작은 빛나는 클립, 오른쪽에 세 번째 짧은 필름 띠(연한 피치 배경, 틸·딥 인디고, 정면). 본문: 결과 표 그래픽(해상도·fps·같은 프레임), LosslessCut 합치기 창 + 주석, 이음매 소리 어긋남 그래프(클립 10개), ezgif 업로드 뒤 순서 1·3·2 화면 + 주석, 세로 클립 4가지 처리 비교 그림, VLC 여러 파일 Convert 창 + 주석 |

## 측정 환경

- 측정일: 2026-12-01 UTC 17:39~18:14 (세션 108, 2026-12-02 KST). 대표 이미지 생성(17:29~ UTC)과 겹침 → 처리 시간은 비교에 쓰지 않음
- 원본: Tears of Steel 1080p(CC BY 3.0 Blender Foundation, `https://download.blender.org/demo/movies/ToS/tears_of_steel_1080p.mov.zip`, 583,774,281 B) → `make_clips.sh`
  - **같은 설정 클립 3개**(같은 휴대폰으로 찍은 클립처럼): `clip1.mp4` 3:00~3:15(14,090,654 B, MD5 `ed61931f0fb20367d28db83496f8c6f4`), `clip2.mp4` 3:30~3:45(17,774,210 B, `71101c5aa0adc84b1b28c2d2816137c1`), `clip3.mp4` 4:00~4:10(8,153,382 B, `6f7e08f81b679a6ad1e7341200a722c1`). 모두 H.264 High CRF 18 1920×800 24fps(키프레임 2초) + AAC LC 192k 44.1 kHz 스테레오, 프레임 360·360·240, `creation_time`(15:30·15:32·15:35Z)·`location` +40.6892-074.0445/
  - **세로 iPhone식** `portrait.mov`(11,541,125 B, MD5 `f17e47407745f57de0eb21fd5934caf5` — 세션 104·107과 같음): HEVC 1920×800 저장 + 회전 표시 −90°(재생 때 800×1920) + AAC, 480프레임 20초, Apple 날짜·위치·제조사 태그
  - 실제 휴대폰 영상이 아님(휴대폰 파일의 저장 방식을 흉내 낸 시험 파일). **시험 클립은 2.4:1 와이드**(대부분 휴대폰 가로 영상은 16:9)
  - 시나리오: ① 같은 설정 3개(clip1·2·3, 40초 960프레임) ② 가로 + 세로 섞음(clip1 + portrait.mov, 35초 840프레임) ③ LosslessCut만 같은 설정 10개(clip1·2·3을 반복 복사, 135초 3,240프레임)
- 데스크톱 앱 (Xvfb 1366×900, LosslessCut은 CDP로 화면 버튼 클릭, VLC는 xdotool, 캡처 ImageMagick `import`)
  - LosslessCut **3.70.0** Linux AppImage(`https://github.com/mifi/lossless-cut/releases/download/v3.70.0/LosslessCut-linux-x86_64.AppImage`, SHA-256 `98360f3cc3f5f7a2302876eb237447150d961acf67ba7f999dea6d4a11501320` — 세션 103·104·107 기록값과 `sha256sum -c` OK), `--appimage-extract` 뒤 `--no-sandbox --disable-gpu`. 파일 여러 개를 열면 왼쪽 Batch file list → **Merge/concatenate files** 버튼 → 창 기본값 → **Merge files**. 사이트 최신판 3.70.2(2026-10-28, `source-losslesscut-app.txt`)
  - VLC 3.0.20 (Ubuntu 24.04 `3.0.20-3build6`, 일반 사용자 `tester`, `--aout=dummy`): **Media > Convert / Save… > Add…**로 클립 3개 → **Convert / Save** → 기본 프로필 'Video - H.264 + MP3 (MP4)' + 'Append -converted to filename' → Start
- 웹 도구: Playwright Chromium(headless, Linux), 로그인 없음, 기본 설정
  - ezgif.com/merge-videos(`web_ezgif_merge.cjs`, 서버 처리 기본값. 'Local processing' 안 씀), online-video-cutter.com/merge-videos = 123apps Merge Videos(`web_123apps_merge.cjs`, Export 기본 720p), cloudinary.com/tools/merge-videos(`web_cloudinary_merge.cjs`, 기본값: 전환 None(Cut)·해상도 720p (1280x720)·비율 Original·MP4·품질 Auto), tools.rotato.app/merge(`web_rotato_merge.cjs`, '100% private, on-device processing')
- 측정 보조: ffprobe/ffmpeg 6.1.1. `analyze.py`(→ `results.jsonl`: 재생 화면 기준 디코딩 프레임 MD5를 원본 클립 순서와 비교, 해상도·fps·코덱·태그, 클립마다 처음 2초 소리가 결과에서 시작하는 위치를 교차 상관으로 찾아 그 클립 첫 프레임 표시 시각과의 차이), `quality.py`(→ `quality.jsonl`: 원본을 같은 순서로 이은 프레임과 PSNR·SSIM, 해상도·fps가 다르면 원본 크기·속도로 맞추고 검은 띠는 잘라 비교), `frame_shot.cjs`(Chromium `<video>` 재생 화면 캡처)
  - 기준 확인: `clip1.mp4`를 자기 자신과 비교 → 소리 차이 0.0 ms·샘플 100% 같음(`results.jsonl` 'check: clip1 alone'), LosslessCut 결과 PSNR inf·SSIM 1.0(`quality.jsonl` 'check')

## 결과

### ① 같은 설정 클립 3개 (원본 합계 40,018,246 B, 960프레임)

| 도구·설정 | 크기(B) | 해상도·fps | 같은 프레임 | PSNR·SSIM | 소리(코덱) | 이음매 소리 어긋남(클립 1·2·3) | 날짜·위치 태그 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| LosslessCut 3.70.0 Merge files 기본 | 40,016,119 | 1920×800·24 | **960/960(자리까지)** | inf·1.0 | AAC 그대로 | **+0.2·+23.5·+46.8 ms** | 없음(기본). 'Preserve original metadata when merging' 켜면 clip1 날짜·위치(패킷은 같음) |
| ezgif Merge videos 기본(서버) | 20,214,342 / 순서 고친 뒤 20,217,213 | **1920×800·24** | 0 | **43.38 dB·0.984** (최저 38.65) | MP3 128k 48 kHz | +0.4·+0.4·+0.4 ms | 없음(`encoder` ezgif.com) |
| 123apps Merge Videos 무료 Export 720p | 17,774,887 | **1728×720·30** | 0 | 32.68 dB·0.958 (원본 크기·24fps로 맞춘 값, 참고) | AAC 128k | 0·0·0 ms | 없음 |
| Cloudinary Merge Videos 기본 | 7,796,810 | **1280×720·24, 양옆 잘림**(URL `w_1280,h_720,c_fill`) | 0 | - (잘라서 비교 안 함) | AAC 128k | +4.8·+4.9·+5.0 ms(일정) | 없음 |
| Rotato Video merger 기본 | 9,536,536 | **1280×720·30, 그림 1280×532 + 위아래 검은 띠** | 0 | 33.92 dB·0.940 (그림 부분) | AAC 128k 48 kHz | 0·+0.1·+0.2 ms | **위치 남음**(`location`) |
| VLC 3.0.20 Convert/Save, 파일 3개 | - | - | - | - | - | - | - |

- VLC: 결과 파일 이름이 클립마다 따로 정해짐 — 로그 `cannot create /tmp/cv/clips/clip1-converted.mp4`·`clip2-converted.mp4`·`clip3-converted.mp4`(시험 폴더가 시험 사용자에게 읽기 전용이라 쓰기 실패, `vlc-convert-multiple.log`). Convert 창의 Destination file 칸은 'Multiple Files Selected.'로 고정(한 파일 이름을 줄 수 없음, `screens` 원본 `vlc-convert-dialog.png`) → **하나로 합치지 않고 파일마다 변환**
- **ezgif 순서**: 업로드한 순서 clip1·clip2·clip3 → 업로드 뒤 화면 순서 **clip1·clip3·clip2**(3회 모두: 1회차 화면 `ezgif-same-form.webp`, 2회차 결과 파일이 1회차와 바이트까지 같음 `cmp`, 3회차 `web-runs.jsonl` listed). 그대로 합친 1회차 결과는 프레임·소리 모두 1·3·2 순서(1·3·2 기준 PSNR 43.38, 1·2·3 기준 14.73 — `quality.jsonl`). 썸네일을 끌어 1·2·3으로 고친 3회차가 위 표 값. 원인은 확인 못 함(클립 3이 가장 작은 파일). Rotato 페이지는 "automatically sorts them by name"이라고 적음(이번 이름 순서와 같아 그대로)
- **LosslessCut 소리 어긋남**: 결과 파일의 소리 트랙이 영상보다 0.0776초 김(40.0776 vs 40.0). 클립마다 소리 앞쪽 인코더 지연(1,024샘플 = 23.2 ms)을 원본은 편집 목록으로 숨기는데, 이어 붙이면 둘째 클립부터 그 지연이 그대로 재생됨 → 클립 하나 지날 때마다 소리가 약 23 ms씩 늦어짐. 클립 10개(③): 마지막 클립 **+233.11 ms**, 영상 3,240프레임은 자리까지 모두 같음(`results.jsonl`. 'duplicated'·'missing' 값은 같은 클립을 반복해 MD5가 겹친 탓이라 보지 않음). 10초 클립 뒤는 +31 ms(끝의 AAC 프레임 반올림 7.7 ms가 더해짐)
- 소리 어긋남 값의 기준: 그 클립의 첫 프레임이 결과에서 표시되는 시각(ffprobe best_effort_timestamp)과 그 클립 처음 2초 소리가 결과에서 시작하는 시각의 차이. 양수 = 소리가 늦음

### ② 가로 clip1 + 세로 portrait.mov (840프레임, 35초)

| 도구 | 결과 | 세로 클립이 보이는 모양 (25초 재생 화면, `frame_shot.cjs`) |
| --- | --- | --- |
| LosslessCut | 창에 경고 'A mismatch was detected in at least one file. You may proceed, but the resulting file might not be playable.'(세로 파일 옆 주황 삼각형 'Mismatches detected') → Merge files 그대로 → 14,592,881 B, 영상 패킷 360개뿐(머리글은 840프레임) | **세로 클립 화면 없음**: 15초부터 clip1 마지막 장면이 멈춘 채 20초 동안 세로 클립 소리만 재생(25초·33초 화면 동일) |
| ezgif | 1920×800·24, 7,898,089 B | 바로 세워 가운데 약 333 px 폭(cropdetect 332) + 좌우 검은 띠 |
| 123apps | 1728×720·30, 10,636,466 B | **가로 틀에 맞게 늘려 찌그러짐**(검은 띠 없음, cropdetect 1728:720) |
| Cloudinary | 1280×720·24, 4,682,183 B, URL `c_fill` | **가운데 가로 띠만 잘라 확대**(검은 띠 없음) |
| Rotato | 1280×720·30, 4,084,960 B | 바로 세워 가운데 300 px 폭 + 좌우 검은 띠, 위치 태그 남음 |

- 세 도구(ezgif·123apps·Rotato) 모두 소리 이음매 0~0.4 ms, Cloudinary +4.9 ms

### 처리 정보 (`web-runs.jsonl`, 처리 시간은 대표 이미지 생성과 겹쳐 비교에 쓰지 않음)

- ezgif: 업로드 6~8초, 합치기 9~10초. 결과 페이지 'File size: 19.28MiB, width: 1920px, height: 800px … length: 00:00:40.00'
- 123apps: Export 창 선택지 480p·**720p(기본)**·1080p(다이아몬드 표시 = 유료, `screens` 원본 `123-same-export.png`), 결과 이름 'clip1 (online-video-cutter.com).mp4'
- Cloudinary: 타임라인에 'clip1 1920x800 … portrait 800x1920', 결과는 브라우저 blob으로 받음
- Rotato: 처리 108초(3개)·73초(섞음), 1 MB 넘는 POST/PUT 요청 없음(업로드 안 함과 일치, 페이지 문구 '100% private, on-device processing'), 결과 이름 'merged_video.mp4'

## 사실 확인

| 주장 | 출처·근거 | 확인 방법 |
| --- | --- | --- |
| LosslessCut은 무료·오픈 소스, Windows 10·11·macOS 13 이상·Linux, 최신판 3.70.2(2026-10-28), 앱 스토어판은 유료 | [losslesscut.app](https://losslesscut.app/) | `source-losslesscut-app.txt` 15·16·77·78·87행 |
| LosslessCut Merge 창 문구: 'Make sure all files are of the exact same codecs & codec parameters (fps, resolution, etc).', 섞이면 'A mismatch was detected …' | 직접 실행 화면 | `screens` 원본 `llc-merge-dialog.png`·`llc-mixed-dialog.png`, CDP 본문 |
| LosslessCut Merge 옵션 6개, 기본 모두 꺼짐('Preserve original metadata when merging (slow)' 포함) | 직접 실행 화면 | `llc-merge-options.png` |
| LosslessCut이 실행한 명령(복사 `-c copy`, 메타데이터 옵션 켜면 `-map_metadata 1`) | 직접 실행 로그 | `losslesscut-ffmpeg-commands.txt` |
| ezgif: 'Max total file size: 200MB', 'no watermarks, no quality loss', 'different resolutions, codecs', 업로드 파일 1시간 뒤 삭제 | [ezgif Merge videos](https://ezgif.com/merge-videos) | `source-ezgif-merge-videos.txt` 51·64·66·74행 |
| 123apps: 다른 형식·비율·크기 섞어 합치기 가능, 'use Transform to get rid of black bars' | [123apps Merge Videos](https://online-video-cutter.com/merge-videos) | `source-123apps-merge-videos.txt` |
| Rotato: 'FREE · PRIVATE · NO SIGNUP', '100% private, on-device processing', 'automatically sorts them by name' | [Rotato Video merger](https://tools.rotato.app/merge) | `source-rotato-merge.txt` 16·24·109행 |
| Cloudinary 도구 기본값(720p·Original·Auto) | [Cloudinary Merge Videos](https://cloudinary.com/tools/merge-videos) | 직접 실행 `web-runs.jsonl` settings, `source-cloudinary-merge-videos.txt` |
| Windows: Clipchamp에서 클립을 같은 트랙에 나란히 놓고 Export | [Microsoft Clipchamp: How to combine videos](https://support.microsoft.com/en-us/clipchamp/how-to-combine-videos) | `source-microsoft-clipchamp-combine.txt` |
| Clipchamp 내보내기 480p·720p·1080p·4K, 무료 요금제에서 유료 기능을 쓰면 다이아몬드 표시 | [Exporting and saving a video in Clipchamp](https://support.microsoft.com/en-us/clipchamp/exporting-and-saving-a-video-in-clipchamp) | `source-microsoft-clipchamp-export.txt` 41~52행 |
| Mac: QuickTime Player **View > Show Clips** → 아무것도 선택하지 않고 **Edit > Add Clip to End** → 파일 고르고 'Choose media' | [QuickTime Player User Guide](https://support.apple.com/guide/quicktime-player/qtp00386594f/mac) | `source-apple-quicktime-add-clip.txt` 46·50·56행 |
| iPhone: iMovie 타임라인에서 재생 헤드 위치 → **Add Media > Video**, 새 클립은 재생 헤드에 가까운 클립 앞이나 뒤 | [iMovie for iPhone User Guide](https://support.apple.com/guide/imovie-iphone/knac787725/ios) | `source-apple-imovie-iphone-add-clips.txt` 44·46·48행 |
| Google Photos 웹: 영화(movies) 대신 하이라이트 동영상, **Create > Highlight video > Create your own video** | [Google Photos Help 6128862](https://support.google.com/photos/answer/6128862?hl=en) | `source-google-photos-creations.txt` 26·44행 |
| 측정값 전부 | 직접 측정 | `results.jsonl`·`quality.jsonl`·`web-runs.jsonl`, 스크립트 `analyze.py`·`quality.py`·`web_*.cjs` |
| Tears of Steel CC BY 3.0 | https://mango.blender.org/sharing/ (`trim-video-without-losing-quality` 글과 같은 표기) | 기존 글 표기 |

## 쓰지 않은 것

- Clideo Merge video: 렌더링 본문 337자(내용 없음), 세션 104에 결과 내려받기 403 → 시험하지 않음
- Kapwing·VEED·Canva·Adobe Express·CapCut: 로그인·앱 설치가 필요하거나 무료판 워터마크(세션에서 확인 안 함) → 글에 이름만 쓰지 않음
- ezgif 'Local processing': 세션 107에서 400초 안에 끝나지 않음 → 이번에는 서버 처리 기본값만
- 처리 시간: 대표 이미지 생성과 겹쳐 비교하지 않음
