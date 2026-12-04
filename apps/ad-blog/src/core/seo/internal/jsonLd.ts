import type { BlogPosting, BreadcrumbList, FAQPage, Organization, Person, WebSite, WithContext } from 'schema-dts';

import { AUTHOR_NAME, AUTHOR_SAME_AS, AUTHOR_TYPE, SITE_DESCRIPTION, SITE_LANGUAGE, SITE_NAME } from '../../config';
import { absoluteUrl } from './url';

/**
 * 작성자·발행자 (AUTHOR_TYPE에 따라 Person 또는 Organization)
 */
function author(): Person | Organization {
  return {
    '@type': AUTHOR_TYPE,
    name: AUTHOR_NAME,
    url: absoluteUrl('/about'),
    // 편집 원칙 페이지 (작성·검증·수정 기준 공개)
    publishingPrinciples: absoluteUrl('/editorial-policy'),
    ...(AUTHOR_SAME_AS.length > 0 && { sameAs: AUTHOR_SAME_AS }),
  };
}

/**
 * 사이트 정보 (홈)
 */
export function websiteJsonLd(): WithContext<WebSite> {
  return {
    '@context': 'https://schema.org',
    '@type': 'WebSite',
    name: SITE_NAME,
    description: SITE_DESCRIPTION,
    url: absoluteUrl('/'),
    inLanguage: SITE_LANGUAGE,
    publisher: author(),
  };
}

export type BlogPostingJsonLdParams = {
  title: string;
  description: string;
  /** 글 경로 (예: '/posts/slug') */
  path: string;
  /** 대표 이미지 (사이트 경로 또는 절대 URL) */
  image?: string;
  publishedTime: string;
  modifiedTime: string;
  /** 카테고리 표시 이름 */
  section?: string;
  keywords?: string[];
};

/**
 * 글 구조화 데이터 (Google Article 리치 결과)
 */
export function blogPostingJsonLd({
  title,
  description,
  path,
  image,
  publishedTime,
  modifiedTime,
  section,
  keywords,
}: BlogPostingJsonLdParams): WithContext<BlogPosting> {
  const url = absoluteUrl(path);

  return {
    '@context': 'https://schema.org',
    '@type': 'BlogPosting',
    headline: title,
    description,
    url,
    mainEntityOfPage: { '@type': 'WebPage', '@id': url },
    ...(image && { image: [absoluteUrl(image)] }),
    datePublished: publishedTime,
    dateModified: modifiedTime,
    inLanguage: SITE_LANGUAGE,
    author: author(),
    publisher: author(),
    ...(section && { articleSection: section }),
    ...(keywords && keywords.length > 0 && { keywords: keywords.join(', ') }),
  };
}

export type BreadcrumbItem = {
  name: string;
  /** 사이트 경로 (예: '/categories/general') */
  path: string;
};

/**
 * 탐색 경로 구조화 데이터 (검색 결과의 경로 표시)
 */
export function breadcrumbJsonLd(items: BreadcrumbItem[]): WithContext<BreadcrumbList> {
  return {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: items.map((item, index) => ({
      '@type': 'ListItem',
      position: index + 1,
      name: item.name,
      item: absoluteUrl(item.path),
    })),
  };
}

export type FaqItem = {
  question: string;
  answer: string;
};

/** 마크다운 인라인 표기(링크·굵게·기울임·코드)를 일반 텍스트로 */
function plainText(markdown: string): string {
  return markdown
    .replace(/!\[[^\]]*\]\([^)]*\)/g, '')
    .replace(/\[([^\]]+)\]\([^)]*\)/g, '$1')
    .replace(/<[^>]+>/g, '')
    .replace(/(\*\*|__|\*|_|`)/g, '')
    .replace(/\s+/g, ' ')
    .trim();
}

/**
 * MDX 본문의 `## FAQ` 절에서 질문(`###`)과 답(다음 `###`·`##` 전까지의 문단)을 뽑음
 * - 2026-12-04 사용자 결정(블로그 강의 스킬 전면 적용): FAQ 스키마 생성
 */
export function extractFaq(content: string): FaqItem[] {
  const section = content.split(/\r?\n## /).find(part => /^FAQ\s*(\r?\n|$)/.test(part));
  if (!section) return [];

  return section
    .split(/\r?\n### /)
    .slice(1)
    .map(block => {
      const [heading, ...rest] = block.split(/\r?\n/);
      return { question: plainText(heading), answer: plainText(rest.join(' ')) };
    })
    .filter(item => item.question && item.answer);
}

/**
 * FAQ 구조화 데이터
 */
export function faqJsonLd(items: FaqItem[]): WithContext<FAQPage> {
  return {
    '@context': 'https://schema.org',
    '@type': 'FAQPage',
    mainEntity: items.map(item => ({
      '@type': 'Question',
      name: item.question,
      acceptedAnswer: { '@type': 'Answer', text: item.answer },
    })),
  };
}
