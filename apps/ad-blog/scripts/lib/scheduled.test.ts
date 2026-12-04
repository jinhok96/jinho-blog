import { describe, expect, it } from 'vitest';

import { findDueUrls, parsePostFrontmatter } from './scheduled';

describe('parsePostFrontmatter', () => {
  it('createdAt·draft 읽기 (따옴표·주석 허용)', () => {
    const source = [
      '---',
      'title: A',
      "createdAt: '2026-12-05T13:47:00Z' # 예약",
      'draft: true',
      '---',
      '',
      'createdAt: 본문',
    ].join('\n');

    expect(parsePostFrontmatter(source)).toEqual({ createdAt: '2026-12-05T13:47:00Z', draft: true });
  });

  it('CRLF, draft 없음', () => {
    expect(parsePostFrontmatter('---\r\ncreatedAt: 2026-12-05\r\n---\r\n')).toEqual({
      createdAt: '2026-12-05',
      draft: false,
    });
  });

  it('frontmatter 없음', () => {
    expect(parsePostFrontmatter('본문')).toEqual({ createdAt: null, draft: false });
  });
});

describe('findDueUrls', () => {
  const now = new Date('2026-12-05T14:00:00Z');
  const sitemap = new Set(['https://a.com/posts/live']);

  it('공개 시각이 지났고 sitemap에 없는 글만', () => {
    expect(
      findDueUrls(
        [
          { url: 'https://a.com/posts/live', createdAt: '2026-12-01T00:00:00Z', draft: false },
          { url: 'https://a.com/posts/due', createdAt: '2026-12-05T13:47:00Z', draft: false },
          { url: 'https://a.com/posts/later', createdAt: '2026-12-06T09:12:00Z', draft: false },
          { url: 'https://a.com/posts/draft', createdAt: '2026-12-05T10:00:00Z', draft: true },
          { url: 'https://a.com/posts/broken', createdAt: 'soon', draft: false },
          { url: 'https://a.com/posts/none', createdAt: null, draft: false },
        ],
        sitemap,
        now,
      ),
    ).toEqual(['https://a.com/posts/due']);
  });
});
