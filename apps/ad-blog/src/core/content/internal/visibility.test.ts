import { afterEach, describe, expect, it, vi } from 'vitest';

import { isPublicEntry } from './visibility';

const NOW = new Date('2026-06-01T12:00:00.000Z').getTime();

afterEach(() => {
  vi.unstubAllEnvs();
});

describe('isPublicEntry', () => {
  it('공개 시각이 지났고 초안이 아니면 공개', () => {
    expect(isPublicEntry({ createdAt: '2026-06-01T12:00:00.000Z' }, NOW)).toBe(true);
    expect(isPublicEntry({ createdAt: '2026-05-01T00:00:00.000Z', draft: false }, NOW)).toBe(true);
  });

  it('예약 글(미래 createdAt)·초안은 비공개', () => {
    expect(isPublicEntry({ createdAt: '2026-06-01T12:01:00.000Z' }, NOW)).toBe(false);
    expect(isPublicEntry({ createdAt: '2026-05-01T00:00:00.000Z', draft: true }, NOW)).toBe(false);
  });

  it('개발 서버에서는 모두 공개', () => {
    vi.stubEnv('NODE_ENV', 'development');

    expect(isPublicEntry({ createdAt: '2026-06-01T12:01:00.000Z', draft: true }, NOW)).toBe(true);
  });
});
