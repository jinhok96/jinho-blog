import type { Metadata } from 'next';

import { routes, type SearchParams } from '@jinho-blog/nextjs-routes';
import { PROJECT_CATEGORY_MAP, type ProjectCategory } from '@jinho-blog/shared';

import { JsonLd, SafeHTML, type SelectOption } from '@/core/ui';
import {
  generateCollectionPageJsonLd,
  generatePageMetadata,
  getCanonicalPage,
  nbsp,
  parseSearchParams,
} from '@/core/utils';

import { createProjectsService, type GetProjects } from '@/entities/projects';

import { Pagination } from '@/features/pagination';
import { SelectCategory } from '@/features/selectCategory';
import { SelectSort } from '@/features/selectSort';

import { ProjectsContentSection } from '@/views/projects';

const projectsService = createProjectsService();

const PAGE_DESCRIPTION = '실무와 개인 프로젝트에서 맡은 역할과 문제 해결 과정을 정리한 모음입니다.';

const jsonLd = generateCollectionPageJsonLd({
  title: '프로젝트',
  description: PAGE_DESCRIPTION,
  path: routes({ pathname: '/projects' }),
});

const CATEGORY_OPTIONS: SelectOption<ProjectCategory>[] = [
  { key: 'loword', label: PROJECT_CATEGORY_MAP.loword },
  { key: 'tripmoney', label: PROJECT_CATEGORY_MAP.tripmoney },
  { key: 'personal', label: <SafeHTML html={nbsp(PROJECT_CATEGORY_MAP.personal)} /> },
];

type Props = {
  searchParams: Promise<SearchParams<Record<keyof GetProjects['search'], string | string[] | undefined>>>;
};

// SEO: 페이지네이션은 각 페이지를 canonical로 지정하고, 정렬/필터/검색 결과는 기본 목록으로 정리
export async function generateMetadata({ searchParams }: Props): Promise<Metadata> {
  const page = getCanonicalPage(await searchParams);

  return generatePageMetadata({
    path: routes({ pathname: '/projects', search: { page } }),
    title: page ? `프로젝트 (${page}페이지)` : '프로젝트',
    description: PAGE_DESCRIPTION,
  });
}

export default async function ProjectsListPage({ searchParams }: Props) {
  const { category, sort, tech, page, count, search } = await searchParams;

  const getProjectsParams: GetProjects['search'] = {
    category: parseSearchParams.category(category),
    sort: parseSearchParams.sort(sort),
    tech: parseSearchParams.tech(tech),
    page: parseSearchParams.page(page)?.toString(),
    count: parseSearchParams.count(count)?.toString(),
    search: parseSearchParams.search(search)?.join(','),
  };

  const { items, pagination } = await projectsService.getProjects(getProjectsParams);

  return (
    <div className="flex-col-start size-full gap-6">
      {/* JSON-LD: CollectionPage */}
      <JsonLd jsonLd={jsonLd} />

      <h1 className="font-title-36">프로젝트</h1>

      <div className="z-10 flex-row-center w-full justify-between">
        <SelectCategory
          options={CATEGORY_OPTIONS}
          position="bottomLeft"
        />
        <SelectSort position="bottomRight" />
      </div>

      <ProjectsContentSection projects={items} />

      <Pagination pagination={pagination} />
    </div>
  );
}
