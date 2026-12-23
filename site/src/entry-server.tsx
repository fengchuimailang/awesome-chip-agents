import { PassThrough } from 'node:stream';
import { renderToPipeableStream } from 'react-dom/server';
import App from './App';
import { catalog, label, orgIndex, peopleIndex, route, text, type Page } from './model';

export const pages: Page[] = (['en', 'zh'] as const).flatMap(locale => [
  { locale, kind: 'home' as const }, { locale, kind: 'catalog' as const }, { locale, kind: 'metrics' as const },
  { locale, kind: 'graph' as const }, { locale, kind: 'organizations' as const }, { locale, kind: 'people' as const },
  ...Object.keys(catalog.taxonomy.directions).map(id => ({ locale, kind: 'direction' as const, id })),
  ...catalog.resources.map(resource => ({ locale, kind: 'resource' as const, id: resource.id })),
  ...catalog.organizations.map(org => ({ locale, kind: 'organization' as const, id: org.slug })),
  ...catalog.people.map(person => ({ locale, kind: 'person' as const, id: person.slug })),
]);
export { route };

export async function render(page: Page) {
  const resource = page.kind === 'resource' ? catalog.resources.find(resource => resource.id === page.id) : undefined;
  const org = page.kind === 'organization' ? orgIndex[page.id!] : undefined;
  const person = page.kind === 'person' ? peopleIndex[page.id!] : undefined;
  const title = resource?.name || (org ? label(org.label, page.locale) : person ? label(person.label, page.locale) :
    page.kind === 'direction' ? label(catalog.taxonomy.directions[page.id!], page.locale) :
    page.kind === 'organizations' ? text(page.locale, 'Organizations', '机构') :
    page.kind === 'people' ? text(page.locale, 'People', '人物') :
    text(page.locale, page.kind === 'graph' ? 'Progress graph' : page.kind === 'metrics' ? 'Metrics' : 'Resources for chip design agents', page.kind === 'graph' ? '进展图谱' : page.kind === 'metrics' ? '数据与统计' : '芯片设计 Agent 资源库'));
  const html = await new Promise<string>((resolve, reject) => {
    const output = new PassThrough();
    const chunks: Buffer[] = [];
    output.on('data', chunk => chunks.push(Buffer.from(chunk)));
    output.on('end', () => resolve(Buffer.concat(chunks).toString('utf8')));
    output.on('error', reject);
    const stream = renderToPipeableStream(<App page={page} />, {
      onAllReady() { stream.pipe(output); },
      onShellError: reject,
      onError: reject,
    });
  });
  return {
    html, path: route(page),
    title: title + ' · Awesome Chip Agents',
    description: resource ? label(resource.summary, page.locale) :
      page.kind === 'organization' || page.kind === 'organizations' ? text(page.locale,
        'Verified GitHub organization accounts and reviewed institutions behind the chip agent catalog, with recorded repositories, resources, and paper-scoped affiliations.',
        '芯片 Agent 目录背后已核实的 GitHub 组织账号与经过审阅的机构，聚合已记录的仓库、资源与限定论文的署名关系。') :
      page.kind === 'person' || page.kind === 'people' ? text(page.locale,
        'Canonical researcher identities reviewed against primary evidence, linking paper-scoped author nodes to authored resources and paper-scoped affiliations.',
        '经原始证据审阅的研究者规范身份，将按论文隔离的署名节点链接到署名资源与限定论文的署名机构。') :
      text(page.locale,
        'Explore papers, tools, benchmarks, and infrastructure for LLM agents in chip design.',
        '探索芯片设计 LLM Agent 的论文、工具、评测基准与基础设施。'),
  };
}
