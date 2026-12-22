import raw from './generated/catalog.json';

export type Pair = [string, string];
export type Locale = 'en' | 'zh';
export type Page = { locale: Locale; kind: 'home' | 'catalog' | 'resource' | 'direction' | 'metrics' | 'graph' | 'organizations' | 'organization' | 'people' | 'person' | 'missing'; id?: string };
export type Evidence = { url: string; locator: string; kind: 'primary' | 'catalog'; retrieved_at?: string | null };
export type Organization = {
  id: string; slug: string; label: Pair;
  organization_kind: string | null; github: string | null; url: string | null;
  repositories: { name: string; url: string | null; resources: string[] }[];
  resources: string[];
  persons: { person: string; label: Pair; resource: string; evidence: Evidence[] }[];
  evidence: Evidence[]; recorded_at: string | null;
};
export type Person = {
  id: string; slug: string; label: Pair; orcid: string | null;
  card_kind: 'canonical' | 'signature';
  aliases: { id: string; label: Pair; resource_scope: string; basis: string | null; evidence: Evidence[] }[];
  resources: string[];
  affiliations: { organization: string; org_label: Pair; resource: string; evidence: Evidence[] }[];
  evidence: Evidence[]; recorded_at: string | null;
  scope?: string; author_position?: number | null; listed_authors?: number | null;
};
export type Snapshot = {
  stars?: number; pushed_at?: string | null; fetched_at?: string;
  fetch_error?: string | null; archived?: boolean;
};
export type Download = {
  source: { id: string; provider: string; package?: string; repository?: string; period?: string; tag_prefix?: string; asset_pattern?: string };
  snapshot: { value?: number; fetched_at?: string; fetch_error?: string | null; period?: string; start?: string; end?: string; url?: string; asset_count?: number; release_count?: number };
};
export type PaperSnapshot = {
  doi: string | null; provider?: 'openalex'; status?: 'matched' | 'not-found';
  citation_count?: number; url?: string; title?: string; indexed_in?: string | null;
  fetched_at?: string; fetch_error?: string | null;
};
export type ReadingPath = {
  id: string; title: Pair; summary: Pair; prerequisites: Pair;
  steps: { resource: string; why: Pair; focus: Pair }[];
};
export type Resource = {
  id: string; name: string; title: string; date: string | null; date_basis: string;
  direction: string; also_in: string[]; related: string[]; tags: string[]; types: string[];
  summary: Pair; description: Pair; path: string;
  links: { label: string; kind: string; url: string }[];
  repositories: (Snapshot & { name: string })[];
  downloads: Download[];
  paper: PaperSnapshot;
};
export const catalog = raw as unknown as {
  schema_version: number; repository: string; revision: string; working_tree: boolean;
  taxonomy: Record<'directions' | 'tags' | 'types', Record<string, Pair>>;
  resources: Resource[]; reading_paths: ReadingPath[]; organizations: Organization[]; people: Person[];
};
export const index = Object.fromEntries(catalog.resources.map(resource => [resource.id, resource]));
export const orgIndex = Object.fromEntries(catalog.organizations.map(org => [org.slug, org]));
export const peopleIndex = Object.fromEntries(catalog.people.map(person => [person.slug, person]));
export const orgById = Object.fromEntries(catalog.organizations.map(org => [org.id, org]));
export const base = import.meta.env.BASE_URL;
export const local = (path = '') => base + path.replace(/^[/]+/, '');
export const route = (page: Page) => local(page.locale + '/' + (
  page.kind === 'home' ? '' :
  page.kind === 'resource' ? 'resources/' + page.id + '/' :
  page.kind === 'direction' ? 'directions/' + page.id + '/' :
  page.kind === 'organization' ? 'organizations/' + page.id + '/' :
  page.kind === 'person' ? 'people/' + page.id + '/' :
  page.kind + '/'
));
export const text = (locale: Locale, en: string, zh: string) => locale === 'zh' ? zh : en;
export const label = (pair: Pair, locale: Locale) => pair[locale === 'zh' ? 1 : 0];
export const repoLink = (suffix = '') => catalog.repository ? catalog.repository + suffix : '';
export { isBenchmark } from './lib/catalog-state';

export function parsePage(path: string): Page {
  const parts = path.slice(base.length).split('/').filter(Boolean);
  const locale = parts[0] === 'zh' ? 'zh' : 'en';
  if (!parts.length || parts.length === 1 && ['en', 'zh'].includes(parts[0])) return { locale, kind: 'home' };
  if (!['en', 'zh'].includes(parts[0])) return { locale, kind: 'missing' };
  if (parts.length === 2 && ['catalog', 'metrics', 'graph', 'organizations', 'people'].includes(parts[1])) return { locale, kind: parts[1] as 'catalog' | 'metrics' | 'graph' | 'organizations' | 'people' };
  if (parts.length === 3 && parts[1] === 'resources' && index[parts[2]]) return { locale, kind: 'resource', id: parts[2] };
  if (parts.length === 3 && parts[1] === 'directions' && catalog.taxonomy.directions[parts[2]]) return { locale, kind: 'direction', id: parts[2] };
  if (parts.length === 3 && parts[1] === 'organizations' && orgIndex[parts[2]]) return { locale, kind: 'organization', id: parts[2] };
  if (parts.length === 3 && parts[1] === 'people' && peopleIndex[parts[2]]) return { locale, kind: 'person', id: parts[2] };
  return { locale, kind: 'missing' };
}
