import { afterEach, describe, expect, it, vi } from 'vitest';

async function loadJsonLd() {
  vi.resetModules();
  vi.stubEnv('NEXT_PUBLIC_SITE_URL', 'https://my-blog.com');
  return import('./buildJsonLd');
}

afterEach(() => {
  vi.unstubAllEnvs();
});

describe('websiteJsonLd', () => {
  it('사이트 이름·URL·언어 포함', async () => {
    const { websiteJsonLd } = await loadJsonLd();

    expect(websiteJsonLd()).toMatchObject({
      '@context': 'https://schema.org',
      '@type': 'WebSite',
      name: 'ToolProof',
      url: 'https://my-blog.com',
      inLanguage: 'en-US',
      publisher: {
        '@type': 'Organization',
        name: 'ToolProof',
        url: 'https://my-blog.com/about',
        publishingPrinciples: 'https://my-blog.com/editorial-policy',
      },
    });
  });
});

describe('blogPostingJsonLd', () => {
  const params = {
    title: '제목',
    description: '설명',
    path: '/posts/hello',
    image: '/_static/mdx/posts/og/hello.jpg',
    publishedTime: '2026-01-01T00:00:00.000Z',
    modifiedTime: '2026-01-02T00:00:00.000Z',
    section: '일반',
    keywords: ['a', 'b'],
  };

  it('Article 리치 결과 필수·권장 필드 포함 (절대 URL)', async () => {
    const { blogPostingJsonLd } = await loadJsonLd();

    expect(blogPostingJsonLd(params)).toMatchObject({
      '@type': 'BlogPosting',
      headline: '제목',
      url: 'https://my-blog.com/posts/hello',
      mainEntityOfPage: { '@type': 'WebPage', '@id': 'https://my-blog.com/posts/hello' },
      image: ['https://my-blog.com/_static/mdx/posts/og/hello.jpg'],
      datePublished: '2026-01-01T00:00:00.000Z',
      dateModified: '2026-01-02T00:00:00.000Z',
      author: {
        '@type': 'Organization',
        name: 'ToolProof',
        url: 'https://my-blog.com/about',
        publishingPrinciples: 'https://my-blog.com/editorial-policy',
      },
      publisher: {
        '@type': 'Organization',
        name: 'ToolProof',
        url: 'https://my-blog.com/about',
        publishingPrinciples: 'https://my-blog.com/editorial-policy',
      },
      articleSection: '일반',
      keywords: 'a, b',
    });
  });

  it('선택 필드가 없으면 생략', async () => {
    const { blogPostingJsonLd } = await loadJsonLd();

    const jsonLd = blogPostingJsonLd({ ...params, image: undefined, section: undefined, keywords: [] });

    expect(jsonLd).not.toHaveProperty('image');
    expect(jsonLd).not.toHaveProperty('articleSection');
    expect(jsonLd).not.toHaveProperty('keywords');
  });
});

describe('breadcrumbJsonLd', () => {
  it('순서대로 position 부여, 절대 URL', async () => {
    const { breadcrumbJsonLd } = await loadJsonLd();

    expect(
      breadcrumbJsonLd([
        { name: 'Home', path: '/' },
        { name: 'AI Tools', path: '/categories/ai-tools' },
      ]).itemListElement,
    ).toEqual([
      { '@type': 'ListItem', position: 1, name: 'Home', item: 'https://my-blog.com' },
      { '@type': 'ListItem', position: 2, name: 'AI Tools', item: 'https://my-blog.com/categories/ai-tools' },
    ]);
  });
});

describe('extractFaq · faqJsonLd', () => {
  const content = [
    '본문',
    '',
    '## FAQ',
    '',
    '### Is it **free**?',
    '',
    'Yes. See [the help page](https://example.com) for `limits`.',
    '',
    '### Does it work offline?',
    '',
    'No.',
    '',
    '## How we tested',
    '',
    '### Not a question',
    '',
    'Ignored.',
  ].join('\n');

  it('FAQ 절의 ### 질문과 답만 뽑고 마크다운 표기를 지움', async () => {
    const { extractFaq } = await loadJsonLd();

    expect(extractFaq(content)).toEqual([
      { question: 'Is it free?', answer: 'Yes. See the help page for limits.' },
      { question: 'Does it work offline?', answer: 'No.' },
    ]);
  });

  it('FAQ 절이 없으면 빈 배열', async () => {
    const { extractFaq } = await loadJsonLd();

    expect(extractFaq('## Intro\n\nText')).toEqual([]);
  });

  it('FAQPage 구조화 데이터', async () => {
    const { faqJsonLd } = await loadJsonLd();

    expect(faqJsonLd([{ question: 'Q?', answer: 'A.' }])).toEqual({
      '@context': 'https://schema.org',
      '@type': 'FAQPage',
      mainEntity: [{ '@type': 'Question', name: 'Q?', acceptedAnswer: { '@type': 'Answer', text: 'A.' } }],
    });
  });
});
