import assert from 'node:assert/strict';
import { readFile, access } from 'node:fs/promises';
import { join } from 'node:path';
import { profileScales, resourceProfile } from '../src/lib/resource-profile.ts';

const data = JSON.parse(await readFile('src/generated/catalog.json', 'utf8'));
const base = process.env.SITE_BASE || '/';
const socialImage = 'social-preview.png';
const scales = profileScales(data.resources);
const profiles = data.resources.filter(resource => resourceProfile(resource, scales));
await access(join('dist', socialImage));
let count = 0;
for (const locale of ['en', 'zh']) {
  const graphHtml = await readFile(join('dist', locale, 'graph', 'index.html'), 'utf8');
  assert.ok(graphHtml.includes(locale === 'zh' ? '进展图谱' : 'Progress graph'), locale + ': graph heading missing');
  assert.ok(graphHtml.includes('graph-relation-list') && graphHtml.includes('class="graph-entity-list"'), locale + ': accessible graph lists missing');
  assert.ok(graphHtml.includes('id="page-data"') && graphHtml.includes('"kind":"graph"'), locale + ': graph hydration route missing');
  for (const resource of data.resources) assert.ok(graphHtml.includes(base + locale + '/resources/' + resource.id + '/'), locale + ': no-JavaScript graph resource missing: ' + resource.id);
  for (const match of graphHtml.matchAll(/href="([^"]+)"/g)) {
    const href = match[1].split(/[?#]/)[0];
    if (href.startsWith(base) && !href.startsWith('//')) await access(join('dist', href.slice(base.length), href.endsWith('/') ? 'index.html' : ''));
  }
  const catalogHtml = await readFile(join('dist', locale, 'catalog', 'index.html'), 'utf8');
  assert.equal([...catalogHtml.matchAll(/role="article"/g)].length, data.resources.length, locale + ': no-JavaScript catalog must include every resource');
  assert.equal([...catalogHtml.matchAll(/class="resource-profile"/g)].length, profiles.length, locale + ': profiles must render without JavaScript');
  const metricsHtml = await readFile(join('dist', locale, 'metrics', 'index.html'), 'utf8');
  assert.ok(metricsHtml.includes('id="resource-profiles"'), locale + ': profile explanation anchor missing');
  for (const resource of profiles) assert.ok(catalogHtml.includes('class="resource-profile" data-resource="' + resource.id + '"'), locale + ': resource profile missing');
  const homeHtml = await readFile(join('dist', locale, 'index.html'), 'utf8');
  assert.ok(homeHtml.includes('?q=mcp&amp;collection=tools'), locale + ': MCP shortcut missing');
  assert.ok(homeHtml.includes('good%20first%20issue'), locale + ': first contribution link missing');
  for (const path of data.reading_paths) {
    assert.ok(homeHtml.includes('id="' + path.id + '"'), locale + ': reading path missing');
    for (const step of path.steps) assert.ok(homeHtml.includes(base + locale + '/resources/' + step.resource + '/'), locale + ': reading step missing');
  }
  const orgIndexHtml = await readFile(join('dist', locale, 'organizations', 'index.html'), 'utf8');
  assert.ok(orgIndexHtml.includes(locale === 'zh' ? '机构' : 'Organizations'), locale + ': organizations heading missing');
  assert.ok(orgIndexHtml.includes('id="page-data"') && orgIndexHtml.includes('"kind":"organizations"'), locale + ': organizations hydration route missing');
  assert.equal([...orgIndexHtml.matchAll(/role="article"/g)].length, data.organizations.length, locale + ': no-JavaScript organizations index must include every organization');
  for (const match of orgIndexHtml.matchAll(/href="([^"]+)"/g)) {
    const href = match[1].split(/[?#]/)[0];
    if (href.startsWith(base) && !href.startsWith('//')) await access(join('dist', href.slice(base.length), href.endsWith('/') ? 'index.html' : ''));
  }
  for (const org of data.organizations) {
    assert.ok(orgIndexHtml.includes(base + locale + '/organizations/' + org.slug + '/'), locale + ': organization link missing: ' + org.slug);
    const path = join('dist', locale, 'organizations', org.slug, 'index.html');
    const html = await readFile(path, 'utf8');
    assert.ok(html.includes('id="page-data"') && html.includes('"kind":"organization"'), path + ': hydration data missing');
    assert.ok(!html.includes('<!--app-html-->'), path + ': unrendered page');
    assert.ok(html.includes(org.label[locale === 'zh' ? 1 : 0].replaceAll('&', '&amp;')), path + ': organization not rendered');
    for (const rid of org.resources) assert.ok(html.includes(base + locale + '/resources/' + rid + '/'), path + ': organization resource missing: ' + rid);
    for (const match of html.matchAll(/href="([^"]+)"/g)) {
      const href = match[1].split(/[?#]/)[0];
      if (href.startsWith(base) && !href.startsWith('//')) await access(join('dist', href.slice(base.length), href.endsWith('/') ? 'index.html' : ''));
    }
  }
  const peopleIndexHtml = await readFile(join('dist', locale, 'people', 'index.html'), 'utf8');
  assert.ok(peopleIndexHtml.includes(locale === 'zh' ? '人物' : 'People'), locale + ': people heading missing');
  assert.ok(peopleIndexHtml.includes('id="page-data"') && peopleIndexHtml.includes('"kind":"people"'), locale + ': people hydration route missing');
  assert.equal([...peopleIndexHtml.matchAll(/role="article"/g)].length, data.people.length, locale + ': no-JavaScript people index must include every person');
  for (const match of peopleIndexHtml.matchAll(/href="([^"]+)"/g)) {
    const href = match[1].split(/[?#]/)[0];
    if (href.startsWith(base) && !href.startsWith('//')) await access(join('dist', href.slice(base.length), href.endsWith('/') ? 'index.html' : ''));
  }
  for (const person of data.people) {
    assert.ok(peopleIndexHtml.includes(base + locale + '/people/' + person.slug + '/'), locale + ': person link missing: ' + person.slug);
    const path = join('dist', locale, 'people', person.slug, 'index.html');
    const html = await readFile(path, 'utf8');
    assert.ok(html.includes('id="page-data"') && html.includes('"kind":"person"'), path + ': hydration data missing');
    assert.ok(!html.includes('<!--app-html-->'), path + ': unrendered page');
    assert.ok(html.includes(person.label[locale === 'zh' ? 1 : 0].replaceAll('&', '&amp;')), path + ': person not rendered');
    for (const rid of person.resources) assert.ok(html.includes(base + locale + '/resources/' + rid + '/'), path + ': person resource missing: ' + rid);
    for (const match of html.matchAll(/href="([^"]+)"/g)) {
      const href = match[1].split(/[?#]/)[0];
      if (href.startsWith(base) && !href.startsWith('//')) await access(join('dist', href.slice(base.length), href.endsWith('/') ? 'index.html' : ''));
    }
  }
  for (const resource of data.resources) {
    const path = join('dist', locale, 'resources', resource.id, 'index.html');
    const html = await readFile(path, 'utf8');
    assert.ok(html.includes('id="page-data"'), path + ': hydration data missing');
    assert.ok(html.includes('property="og:image"') && html.includes('name="twitter:card" content="summary_large_image"'), path + ': social preview metadata missing');
    assert.ok(html.includes(resource.name.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;').replaceAll("'", '&#x27;')), path + ': resource not rendered');
    assert.ok(!html.includes('<!--app-html-->'), path + ': unrendered page');
    assert.ok(!html.includes('<!-- metadata'), path + ': editorial metadata leaked');
    assert.ok(html.includes('class="detail-actions"'), path + ': primary source and share actions missing');
    if (resource.paper.citation_count !== undefined) {
      assert.ok(html.includes(resource.paper.url) && html.includes(resource.paper.fetched_at), path + ': citation provenance missing');
    }
    for (const match of html.matchAll(/href="([^"]+)"/g)) {
      const href = match[1].split(/[?#]/)[0];
      if (href.startsWith(base) && !href.startsWith('//')) {
        await access(join('dist', href.slice(base.length), href.endsWith('/') ? 'index.html' : ''));
      }
    }
    count++;
  }
}
await access('dist/404.html');
await access('dist/octicons-license.txt');
console.log('Verified ' + count + ' resource pages, hydration data, and internal links.');
