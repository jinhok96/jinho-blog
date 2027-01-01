import * as fs from 'node:fs';
import * as path from 'node:path';
import { setTimeout as sleep } from 'node:timers/promises';

import { SITE_INDEXABLE, SITE_URL } from '../src/core/config';
import { contentConfig } from '../src/core/content';
import { absoluteUrl } from '../src/core/seo';
import { contentFileToPath, parseSitemapUrls, submitIndexNow } from './lib/indexnow';
import { type DueCandidate, findDueUrls, parsePostFrontmatter } from './lib/scheduled';

/** 재배포 후 sitemap 반영 확인 간격·최대 대기 (Vercel 빌드 수 분) */
const POLL_MS = 30_000;
const MAX_WAIT_MS = 20 * 60_000;

async function fetchSitemapUrls(): Promise<Set<string>> {
  const response = await fetch(`${absoluteUrl('/sitemap.xml')}?t=${Date.now()}`, { cache: 'no-store' });
  if (!response.ok) throw new Error(`sitemap 조회 실패 (${response.status})`);
  return new Set(parseSitemapUrls(await response.text()));
}

/** content/posts/*.mdx → URL·createdAt·draft */
function readCandidates(): DueCandidate[] {
  const dir = path.posix.join(contentConfig.contentDir, 'posts');

  return fs.readdirSync(dir).flatMap(fileName => {
    const sitePath = contentFileToPath(path.posix.join(dir, fileName), contentConfig);
    if (!sitePath) return [];
    return [{ url: absoluteUrl(sitePath), ...parsePostFrontmatter(fs.readFileSync(path.join(dir, fileName), 'utf8')) }];
  });
}

/**
 * 예약 글 공개 (GitHub Actions scheduled-publish.yml, 매시간)
 * 1. 공개 시각(createdAt)이 지났는데 배포된 sitemap에 없는 글을 찾음
 * 2. Vercel 배포 훅으로 재배포 (같은 커밋을 새로 빌드 → 빌드 시각 기준으로 글이 나타남)
 * 3. sitemap에 나타나면 IndexNow 제출 (재배포는 git 변경이 없어 indexnow.yml이 제출하지 않음)
 * - PUBLISH_DRY_RUN=true: 대상만 출력
 */
async function main() {
  if (!SITE_INDEXABLE) throw new Error('NEXT_PUBLIC_SITE_URL이 설정되지 않았습니다.');

  const due = findDueUrls(readCandidates(), await fetchSitemapUrls(), new Date());
  if (due.length === 0) {
    console.log('[publish-due] 공개할 예약 글 없음');
    return;
  }

  console.log(`[publish-due] 공개 시각이 지난 글 ${due.length}건:\n${due.join('\n')}`);
  if (process.env.PUBLISH_DRY_RUN === 'true') return;

  const hook = process.env.VERCEL_DEPLOY_HOOK_URL;
  if (!hook) throw new Error('VERCEL_DEPLOY_HOOK_URL secret이 없어 재배포할 수 없습니다 (experiment/user-todos.md).');

  const response = await fetch(hook, { method: 'POST' });
  if (!response.ok) throw new Error(`배포 훅 호출 실패 (${response.status})`);
  console.log('[publish-due] 재배포 요청 완료 → sitemap 반영 대기');

  for (let waited = 0; waited < MAX_WAIT_MS; waited += POLL_MS) {
    await sleep(POLL_MS);
    const sitemap = await fetchSitemapUrls();
    if (due.every(url => sitemap.has(url))) {
      await submitIndexNow(SITE_URL, due);
      return;
    }
  }

  throw new Error('재배포 후에도 sitemap에 나타나지 않음 (Vercel 배포 확인)');
}

main().catch(error => {
  console.error('❌ 예약 글 공개 실패:', error);
  process.exit(1);
});
