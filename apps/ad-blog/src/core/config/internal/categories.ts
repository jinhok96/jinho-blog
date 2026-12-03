/**
 * 카테고리 정의 (slug → 표시 정보)
 * - slug는 URL(`/categories/{slug}`)과 글 frontmatter `category`에 사용 (영문 소문자·숫자·하이픈)
 * - description은 카테고리 페이지 메타 설명으로 사용 (페이지마다 고유한 설명이 SEO에 유리)
 */
export const CATEGORY_MAP = {
  'ai-tools': {
    name: 'AI Privacy & Offline AI',
    description:
      'Turn off Gemini, Copilot, Apple Intelligence and Meta AI, control what AI keeps about you, and run free AI tools offline on your own PC.',
  },
  software: {
    name: 'AI in Browsers',
    description:
      "How to turn off or limit the AI built into Chrome, Edge, Firefox, Brave and DuckDuckGo, checked against each browser's own settings.",
  },
  news: {
    name: 'AI Privacy News',
    description:
      'Changes to the AI features in everyday apps and what they mean for your privacy: what changed, who it affects, and what to do now.',
  },
} as const satisfies Record<string, { name: string; description: string }>;

export type Category = keyof typeof CATEGORY_MAP;

export const CATEGORIES = Object.keys(CATEGORY_MAP) as Category[];
