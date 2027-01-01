export {
  blogPostingJsonLd,
  type BlogPostingJsonLdParams,
  type BreadcrumbItem,
  breadcrumbJsonLd,
  extractFaq,
  type FaqItem,
  faqJsonLd,
  websiteJsonLd,
} from './internal/buildJsonLd';
export { JsonLd } from './internal/JsonLd';
export { buildMetadata, type BuildMetadataParams, DEFAULT_OG, type OgImage, selectOgImage } from './internal/metadata';
export { absoluteUrl } from './internal/url';
