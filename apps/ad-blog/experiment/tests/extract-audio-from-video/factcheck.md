# extract-audio-from-video 사실 확인표

- 검증 유형 (가설 H3): **검증형** — 무료 데스크톱 앱 3개와 웹 도구 4곳을 컨테이너에서 직접 실행해 뽑은 소리 파일을 원본 소리 트랙과 패킷·샘플 단위로 비교
- 주 검색어 (가설 H6): `extract audio from video` — 브리프 주 검색어

## 작성 전 브리프 (2026-11-29 UTC, 세션 107 일반 세션)

| 항목 | 내용 |
| --- | --- |
| 클러스터·역할 | `photo-video` (우선순위 2) 상시 글, 검색형. 카테고리 `software` |
| 주 검색어 | `extract audio from video` — `demand_check.py suggest` 2026-11-29: **Google·Bing·YouTube 3곳**. 하위 18개: `… android`·`… capcut`·`… iphone`(Google·YouTube), `… file`·`… free`·`… link`·`… online`(Google·Bing), `… vlc`(Bing·YouTube), `… canva`·`… mac`·`… online free` 등 1곳. 더 구체적인 3곳 변형은 `how to extract audio from video on iphone`(Google·Bing·YouTube)이지만 iPhone 앱은 컨테이너에서 실행할 수 없어 세션 104(`remove-audio-from-video`) 선례대로 소제목으로. `extract audio from mp4`도 3곳이지만 Trends 0.0. Trends 3개월(미국, 기준 `remove background` 평균 31.1): `extract audio from video` 평균 0.5·최근 1.0 > `remove audio from video` 0.2 > `extract audio from mp4` 0.0 |
| 하위 검색어 | extract audio from video without quality loss(Google) · extract audio from video vlc · extract audio from mp4 audacity(Google·Bing) · extract audio from video online free · how to extract audio from video on iphone · extract audio from video mac · extract audio from video no sign up(Google) |
| 검색 의도 | 정보형(How-to) + 비교형(어느 무료 도구) |
| 채널 | 검색형 |
| 상위 결과 (WebSearch 2026-11-29 `extract audio from video`, `how to extract audio from video without losing quality free`) | 업체·도구 페이지: Adobe(Creative Cloud), Riverside·Descript(업체 블로그), Mubert·MindStudio·CapCut·GoTranscript(도구), Wondershare·Movavi·Bandicam(업체 블로그), FFmpeg 개발자 글(mux·Cloudinary·Baeldung·Gumlet, 명령줄), videohelp Pazera(Windows 앱 목록), Microsoft Tech Community 포럼 1건. **공통**: 자기 도구 안내, 'no quality loss' 주장, 개발자 글은 `-c copy`. **빠진 것**: 비개발자 도구가 실제로 원본 소리를 그대로 옮기는지·MP3 기본 비트레이트·싱크(앞부분 잘림)·**촬영 위치·날짜 태그가 소리 파일에 따라가는지**를 잰 글이 없음 |
| 차별점 | 같은 시험 영상 2개(세션 104와 MD5가 같은 가로 H.264 MP4·iPhone식 세로 HEVC .mov, 촬영 날짜·위치 태그)를 무료 도구 7개·9가지 설정(+ 123apps M4A·Audacity WAV·ezgif 320k)으로 처리해 패킷 MD5·디코딩 샘플·교차 상관 지연·16 kHz 위 에너지·태그를 원본과 대조. **원본 그대로는 LosslessCut 2가지·CloudConvert M4A뿐**, **웹 MP3 4곳(ezgif·123apps·FreeConvert·CloudConvert)은 영상의 GPS 좌표를 MP3 ID3 태그로 옮김**(iPhone식은 날짜·'Apple'까지), VLC Audio - MP3는 **앞 47 ms를 자름**, 123apps의 'm4a'도 128 kbps로 다시 압축. 이미 만든 MP3의 태그는 Kid3로 지움(소리 그대로) |
| 내부 링크 계획 | 나가는 링크: 허브 `free-image-converter-photo-tools`, `remove-audio-from-video`(반대 작업·같은 시험 파일), `trim-video-without-losing-quality`(복사 방식·LosslessCut), `convert-iphone-video-to-mp4`(iPhone HEVC .mov), `remove-metadata-from-photos`(위치 태그), `transcribe-audio-offline-free`(뽑은 소리로 받아쓰기). 받는 링크: **색인된 `convert-heic-to-jpg-free`**(iPhone 영상 형식 문단에 1문장), 허브 요약 표 1행, `remove-audio-from-video` 마지막 문단에 1문장 |
| 개요 | 첫 문단(결론·측정 범위) → 요약 표 → Does extracting audio from a video lower its quality? → Which free tools extract audio without re-encoding?(결과 표) → How to extract audio from a video in LosslessCut → Extract audio as M4A online with CloudConvert → Save the audio as MP3 in Audacity → Online MP3 converters copied the video's location → How to remove the hidden tags from an MP3 → VLC cut the first 47 milliseconds → Extract audio on iPhone, Mac, Windows or Android → Other tools we looked at → How we tested → Which method should you use? |
| 이미지 | 대표: 재생 삼각형 타일에서 흘러나온 빛나는 음파가 깔때기를 지나 받침 위 헤드폰으로 들어가는 장면(연한 시폼 그린 배경, 마젠타·골든 옐로, 약간 높은 3/4 시점). 본문: 결과 표 그래픽, LosslessCut Tracks 메뉴 + 주석, VLC Codec Information·Audio - MP3 프로필 + 주석, Audacity 4.0.2 MP3 내보내기 + 결과, Kid3에서 본 숨은 위치 태그 + 주석 |

## 측정 환경

- 측정일: 2026-11-29 UTC 17:37~18:46 (세션 107, 2026-11-30 KST). 대표 이미지 생성(17:33~18:24 UTC)과 겹침 → 처리 시간은 비교에 쓰지 않음
- 원본: Tears of Steel 1080p(CC BY 3.0 Blender Foundation, `https://download.blender.org/demo/movies/ToS/tears_of_steel_1080p.mov.zip`) 3:00~ → `make_clips.sh`(세션 104 스크립트, 작업 폴더만 `/tmp/ea`)
  - **`landscape.mp4`**(26,264,855 B, MD5 `fc049f168d1794c28965e082127708a8` — 세션 104와 같음): H.264 1920×800 24fps 30초 + **AAC LC 195,506 bps 44.1 kHz 스테레오, 1,293패킷**. `creation_time` 2026-06-14T15:30:00Z, `location` +40.6892-074.0445/(Android 휴대폰 MP4가 쓰는 ©xyz)
  - **`portrait.mov`**(11,541,125 B, MD5 `f17e47407745f57de0eb21fd5934caf5` — 세션 104와 같음): HEVC + 회전 표시 −90° + **AAC 195,797 bps, 863패킷**, 20초. `com.apple.quicktime.creationdate` 2026-06-14T11:30:00-0400, `…location.ISO6709` +40.6892-074.0445+010.000/, `…make` Apple
  - 소리 원본 크기: `ffmpeg -vn -c copy`로 꺼낸 검증용 M4A 739,732 B(가로)·494,321 B(세로) — `results.jsonl` 'check-copy' 행(글에는 쓰지 않음, 비교 기준만)
  - **실제 휴대폰으로 찍은 영상이 아님**: 휴대폰 파일의 저장 방식을 흉내 낸 시험 파일. 좌표는 자유의 여신상
- 데스크톱 앱 (Xvfb 1366×900 + xdotool, 캡처 ImageMagick `import`)
  - LosslessCut **3.70.0** Linux AppImage(`https://github.com/mifi/lossless-cut/releases/download/v3.70.0/LosslessCut-linux-x86_64.AppImage`, 221,422,511 B, SHA-256 `98360f3c…1320` — 세션 103·104에 기록한 값과 대조 OK), `--no-sandbox --disable-gpu`. 처음 받은 3.70.2 AppImage(SHA-256 `e9ea00c9…4a4a`, 대조할 공개값 없음)는 실행 명령이 자동 권한 검사에 거부돼 쓰지 않음 → 기록된 해시가 있는 3.70.0으로. 사이트 최신판은 3.70.2(2026-10-28)
  - VLC 3.0.20 (Ubuntu 24.04 `3.0.20-3build6`, 일반 사용자 `tester`, `--aout=dummy`). 공식 최신판 3.0.24(videolan.org 다운로드 페이지)
  - Audacity **4.0.2** Linux AppImage(`https://github.com/audacity/audacity/releases/download/Audacity-4.0.2/audacity-linux-4.0.2-x86_64.AppImage`, 73,726,456 B, SHA-256 `a5f8787aa13cdb500a60fc013403b986776876b960cca962bc6e7fff066172f3` — audacityteam.org/download/linux/ 페이지 공개값과 대조 OK). 비교용 Audacity 3.4.2(Ubuntu `3.4.2+dfsg-1build4`)도 같은 시험. 동영상 가져오기는 시스템 FFmpeg 6.1.1 라이브러리(로그 'Opening with libav')
  - Kid3 3.9.5 (Ubuntu `kid3-qt 3.9.5-1build4`). 공식 최신판 3.10.2(kid3.kde.org)
- 웹 도구: Playwright Chromium(headless, Linux), 로그인 없음, 기본 설정
  - ezgif.com/video-to-mp3(`web_ezgif_mp3.cjs`, 기본 192K + 320K 1회), audio-extractor.net = 123apps Audio Extractor(`web_123ae.cjs`, mp3·m4a), cloudconvert.com/mp4-to-mp3·mov-to-mp3·mp4-to-m4a·mov-to-m4a(`web_cloudconvert.cjs`), freeconvert.com/video-to-mp3(`web_freeconvert.cjs`). ezgif 'Local processing'은 400초 안에 끝나지 않아 결과 없음(글에 쓰지 않음)
- 측정 보조: ffprobe/ffmpeg 6.1.1, `analyze.py`(→ `results.jsonl`: 첫 소리 트랙 패킷 MD5 비교(`-c copy -f framemd5`), 44.1 kHz float PCM 디코딩 샘플 비교, 10초 교차 상관 지연, 맞춘 뒤 SNR, Welch 스펙트럼 16 kHz 위 에너지·−90 dB 차단 주파수, ebur128 통합 음량, 태그), `lag_windows.py`(2초 구간마다 지연 → 어긋남이 일정한지)

## 결과 (`results.jsonl`)

정답 = 원본 영상의 소리 트랙. '같음' = 디코딩한 샘플이 모두 같음(지연을 맞춘 뒤 차이 0이면 '같음(밀림)'). SNR은 파형 차이라 귀로 듣는 음질과 같지 않음 → 글에는 쓰지 않고 비트레이트·16 kHz 위 차단으로만 씀.

### 가로 MP4 (`landscape.mp4`, 원본 AAC 1,293패킷)

| 도구·설정 | 파일·크기(B) | 코덱·비트레이트 | 같은 패킷 | 소리 | 지연·길이 | 16 kHz 위 | 날짜·위치 태그 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| LosslessCut 3.70.0 Tracks > Extract this track as file | .aac(ADTS) 742,769 | AAC 그대로 | 0(ADTS로 다시 묶어 패킷 해시 다름) | **같음(밀림)**: +23.22 ms 밀린 뒤 차이 0, 구간 14개 모두 상관 1.0 | +23.22 ms(1,024샘플 = 인코더 앞 패딩, ADTS엔 편집 목록이 없어 디코더가 그대로 냄) | 같음 | 없음 |
| LosslessCut 3.70.0 Tracks에서 영상 트랙 끔 + Export(mp4) | .mp4 739,752 | AAC 195,506 | **1,293/1,293** | **같음** | 0 | 같음 | **날짜·위치 남음** |
| CloudConvert MP4 to M4A (기본) | .m4a 739,731 | AAC 195,506 | **1,293/1,293** | **같음** | 0 | 같음 | 위치 남음, 날짜 없음 |
| Audacity 4.0.2 MP3 기본(Preset·Standard 170-210 kbps) | .mp3 690,960 | MP3 VBR 평균 184,006 | 0 | 다시 압축 | 0·0 | +0.05 dB, 차단 18.6 kHz(원본과 같음) | 없음 |
| Audacity 3.4.2 MP3 기본 | .mp3 690,960 | 같음 | 0 | 4.0.2와 **바이트까지 같음**(`cmp`) | 0 | 같음 | 없음 |
| Audacity 3.4.2 WAV 기본(16-bit PCM) | .wav 5,292,076 | PCM 1,411 kbps | - | 16비트로 디코딩(SNR 66.6 dB) | 0 | 같음 | 없음 |
| ezgif 192K(기본) | .mp3 722,100 | MP3 192k | 0 | 다시 압축 | 0·−0.18 ms | −0.37 dB | **위치 남음**(ID3 TXXX `location`), `encoded_by` ezgif.com |
| ezgif 320K | .mp3 1,203,171 | MP3 320k | 0 | 다시 압축 | 0 | −0.05 dB | 위치 남음 |
| CloudConvert MP4 to MP3 (기본) | .mp3 904,879 | MP3 VBR 평균 240,912 | 0 | 다시 압축 | 0 | +0.14 dB | 위치 남음 |
| 123apps Audio Extractor mp3(기본) | .mp3 481,090 | MP3 128k | 0 | 다시 압축 | 0 | **−7.31 dB, 차단 16.3 kHz** | 위치 남음 |
| 123apps Audio Extractor m4a | .m4a 492,448 | AAC 129,610 | 1 | **다시 압축** | 0 | −2.21 dB, 17.2 kHz | 위치 남음 |
| FreeConvert Video to MP3 (기본) | .mp3 481,090 | MP3 128k | 0 | 다시 압축(123apps mp3와 크기·측정값 같음, MD5는 인코더 태그 차이) | 0 | −7.31 dB | 위치 남음 |
| VLC 3.0.20 Convert/Save, Audio - MP3 | .mp3 479,399 | MP3 128k joint stereo | 0 | 다시 압축 | **−47.05 ms**(원본 47 ms 지점부터 시작, 구간 14개 모두 같은 지연), 길이 −37.73 ms | −7.96 dB, 16.2 kHz | 없음(ID3 없음) |

### 세로 iPhone식 MOV (`portrait.mov`, 원본 AAC 863패킷)

| 도구·설정 | 파일·크기(B) | 같은 패킷 | 소리 | 지연 | Apple 날짜·위치·제조사 태그 |
| --- | --- | --- | --- | --- | --- |
| LosslessCut Extract this track as file | .aac 496,103 | 0 | 같음(밀림) | +23.22 ms | 없음 |
| LosslessCut 영상 트랙 끔 + Export(mov) | .mov 494,372 | **863/863** | 같음 | 0 | `creation_time`만 남음, Apple 날짜·위치·제조사 빠짐 |
| CloudConvert MOV to M4A | .m4a 494,320 | **863/863** | 같음 | 0 | 없음 |
| Audacity 4.0.2 MP3 기본 | .mp3 459,742 (3.4.2와 바이트 같음) | 0 | 다시 압축 | 0 | 없음 (Edit metadata 창도 비어 있음, 3.4.2 화면) |
| ezgif 192K | .mp3 482,089 | 0 | 다시 압축 | 0 | **셋 다 남음** |
| CloudConvert MOV to MP3 | .mp3 599,516 | 0 | 다시 압축 | 0 | **셋 다 남음** |
| 123apps mp3 | .mp3 321,117 | 0 | 다시 압축 | 0 | **셋 다 남음** |
| 123apps m4a | .m4a 328,256 | 2 | 다시 압축 | 0 | 없음 |
| FreeConvert | .mp3 321,117 | 0 | 다시 압축 | 0 | **셋 다 남음** |
| VLC Audio - MP3 | .mp3 319,738 | 0 | 다시 압축 | **−47.05 ms** | 없음 |

- Kid3 3.9.5로 `ezgif-portrait.mp3`를 열면 Tag 2(ID3v2.4.0)에 `com.apple.quicktime…` 3줄(2026-06-14T11:30:00-0400 · +40.6892-074.0445+010.000/ · Apple)이 보임(`screens/kid3-location-tag.webp`). **Remove → 저장(Ctrl+S)** 뒤 ffprobe 태그 0개, 디코딩 PCM MD5가 원래 MP3와 같음(`kid3-check.jsonl`, 소리는 그대로)
- LosslessCut이 실행한 명령은 `losslesscut-ffmpeg-commands.txt`(Extract = `-c copy -f adts`, Export = `-c:0 copy -map_metadata 0 -f mp4|mov`)

## 사실 확인

| 주장 | 출처·근거 | 확인 방법 |
| --- | --- | --- |
| LosslessCut Extract this track as file: AAC 그대로 .aac, 23 ms 밀림, 태그 없음 | 직접 실행 (`results.jsonl` lc-extract-track-*, `screens/lc-track-menu-landscape.webp`) | analyze.py·lag_windows.py |
| LosslessCut 영상 트랙 끔 + Export: 1,293/1,293 패킷 같음, MP4는 날짜·위치 남음, iPhone식 MOV는 Apple 태그 빠짐 | 직접 실행 (`screens/lc-export-audio-only.webp`·`lc-tracks-portrait-videooff.webp`) | analyze.py |
| LosslessCut 무료·오픈 소스(웹사이트·GitHub), 앱 스토어판은 유료, Windows 10·11·macOS 13 이상·Linux, 최신 3.70.2(10-28) | `source-losslesscut-app.txt` | 렌더링 본문 15·16·77·78·85줄 |
| CloudConvert MP4/MOV to M4A 기본값: 패킷 모두 같음, MP4 위치 태그 남음 | 직접 실행 (`results.jsonl` cloudconvert-*.m4a, `screens/cloudconvert-m4a-landscape-done.webp`) | analyze.py |
| CloudConvert 무료 하루 10회 | `source-cloudconvert-pricing.txt` | 436줄 'Start free with 10 conversions per day' |
| CloudConvert MP3 기본: VBR 평균 241 kbps, 위치 태그 남음 | 직접 실행 | analyze.py |
| Audacity 4.0.2 MP3 기본값 Preset·Standard 170-210 kbps, 결과 평균 184 kbps·지연 0·태그 없음, 3.4.2와 바이트 같음 | 직접 실행 (`screens/aud4-export-mp3-default.webp`·`aud-export-mp3-default.webp`) | analyze.py, `cmp` |
| Audacity 내보내기 창 첫 기본값 WAV 16-bit, 30초 5.29 MB(원본 소리의 약 7.2배) | 직접 실행 (`screens/aud4-export-default.webp`) | 5,292,076 / 739,732 |
| Audacity 최신 4.0.2, Windows·macOS·Linux | `source-audacity-download.txt` | 19·23·27·31줄 |
| Audacity는 동영상 소리 가져오기에 FFmpeg를 따로 설치(특허 문제로 함께 배포 못 함), Windows는 lame.buanzo.org 설치 파일·재시작, macOS는 .pkg(macOS 12 이상), Audacity 4는 macOS 13 이상 | `source-audacity-installing-ffmpeg.txt` | 12·14·48~54·92~95·104줄 |
| ezgif 기본 192 kbps(128/192/256/320), 최대 200 MB, 1시간 뒤 삭제, 무료·가입 없음, 휴대폰 브라우저에서도 동작 | `source-ezgif-video-to-mp3.txt` + 직접 실행(`screens/ezgif-landscape-form.webp`) | 48·75·85·89·110줄 |
| ezgif·123apps·FreeConvert·CloudConvert MP3에 위치 태그(MP4), iPhone식은 날짜·위치·Apple | 직접 실행 | analyze.py 태그, Kid3 화면 |
| 123apps Audio Extractor 형식 mp3·wav·iPhone ringtone·m4a·flac·ogg, mp3 128k·m4a도 다시 압축 | 직접 실행 (`screens/123ae-landscape-mp3-set.webp`) + `source-123apps-audio-extractor.txt` | analyze.py |
| FreeConvert 최대 1 GB, 8시간 뒤 삭제 | `source-freeconvert-video-to-mp3.txt` | 181·738줄 |
| VLC Audio - MP3: 128 kbps, 앞 47 ms 잘림, 태그 없음 | 직접 실행 (`screens/vlc-convert-audio-mp3.webp`·`vlc-profile-list.webp`) | analyze.py·lag_windows.py |
| VLC Tools > Codec Information에서 'MPEG AAC Audio (mp4a)' 표시 | 직접 실행 (`screens/vlc-codec-info.webp`) | 화면 |
| VLC 무료·오픈 소스, 최신 3.0.24, Windows·macOS 등 | `source-videolan-vlc.txt` | 51·52·54~58줄 |
| Mac QuickTime Player File > Export As > Audio Only = AAC 오디오 트랙이 든 Apple MPEG-4 오디오 파일 | `source-apple-quicktime-export.txt` | 40·58줄 (직접 실행 못 함) |
| Clipchamp: 소리만 있는 프로젝트는 audio-only로 .m4a 내보내기 | `source-microsoft-clipchamp-export.txt` | 28·50·79줄 (직접 실행 못 함) |
| Kid3 무료(GPL)·Windows·macOS·Linux·Android, 최신 3.10.2 | `source-kid3.txt` | 61·80·92~94줄 |
| Kid3 Remove + 저장으로 태그 삭제, 소리 그대로 | 직접 실행 (`kid3-check.jsonl`, `screens/kid3-removed.webp`) | ffprobe·PCM MD5 |

## 미확인·주의

- iPhone·Android 앱, Windows Clipchamp, Mac QuickTime은 실행하지 않음(문서 기반으로만, 글에 밝힘)
- 실제 휴대폰 영상이 아니라 저장 방식을 흉내 낸 파일. 실제 iPhone .mov의 위치 태그는 사진·카메라 위치 서비스가 켜져 있을 때만 들어감(글에서 단정하지 않음)
- MP3의 사용자 정의 태그(TXXX)를 음악 앱이 표시하는지는 시험하지 않음 → 글에 '표시하지 않는다'고 쓰지 않음
- 원본 소리 트랙이 AAC가 아닌 영상(예: Opus)은 시험하지 않음 → M4A 복사가 안 될 수 있다고만 씀
