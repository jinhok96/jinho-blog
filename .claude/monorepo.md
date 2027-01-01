# 모노레포 구조

Turborepo 기반 모노레포. 패키지 매니저: pnpm

## 워크스페이스 구조

```
jinho-blog/
├── apps/
│   ├── web/              # Next.js 블로그 (포트 3401) → [web.md](.claude/web.md)
│   └── ad-blog/          # 광고 블로그, 정적 export (포트 3402) → [ad-blog.md](.claude/ad-blog.md)
└── packages/
    ├── shared/           # 공유 타입 및 상수 → [shared.md](.claude/shared.md)
    ├── mdx-handler/      # MDX 컬렉션 엔진 (Zod 스키마, 레지스트리) → [mdx-handler.md](.claude/mdx-handler.md)
    ├── thumbnail-generator/ # 썸네일·OG 이미지 생성
    └── nextjs-routes/    # 타입 안전 라우팅 생성기 → [nextjs-routes.md](.claude/nextjs-routes.md)
```

## 패키지 의존성 그래프

```
@jinho-blog/shared (독립)
    ↓
@jinho-blog/mdx-handler ← @jinho-blog/thumbnail-generator (빌드 엔트리 전용: 썸네일·OG 이미지)
    ↓
@jinho-blog/web, @jinho-blog/ad-blog

@jinho-blog/nextjs-routes (독립) → @jinho-blog/web (devDependency)
```

## 빌드 순서

Turborepo가 `turbo.json`의 `dependsOn: ["^build"]`로 자동 관리:

1. `@jinho-blog/shared`
2. `@jinho-blog/mdx-handler` + `@jinho-blog/nextjs-routes` (병렬)
3. `@jinho-blog/web` + `@jinho-blog/ad-blog` (병렬)

## Turbo 명령어

```bash
pnpm dev           # 모든 워크스페이스 개발 서버
pnpm build         # 의존성 순서대로 빌드 (테스트 포함)
pnpm lint          # 전체 린팅 (biome + type-check) + 자동 수정
pnpm biome:ci      # 수정 없이 Biome 검사만 (CI와 동일)
pnpm type-check    # TypeScript 타입 검사
pnpm test          # 전체 테스트

# 워크스페이스별 실행
pnpm --filter @jinho-blog/web dev
```

## 핵심 설정 파일

- [turbo.json](turbo.json)
- [package.json](package.json)
- [apps/web/tsconfig.json](apps/web/tsconfig.json)
- [biome.json](biome.json) (공통), [apps/web/biome.json](apps/web/biome.json), [apps/ad-blog/biome.json](apps/ad-blog/biome.json) (Tailwind·레이어 규칙)
- [biome-plugins/layer-boundaries.grit](biome-plugins/layer-boundaries.grit) (FSD 레이어 경계 규칙)
- [apps/web/next.config.ts](apps/web/next.config.ts)

## 배포 (Vercel)

- 앱별 Vercel 프로젝트 (Root Directory: `apps/web`, `apps/ad-blog`)
- 영향 없는 커밋은 빌드 건너뜀: 앱별 `vercel.json`의 `ignoreCommand` → [scripts/vercel-ignore.mjs](scripts/vercel-ignore.mjs)
  - 감시 경로: 앱 폴더 + workspace 의존 패키지(`package.json`의 `workspace:*`, 재귀) + 루트 공통 파일(`package.json`, `pnpm-lock.yaml`, `pnpm-workspace.yaml`, `turbo.json`, 스크립트 자신) + `ignoreCommand` 인자
  - 비교 기준: 마지막 성공 배포 커밋(`VERCEL_GIT_PREVIOUS_SHA`), 판단 불가 시 항상 빌드
  - 예약 공개 글: `--scheduled {글 폴더}`(ad-blog `apps/ad-blog/content/posts`)를 주면, 변경이 없어도 `createdAt`이 기준 커밋 시각 뒤 ~ 지금 사이인 글이 있으면 빌드 (배포 훅의 같은 커밋 재배포가 '변경 없음'으로 취소되던 문제, 2026-12-06)
- 앱이 앱 폴더·workspace 패키지 밖 경로를 새로 읽으면 해당 앱 `vercel.json`의 `ignoreCommand` 인자에 추가 (예: web의 `content/mdx`) — 누락 시 그 경로만 바뀐 커밋이 배포되지 않음

---

## 공통 TypeScript 규칙

- `import type` 필수 (값이 아닌 타입 import 시)
- `any` 사용 금지
- `interface`보다 `type` 선호
- Named export 사용 (default export 금지)

```typescript
// ✅ Good
import type { BlogMetadata } from '@jinho-blog/shared';

// ❌ Bad
import { BlogMetadata } from '@jinho-blog/shared';
```

## Biome 설정

린트·포맷·import 정렬을 Biome 하나로 처리. 루트 [biome.json](biome.json)이 공통 규칙이고 앱은 `extends: "//"`로 상속한다.

| 옵션 | 값 |
|------|-----|
| `indentStyle` / `indentWidth` | `space` / `2` |
| `quoteStyle` | `single` (JSX는 `double`) |
| `arrowParentheses` | `asNeeded` |
| `lineWidth` | `120` |
| `lineEnding` | `lf` |
| `attributePosition` | `multiline` |

- 레이어·슬라이스 경계는 GritQL 플러그인이 검사 (앱에만 적용)
- Tailwind 클래스 정렬·축약·충돌은 앱별 `tailwind.stylesheet` 기준으로 검사
- 규칙 예외는 `// biome-ignore lint/<그룹>/<규칙>: 이유`

## Monorepo 체크리스트

- [ ] 내부 패키지 Public API(`index.ts`)를 통해 import하는가?
- [ ] 패키지 간 순환 의존성이 없는가?
- [ ] 워크스페이스별 경로 별칭이 올바른가?
- [ ] Turbo 빌드 순서를 고려했는가?

### TypeScript 경로 별칭

| 워크스페이스 | 경로 별칭 |
|---|---|
| `apps/web` | `@/*`, `@jinho-blog/shared`, `@jinho-blog/mdx-handler` |
| `apps/ad-blog` | `@/*`, `@jinho-blog/shared`, `@jinho-blog/mdx-handler` |
| `packages/mdx-handler` | `@jinho-blog/shared` |
| `packages/shared` | 없음 |
