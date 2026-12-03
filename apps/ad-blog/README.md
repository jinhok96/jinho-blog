# ad-blog

광고 수익형 블로그 **ToolProof**(영어권 대상 AI 통제·프라이버시 가이드)의 Next.js 앱 (`@jinho-blog/ad-blog`). 블로그 기능과 검색 노출(SEO)에 필요한 구성을 갖추고 있으며, 운영 실험의 전략·기록·글쓰기 기준은 [experiment/](experiment/README.md)에 있습니다.

- `output: 'export'` 완전 정적 사이트: 빌드 결과(`out/`)를 정적 호스팅에 그대로 배포 (서버 런타임 없음)
- MDX 콘텐츠: `content/posts`(글), `content/pages`(소개·문의·개인정보처리방침 등)
- 사이트 정보·카테고리·광고 ID는 `src/core/config` 한 곳에서 관리

## URL 구조

| 경로                                                   | 내용                                     |
| ------------------------------------------------------ | ---------------------------------------- |
| `/`, `/page/{n}`                                       | 전체 글 목록                             |
| `/posts/{slug}`                                        | 글 (`content/posts/{slug}.mdx`)          |
| `/categories/{category}`, `.../page/{n}`               | 카테고리별 글 목록                       |
| `/{slug}`                                              | 정적 페이지 (`content/pages/{slug}.mdx`) |
| `/sitemap.xml`, `/robots.txt`, `/rss.xml`, `/llms.txt` | SEO 파일 (빌드 시 생성)                  |
| `/ads.txt`                                             | 광고 판매자 목록 (빌드 시 생성)          |

## 사이트 설정

1. **사이트 정보** — `src/core/config/internal/site.ts`: `SITE_NAME`, `SITE_DESCRIPTION`, `SITE_KEYWORDS`, `AUTHOR_NAME`, `AUTHOR_SAME_AS`, `CONTACT_EMAIL`(정적 페이지 MDX의 `<ContactEmail />`), `POSTS_PER_PAGE`
2. **카테고리** — `src/core/config/internal/categories.ts`: `CATEGORY_MAP`의 키(slug, URL에 사용)와 이름·설명. 기존 글의 `category`가 정의에 없으면 빌드 실패
3. **도메인** — 빌드 환경변수 `NEXT_PUBLIC_SITE_URL` (예: `https://my-blog.com`)
   - 미설정 시 `https://example.com` 기준으로 빌드되고, 모든 페이지 `noindex` + `robots.txt`가 `Disallow: /` (검색엔진 색인 차단)
   - 설정해야 canonical·OG·sitemap URL이 실제 도메인으로 바뀌고 색인이 허용됨
4. **정적 페이지** — `content/pages/about.mdx`, `contact.mdx`, `privacy.mdx` (연락처·광고·개인정보 안내)
5. **아이콘** — `src/app/icon.svg` 교체, 매니페스트 색상은 `src/app/manifest.ts`

기본 OG 이미지(`/_static/og-default.jpg`, 1200x630)는 `SITE_NAME`으로 빌드 시 자동 생성되므로 따로 만들 필요가 없습니다.

## 글 작성

`content/posts/{slug}.mdx` 파일을 추가하면 `/posts/{slug}`로 발행됩니다. 파일 이름이 URL이 되므로 영문 소문자·숫자·하이픈을 권장합니다 (한글은 퍼센트 인코딩되어 URL이 길어짐).

```mdx
---
title: How to Turn Off ChatGPT Memory
description: Step-by-step instructions to pause or turn off ChatGPT memory on web and mobile.
category: ai-tools
createdAt: 2026-01-01T09:30:00Z
tags:
  - ChatGPT
---

Body (Markdown)
```

| 항목          | 필수 | 설명                                                                                 |
| ------------- | :--: | ------------------------------------------------------------------------------------ |
| `title`       |  O   | 제목 (검색 결과 제목)                                                                |
| `description` |  O   | 요약 (검색 결과·링크 미리보기 설명, 120자 내외 권장)                                 |
| `category`    |  O   | `CATEGORY_MAP`에 정의된 카테고리 slug                                                |
| `createdAt`   |  O   | 발행 시각, UTC (예: `2026-01-01T09:30:00Z`). 날짜만 쓰면 UTC 자정                    |
| `updatedAt`   |      | 수정일 (발행일 이후). 생략 시 발행일과 동일                                          |
| `tags`        |      | 키워드 목록 (메타 keywords·관련 글 계산용, 태그 페이지 없음)                         |
| `thumbnail`   |      | 대표 이미지 (상대 경로 또는 URL). 생략 시 본문 첫 이미지 → 없으면 제목으로 자동 생성 |
| `draft`       |      | `true`면 개발 서버에서만 표시 (빌드·sitemap·RSS 제외, 아래 주의 참고)                |

- 정의되지 않은 항목은 빌드 실패 (오타 방지)
- 초안의 페이지는 빌드되지 않지만, 초안 폴더의 이미지와 자동 생성 썸네일·OG 이미지는 `out/`에 포함됩니다 (링크는 없음). 공개 전 이미지는 커밋하지 않는 것을 권장
- 본문 소제목은 `##`부터 작성합니다 (글 제목이 페이지의 유일한 `<h1>`, 본문 `#`은 `<h2>`로 렌더링)
- 이미지는 `content/posts/` 기준 상대 경로로 넣습니다: `![설명](./images/photo.webp)` → 빌드 시 `public/_static/`으로 복사
- 링크 미리보기용 OG 이미지(JPEG 1200x630)는 로컬 썸네일에서 자동 생성
- 날짜는 frontmatter만 사용합니다 (Git 커밋 날짜 미사용: 얕은 클론으로 빌드하는 호스트에서도 날짜가 바뀌지 않도록). 내용을 크게 수정했다면 `updatedAt`을 갱신하세요 — sitemap `lastmod`와 구조화 데이터 `dateModified`에 반영됩니다
- 날짜는 방문자 시간대 기준으로 표시합니다 (정적 HTML은 UTC 날짜, 페이지를 연 뒤 브라우저 시간대로 바뀜). 날짜만 쓴 값은 시간대와 무관하게 그 날짜로 표시됩니다
- 목록·이전/다음 글은 시각까지 비교해 최신순으로 정렬합니다 (글은 발행 시각을 함께 쓰세요)

정적 페이지(`content/pages/*.mdx`)는 `title`, `description`, `createdAt`이 필수이고 `updatedAt`을 쓸 수 있습니다.

## 명령어

```bash
pnpm --filter @jinho-blog/ad-blog dev       # 개발 서버 (http://localhost:3402)
pnpm --filter @jinho-blog/ad-blog build     # 정적 빌드 → out/
pnpm --filter @jinho-blog/ad-blog test      # Vitest
pnpm --filter @jinho-blog/ad-blog lint      # Prettier + ESLint 자동 수정 + 타입 검사
pnpm --filter @jinho-blog/ad-blog registry  # 레지스트리·썸네일·OG 이미지만 생성
```

`dev`·`build`는 먼저 `registry`를 실행합니다. 생성물(`.content/registry.json`, `public/_static/`, `out/`)은 Git에 커밋하지 않습니다.

## 배포

`build` 결과인 `apps/ad-blog/out/` 디렉터리를 정적 호스팅에 올리면 됩니다. 서버 기능을 쓰지 않으므로 호스팅 업체에 종속되지 않습니다.

**Cloudflare Pages 예시** (저장소 루트 기준)

| 설정          | 값                                                                        |
| ------------- | ------------------------------------------------------------------------- |
| 빌드 명령     | `pnpm --filter @jinho-blog/ad-blog build`                                 |
| 출력 디렉터리 | `apps/ad-blog/out`                                                        |
| 환경변수      | `NEXT_PUBLIC_SITE_URL=https://도메인`, 필요 시 `NODE_VERSION` (20.9 이상) |

- 글 페이지는 `out/posts/{slug}.html`로 생성됩니다. Cloudflare Pages·Netlify는 `/posts/{slug}` 요청을 자동으로 `.html`에 연결하지만, Nginx 등은 `try_files $uri $uri.html $uri/ =404;` 설정이 필요합니다.
- `out/404.html`은 대부분의 정적 호스트가 404 페이지로 사용합니다.
- `public/_headers`(Cloudflare Pages·Netlify 형식)로 해시가 붙은 `/_next/static/*` 파일을 1년간 캐시합니다. 다른 호스트는 같은 캐시 헤더를 호스트 설정에 추가합니다.
- Vercel Hobby 플랜은 상업적 이용(광고 수익 포함)이 금지되어 있으므로 Pro 플랜이나 다른 호스트를 사용합니다.

## SEO 구성

- 페이지 메타: canonical, Open Graph, Twitter 카드, robots (`src/core/seo`)
- JSON-LD: `WebSite`, `BlogPosting`, `BreadcrumbList`
- `sitemap.xml`: 홈·글·카테고리·정적 페이지, `lastmod`는 콘텐츠 수정일 기준 (빌드 시각 아님)
- `robots.txt`: 도메인 설정 시 전체 허용 + sitemap, 미설정 시 전체 차단
- `rss.xml`: 최근 변경 글 20개 (RSS 2.0), 항목마다 `media:content` 대표 이미지 (Pinterest 자동 게시용)
- `llms.txt`: AI 검색·에이전트용 사이트 안내 ([llmstxt.org](https://llmstxt.org) 형식). 허브 글(Start here) → 카테고리별 전체 글(최근 변경 순, 제목·설명) → 소개·편집 원칙, 그 밖의 정적 페이지는 Optional
- `manifest.webmanifest`, `icon.svg`
- OG 이미지: 글별 1200x630 JPEG 자동 생성, 기본 이미지는 `SITE_NAME`으로 생성
- 도메인 미설정 상태에서는 전 페이지 `noindex`
- IndexNow(Bing·Naver·Yandex 등): 프로덕션 배포 후 GitHub Actions([indexnow.yml](../../.github/workflows/indexnow.yml))가 바뀐 글 URL을 자동 제출. Actions 탭에서 수동 실행하면 sitemap 전체 제출 (`dry_run`으로 대상만 확인 가능). 다른 도메인에 배포하면 워크플로우의 `NEXT_PUBLIC_SITE_URL`과 환경 이름 조건을 수정

## 광고 (AdSense)

AdSense **자동 광고(Auto ads)**로 게재합니다 (2026-10-22 결정: 광고 위치를 직접 관리하지 않음). 사이트 코드는 AdSense 스크립트·사이트 확인 메타 태그·`ads.txt`만 출력하고, 광고 위치·개수·형식은 AdSense 화면 설정이 정합니다. 코드 설정은 `src/core/config/internal/ads.ts`의 게시자 ID(`ADSENSE_CLIENT`) 하나입니다.

- 게시자 ID를 넣으면 `/ads.txt`와 사이트 확인용 `<meta name="google-adsense-account">`가 자동 생성됩니다. 비어 있으면 스크립트·메타 태그 없음(`ads.txt`는 주석만)
- 광고 스크립트는 페이지 로드(hydration) 후 삽입되어 본문 표시를 늦추지 않습니다. 그래서 정적 HTML에는 스크립트가 없으므로 AdSense 사이트 확인은 `ads.txt`나 메타 태그로 합니다
- **광고 제외 페이지**: 정적 페이지(소개·문의·개인정보처리방침)·404는 `<NoAds />`를 렌더링해 스크립트를 로드하지 않습니다. 자동 광고는 스크립트를 로드한 페이지 어디에나 광고를 넣기 때문입니다 (AdSense 정책: 오류 페이지 광고 금지). 경로가 바뀔 때마다 다시 확인하므로, 제외 페이지로 들어온 방문자가 글로 이동하면 그때 로드합니다
- 개발 서버는 광고 스크립트를 로드하지 않습니다 (본인 광고 노출·클릭 방지)

### 자동 광고 설정 (AdSense > 광고 > 사이트별 > tool-proof.com)

| 항목        | 값                                                                            |
| ----------- | ----------------------------------------------------------------------------- |
| 자동 광고   | 켜기                                                                          |
| 광고 형식   | 본문 내 광고·하단 고정(anchor)·사이드 레일 켜기, **전면 광고(vignette) 끄기** |
| 자동 최적화 | 켜기, 실험 차단에 vignette 추가                                               |

- 자동 광고는 위치를 코드로 제어하지 않으므로 첫 화면 광고나 광고 삽입 때 화면 밀림(CLS)이 생길 수 있습니다. 페이지 경험이 나빠지면 광고 양(ad load)을 줄입니다
- 정적 페이지는 코드가 막으므로 AdSense 페이지 제외 설정은 필요 없습니다

### 수동 광고 단위 (미사용)

코드에는 수동 광고 단위 4곳이 연결되어 있지만, 광고 단위 ID(`AD_SLOTS.{위치}.slotId`)를 비워 두어 렌더링되지 않습니다. 자동 광고와 함께 쓰면 광고 수·위치를 두 곳에서 관리하게 되므로, 다시 쓸 때는 자동 광고 설정도 함께 정합니다.

| 위치 (`AD_SLOTS` 키) | 자리                                                                        |
| -------------------- | --------------------------------------------------------------------------- |
| `postTop`            | 본문 첫 소제목 앞 (도입부 뒤, 도입부가 있는 글만)                           |
| `postMiddle`         | 본문 두 번째 소제목 앞 (소제목이 3개 이상인 글만)                           |
| `postBottom`         | 이전·다음 글 링크 뒤, 관련 글 앞                                            |
| `listInFeed`         | 글 목록(홈·`/page/{n}`·카테고리)의 6번째 카드 뒤 (글이 7개 이상인 페이지만) |

- 광고 단위는 AdSense > 광고 > 광고 단위별에서 만들고(`postTop`·`postBottom`·`listInFeed`: 디스플레이 `layout: 'display'`, `postMiddle`: 콘텐츠 내 자동 삽입 `layout: 'in-article'`, 인피드는 `layout: 'in-feed'` + `layoutKey`), 광고 코드의 `data-ad-slot` 값을 `slotId`에 넣습니다
- 슬롯마다 최소 높이(280px)를 미리 확보해 CLS를 막고, 미게재(unfilled) 응답이면 슬롯을 숨깁니다. 첫 화면(제목 아래)에는 슬롯을 두지 않습니다. 본문 소제목은 최상위 `#`·`##`를 셉니다 (MDX에 JSX로 쓴 `<h2>`는 제외)
- 개발 서버는 ID와 무관하게 점선 자리표시 상자만 보여 줍니다
- 게시자 ID 형식, 숫자가 아닌 광고 단위 ID, `layoutKey` 없는 인피드 광고, 게시자 ID 없이 입력한 광고 단위 ID, 여러 위치에 중복된 광고 단위 ID는 빌드 에러로 알려 줍니다 (오타로 광고가 조용히 빠지지 않도록)

### EEA·영국 방문자 동의

유럽 경제 지역(EEA)·영국·스위스 방문자에게 광고를 게재하려면 Google 인증 동의 관리 플랫폼(CMP)이 필요합니다. AdSense > **개인정보 보호 및 메시지**에서 유럽 규정 메시지를 만들어 게시하면 AdSense 스크립트가 동의 메시지를 띄웁니다 (코드 수정 불필요).

### 정책 주의

- 본인 광고를 클릭하지 않습니다 (무효 트래픽으로 계정 정지 사유). 배포 사이트에서 광고를 확인할 때도 클릭 금지
- 오류 페이지·내용이 없는 페이지에는 광고를 넣지 않습니다 (이런 페이지를 새로 만들면 `<NoAds />`를 넣음)
- 광고가 콘텐츠보다 많아 보이지 않게 합니다: 자동 광고의 광고 양(ad load)이 과하면 AdSense 설정에서 줄임

## 공개 전 체크리스트

- [ ] `NEXT_PUBLIC_SITE_URL` 설정 후 배포, `/robots.txt`에 `Allow: /`와 `Sitemap:`이 보이는지 확인
- [ ] 페이지 소스의 canonical이 실제 도메인이고 `noindex`가 없는지 확인
- [ ] 사이트 정보·카테고리·아이콘 교체, 샘플 글 삭제, 정적 페이지 placeholder 수정
- [ ] [Google Search Console](https://search.google.com/search-console)에 도메인 등록 후 `https://도메인/sitemap.xml` 제출
- [ ] [Bing Webmaster Tools](https://www.bing.com/webmasters)에 사이트 등록(Search Console에서 가져오기 가능) 후 sitemap 제출, IndexNow 제출 내역 확인
- [ ] (한국어 검색) [네이버 서치어드바이저](https://searchadvisor.naver.com)에 사이트 등록, sitemap·RSS 제출
- [ ] 광고 신청 전 개인정보처리방침(`content/pages/privacy.mdx`)의 연락처·시행일 placeholder 수정, 쿠키·광고 안내 확인 (소개·문의 페이지도 함께)
- [ ] AdSense 신청: `ADSENSE_CLIENT` 입력 후 배포, `/ads.txt`와 페이지 소스의 `google-adsense-account` 메타 태그 확인
- [ ] 승인 후 AdSense에서 자동 광고를 [설정](#자동-광고-설정-adsense--광고--사이트별--tool-proofcom)대로 켜고, EEA·영국 동의 메시지 게시 ([광고](#광고-adsense) 참고)
