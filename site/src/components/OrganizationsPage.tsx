import type { ReactNode } from 'react';
import { ArrowRightIcon, NetworkIcon } from 'lucide-react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Separator } from '@/components/ui/separator';
import { External } from '@/components/resource';
import { catalog, index, label, orgIndex, route, text, type Locale, type Organization, type Pair, type Page } from '@/model';

const KINDS: Record<string, Pair> = {
  'github-organization': ['GitHub organization', 'GitHub 组织账号'],
  'research-lab': ['Research lab', '研究实验室'],
  'company': ['Company', '公司'],
  'university': ['University', '高校'],
  'laboratory': ['Laboratory', '实验室'],
};
const kindLabel = (kind: string | null, locale: Locale) =>
  label(KINDS[kind || ''] || [kind || 'Organization', kind || '机构'], locale);

function Panel({ title, children }: { title: string; children: ReactNode }) {
  return <Card className="detail-panel" size="sm">
    <CardHeader><CardTitle asChild><h2>{title}</h2></CardTitle></CardHeader>
    <CardContent>{children}</CardContent>
  </Card>;
}

function EvidenceList({ evidence, locale }: { evidence: Organization['evidence']; locale: Locale }) {
  const l = (en: string, zh: string) => text(locale, en, zh);
  return <div className="source-links">{evidence.map((source, i) => <div className="repo-stat" key={source.url + i}>
    <External href={source.url} locale={locale} kind="evidence">{source.url}</External>
    <small>{source.locator}</small>
    <small>{source.kind === 'primary' ? l('Primary source', '原始来源') : l('Catalog', '目录')}{source.retrieved_at ? ' · ' + l('Fetched (UTC): ', '采集（UTC）：') + source.retrieved_at : ''}</small>
  </div>)}</div>;
}

function OrganizationDetail({ org, locale }: { org: Organization; locale: Locale }) {
  const l = (en: string, zh: string) => text(locale, en, zh);
  return <>
    <nav className="breadcrumb" aria-label={l('Breadcrumb', '当前位置')}><a href={route({ locale, kind: 'organizations' })}>{l('Organizations', '机构')}</a><span>/</span><span>{label(org.label, locale)}</span></nav>
    <div className="detail-heading"><p className="eyebrow">{kindLabel(org.organization_kind, locale)}</p><h1>{label(org.label, locale)}</h1>
      {org.github && org.url && <p className="lead"><External href={org.url} locale={locale} kind="organization">github.com/{org.github}</External></p>}
      <a className="graph-detail-link" href={route({ locale, kind: 'graph' }) + '?selected=' + encodeURIComponent(org.id)}><NetworkIcon aria-hidden="true" />{l('Explore in the progress graph', '在进展图谱中探索')} →</a>
    </div>
    <Separator />
    <div className="detail-layout"><article className="prose">
      <section><h2>{l('Repositories and resources', '仓库与资源')}</h2>
        {org.repositories.length ? org.repositories.map(repo => <div className="org-repository" key={repo.name}>
          <h3>{repo.url ? <External href={repo.url} locale={locale} kind="repository">{repo.name}</External> : repo.name}</h3>
          {repo.resources.length ? <div className="related">{repo.resources.map(rid => <a key={rid} href={route({ locale, kind: 'resource', id: rid })}>{index[rid].name}<ArrowRightIcon aria-hidden="true" /></a>)}</div>
            : <p className="fine-print">{l('No catalog resource links this repository yet.', '暂无目录资源链接该仓库。')}</p>}
        </div>) : <p>{l('No owned repository recorded.', '暂未记录名下仓库。')}</p>}
      </section>
      <section><h2>{l('Paper-scoped affiliations', '论文署名机构')}</h2>
        {org.persons.length ? <ul className="org-affiliations">{org.persons.map(person => <li key={person.person + person.resource}>
          <span>{label(person.label, locale)}</span>
          {person.resource && index[person.resource] && <a href={route({ locale, kind: 'resource', id: person.resource })}>{index[person.resource].name}<ArrowRightIcon aria-hidden="true" /></a>}
        </li>)}</ul> : <p>{l('No reviewed affiliation recorded.', '暂未记录经过审阅的署名机构关系。')}</p>}
        <p className="fine-print">{l('Affiliations are scoped to the named paper’s author block; they do not establish current employment.', '署名关系限定于所标注论文的作者块，不代表当前雇佣关系。')}</p>
      </section>
    </article><aside className="detail-sidebar">
      <Panel title={l('Evidence', '来源依据')}><EvidenceList evidence={org.evidence} locale={locale} /></Panel>
      <Panel title={l('About this card', '关于本卡片')}>
        <p className="fine-print">{l('This card aggregates recorded graph evidence: verified GitHub organization accounts and reviewed institutions. An account is not inferred to be a company or university, and absence of a link is not evidence that no relationship exists.', '本卡片聚合已记录的图谱证据：已核实的 GitHub 组织账号与经过审阅的机构。不据账号推断公司或高校身份；缺少连线不代表不存在关系。')}</p>
        {org.recorded_at && <p className="fine-print">{l('Recorded (UTC): ', '采集时间（UTC）：')}{org.recorded_at}</p>}
      </Panel>
    </aside></div>
  </>;
}

export function OrganizationsPage({ page }: { page: Page }) {
  const { locale } = page;
  const l = (en: string, zh: string) => text(locale, en, zh);
  if (page.kind === 'organization') {
    const org = orgIndex[page.id!];
    return org ? <OrganizationDetail org={org} locale={locale} /> : <p>{l('Organization not found.', '未找到该机构。')}</p>;
  }
  const orgs = catalog.organizations;
  return <section className="catalog-section">
    <div className="section-heading"><div><p className="eyebrow">{l('THE PEOPLE AND TEAMS', '机构与团队')}</p><h1>{l('Organizations', '机构')}</h1></div>
      <span className="count">{orgs.length} {l('organizations', '个机构')}</span></div>
    <p className="catalog-intro">{l('Verified GitHub organization accounts and reviewed institutions behind the catalog. Each card aggregates recorded repositories, the resources that link them, and paper-scoped affiliations.', '目录背后的已核实 GitHub 组织账号与经过审阅的机构。每张卡片聚合已记录的仓库、链接这些仓库的资源，以及限定论文的署名关系。')}</p>
    <div className="resource-grid">{orgs.map(org => <Card className="resource-card" role="article" size="sm" key={org.slug}>
      <CardHeader className="flex flex-1 flex-col gap-4">
        <div className="card-meta"><span>{kindLabel(org.organization_kind, locale)}</span><span>{org.resources.length} {l('resources', '项资源')}</span></div>
        <CardTitle asChild><h3><a className="card-title-link" href={route({ locale, kind: 'organization', id: org.slug })}>{label(org.label, locale)}<ArrowRightIcon aria-hidden="true" /></a></h3></CardTitle>
        <CardDescription>{org.github ? l('Verified GitHub organization account; no company or university identity inferred.', '已核实的 GitHub 组织账号；未据此推断公司或学校身份。') : l('Reviewed institution from primary-source evidence.', '来自原始来源证据、经过审阅的机构。')}</CardDescription>
      </CardHeader>
      <CardContent>{org.github && org.url && <External href={org.url} locale={locale} kind="organization">github.com/{org.github}</External>}</CardContent>
    </Card>)}</div>
    <p className="fine-print">{l('Cards aggregate recorded graph evidence and are not a complete directory of an organization’s work. Affiliations are scoped to specific papers; missing links do not prove absence of a relationship.', '卡片聚合已记录的图谱证据，并非机构全部工作的完整名录。署名关系限定于具体论文；缺少连线不证明关系不存在。')}</p>
  </section>;
}
