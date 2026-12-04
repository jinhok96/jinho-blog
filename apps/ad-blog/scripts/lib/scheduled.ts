/**
 * 예약 공개 (createdAt이 미래인 글)
 * - 빌드는 createdAt이 지난 글만 내보내므로(post service isVisible) 공개 시각이 지나면 재배포가 필요
 * - 판단 기준은 배포된 sitemap: 공개 시각이 지났는데 sitemap에 없는 글 = 재배포 대상
 */

export type PostFrontmatter = { createdAt: string | null; draft: boolean };
export type DueCandidate = { url: string; createdAt: string | null; draft: boolean };

/** MDX 원문 → createdAt·draft (레지스트리 빌드 없이 읽기 위한 최소 파서) */
export function parsePostFrontmatter(source: string): PostFrontmatter {
  const block = /^---\r?\n([\s\S]*?)\r?\n---/.exec(source)?.[1] ?? '';
  const field = (name: string) =>
    new RegExp(`^${name}:\\s*['"]?([^'"\\r\\n#]+?)['"]?\\s*(?:#.*)?$`, 'm').exec(block)?.[1] ?? null;

  return { createdAt: field('createdAt'), draft: field('draft') === 'true' };
}

/** 공개 시각이 지났는데 배포된 sitemap에 없는 글 URL (초안·날짜 없는 글 제외) */
export function findDueUrls(candidates: DueCandidate[], sitemapUrls: ReadonlySet<string>, now: Date): string[] {
  return candidates
    .filter(({ url, createdAt, draft }) => {
      if (draft || !createdAt) return false;
      const time = new Date(createdAt).getTime();
      return !Number.isNaN(time) && time <= now.getTime() && !sitemapUrls.has(url);
    })
    .map(({ url }) => url);
}
