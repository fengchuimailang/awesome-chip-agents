import type { ReactNode } from 'react';
import { ArrowRightIcon, NetworkIcon } from 'lucide-react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Separator } from '@/components/ui/separator';
import { External } from '@/components/resource';
import { catalog, index, label, orgById, peopleIndex, route, text, type Locale, type Pair, type Page, type Person } from '@/model';

const BASIS: Record<string, Pair> = {
  'orcid-work-match': ['ORCID work match', 'ORCID 作品匹配'],
  'editorial-approved-name-affiliation': ['Editorial approval (name + affiliation)', '编辑认可（同名 + 机构）'],
};
const basisLabel = (basis: string | null, locale: Locale) =>
  label(BASIS[basis || ''] || [basis || 'Reviewed mapping', basis || '经过审阅的映射'], locale);

function Panel({ title, children }: { title: string; children: ReactNode }) {
  return <Card className="detail-panel" size="sm">
    <CardHeader><CardTitle asChild><h2>{title}</h2></CardTitle></CardHeader>
    <CardContent>{children}</CardContent>
  </Card>;
}

function PersonDetail({ person, locale }: { person: Person; locale: Locale }) {
  const l = (en: string, zh: string) => text(locale, en, zh);
  return <>
    <nav className="breadcrumb" aria-label={l('Breadcrumb', '当前位置')}><a href={route({ locale, kind: 'people' })}>{l('People', '人物')}</a><span>/</span><span>{label(person.label, locale)}</span></nav>
    <div className="detail-heading"><p className="eyebrow">{l('Reviewed identity', '经过审阅的身份')}</p><h1>{label(person.label, locale)}</h1>
      {person.orcid && <p className="lead"><External href={'https://orcid.org/' + person.orcid} locale={locale} kind="orcid">ORCID: {person.orcid}</External></p>}
      <a className="graph-detail-link" href={route({ locale, kind: 'graph' }) + '?selected=' + encodeURIComponent(person.id)}><NetworkIcon aria-hidden="true" />{l('Explore in the progress graph', '在进展图谱中探索')} →</a>
    </div>
    <Separator />
    <div className="detail-layout"><article className="prose">
      <section><h2>{l('Authored resources', '署名资源')}</h2>
        {person.resources.length ? <div className="related">{person.resources.map(rid => <a key={rid} href={route({ locale, kind: 'resource', id: rid })}>{index[rid].name}<ArrowRightIcon aria-hidden="true" /></a>)}</div>
          : <p>{l('No authored resource recorded.', '暂未记录署名资源。')}</p>}
      </section>
      <section><h2>{l('Identity mappings', '身份映射')}</h2>
        <ul className="org-affiliations">{person.aliases.map(alias => <li key={alias.id}>
          <span>{label(alias.label, locale)}</span>
          {alias.resource_scope && index[alias.resource_scope] && <a href={route({ locale, kind: 'resource', id: alias.resource_scope })}>{index[alias.resource_scope].name}<ArrowRightIcon aria-hidden="true" /></a>}
          <span className="fine-print">{basisLabel(alias.basis, locale)}</span>
        </li>)}</ul>
        <p className="fine-print">{l('Same-name authors stay separate until a reviewed identity mapping with primary evidence exists; collective authors are not listed.', '同名作者在具备原始证据的审阅身份映射核实前保持隔离；集体署名不予列出。')}</p>
      </section>
      <section><h2>{l('Paper-scoped affiliations', '论文署名机构')}</h2>
        {person.affiliations.length ? <ul className="org-affiliations">{person.affiliations.map(aff => <li key={aff.organization + aff.resource}>
          {orgById[aff.organization] ? <a href={route({ locale, kind: 'organization', id: orgById[aff.organization].slug })}>{label(aff.org_label, locale)}<ArrowRightIcon aria-hidden="true" /></a> : <span>{label(aff.org_label, locale)}</span>}
          {aff.resource && index[aff.resource] && <a href={route({ locale, kind: 'resource', id: aff.resource })}>{index[aff.resource].name}<ArrowRightIcon aria-hidden="true" /></a>}
        </li>)}</ul> : <p>{l('No reviewed affiliation recorded.', '暂未记录经过审阅的署名机构关系。')}</p>}
        <p className="fine-print">{l('Affiliations are scoped to the named paper’s author block; they do not establish current employment.', '署名关系限定于所标注论文的作者块，不代表当前雇佣关系。')}</p>
      </section>
    </article><aside className="detail-sidebar">
      <Panel title={l('Evidence', '来源依据')}><div className="source-links">{person.evidence.map((source, i) => <div className="repo-stat" key={source.url + i}>
        <External href={source.url} locale={locale} kind="evidence">{source.url}</External>
        <small>{source.locator}</small>
        <small>{source.kind === 'primary' ? l('Primary source', '原始来源') : l('Catalog', '目录')}{source.retrieved_at ? ' · ' + l('Fetched (UTC): ', '采集（UTC）：') + source.retrieved_at : ''}</small>
      </div>)}</div></Panel>
      <Panel title={l('About this card', '关于本卡片')}>
        <p className="fine-print">{l('This card aggregates reviewed identity mappings against primary evidence. It is not a complete bibliography, and missing links do not prove absence of a relationship.', '本卡片聚合经原始证据审阅的身份映射，并非完整著作目录；缺少连线不证明关系不存在。')}</p>
        {person.recorded_at && <p className="fine-print">{l('Recorded (UTC): ', '采集时间（UTC）：')}{person.recorded_at}</p>}
      </Panel>
    </aside></div>
  </>;
}

export function PeoplePage({ page }: { page: Page }) {
  const { locale } = page;
  const l = (en: string, zh: string) => text(locale, en, zh);
  if (page.kind === 'person') {
    const person = peopleIndex[page.id!];
    return person ? <PersonDetail person={person} locale={locale} /> : <p>{l('Person not found.', '未找到该人物。')}</p>;
  }
  const people = catalog.people;
  return <section className="catalog-section">
    <div className="section-heading"><div><p className="eyebrow">{l('THE RESEARCHERS', '研究者')}</p><h1>{l('People', '人物')}</h1></div>
      <span className="count">{people.length} {l('people', '位人物')}</span></div>
    <p className="catalog-intro">{l('Canonical identities reviewed against primary evidence (such as an ORCID record) and linked to paper-scoped author nodes. Same-name authors remain separate until a verified identity mapping exists; collective authors are not listed.', '经原始证据（如 ORCID 记录）审阅的规范身份，并链接到按论文隔离的署名节点。同名作者在身份映射核实前保持隔离；集体署名不予列出。')}</p>
    {people.length ? <div className="resource-grid">{people.map(person => <Card className="resource-card" role="article" size="sm" key={person.slug}>
      <CardHeader className="flex flex-1 flex-col gap-4">
        <div className="card-meta"><span>{l('Reviewed identity', '经过审阅的身份')}</span><span>{person.resources.length} {l('resources', '项资源')}</span></div>
        <CardTitle asChild><h3><a className="card-title-link" href={route({ locale, kind: 'person', id: person.slug })}>{label(person.label, locale)}<ArrowRightIcon aria-hidden="true" /></a></h3></CardTitle>
        <CardDescription>{person.orcid ? 'ORCID: ' + person.orcid : l('Reviewed identity mapping', '经过审阅的身份映射')}</CardDescription>
      </CardHeader>
      <CardContent>{person.orcid && <External href={'https://orcid.org/' + person.orcid} locale={locale} kind="orcid">orcid.org/{person.orcid}</External>}</CardContent>
    </Card>)}</div> : <p>{l('Reviewed person identities will appear here once recorded.', '记录经过审阅的人物身份后，将在这里展示。')}</p>}
    <p className="fine-print">{l('Cards aggregate reviewed identity mappings and are not a complete bibliography. Affiliations are scoped to specific papers; missing links do not prove absence of a relationship.', '卡片聚合经过审阅的身份映射，并非完整著作目录。署名关系限定于具体论文；缺少连线不证明关系不存在。')}</p>
  </section>;
}
