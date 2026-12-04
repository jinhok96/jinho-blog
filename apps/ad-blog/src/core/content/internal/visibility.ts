/**
 * 공개 여부 (빌드 결과·sitemap·RSS·본문 링크 공통 규칙)
 * - 초안(draft)과 예약 글(createdAt이 지금보다 미래)은 개발 서버에서만 노출
 * - 예약 글은 공개 시각 이후 배포(.github/workflows/scheduled-publish.yml)에 나타남
 */
export function isPublicEntry(entry: { draft?: boolean; createdAt: string }, now: number = Date.now()): boolean {
  if (process.env.NODE_ENV === 'development') return true;
  return !entry.draft && new Date(entry.createdAt).getTime() <= now;
}
