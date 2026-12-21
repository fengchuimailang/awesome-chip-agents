import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { test } from 'node:test';

const { resources, organizations } = JSON.parse(await readFile(new URL('../src/generated/catalog.json', import.meta.url), 'utf8'));
const ids = new Set(resources.map(resource => resource.id));

test('organization slugs are unique and URL-safe', () => {
  const slugs = organizations.map(org => org.slug);
  assert.equal(new Set(slugs).size, slugs.length);
  for (const slug of slugs) assert.match(slug, /^[a-z0-9]+(?:-[a-z0-9]+)*$/);
});

test('organization cards only reference recorded resources and evidence', () => {
  assert.ok(organizations.length > 0);
  for (const org of organizations) {
    assert.ok(Array.isArray(org.label) && org.label.length === 2 && org.label.every(part => part.trim()));
    for (const rid of org.resources) assert.ok(ids.has(rid), org.slug + ': unknown resource ' + rid);
    for (const repo of org.repositories) {
      for (const rid of repo.resources) assert.ok(ids.has(rid), org.slug + ': unknown repo resource ' + rid);
    }
    for (const person of org.persons) {
      assert.ok(person.label.length === 2);
      if (person.resource) assert.ok(ids.has(person.resource), org.slug + ': unknown affiliation resource');
    }
    for (const source of org.evidence) {
      assert.match(source.url, /^https?:\/\//);
      assert.ok(source.locator && ['primary', 'catalog'].includes(source.kind));
    }
    if (org.organization_kind === 'github-organization') {
      assert.ok(org.github && org.url, org.slug + ': GitHub organization needs account and url');
    }
  }
});

test('GitHub organization cards aggregate owned repositories into resources', () => {
  const huawei = organizations.find(org => org.slug === 'huawei-csl');
  assert.ok(huawei, 'huawei-csl organization expected');
  assert.ok(huawei.resources.includes('rtlscout') && huawei.resources.includes('verilax') && huawei.resources.includes('optilean'));
  assert.ok(huawei.repositories.every(repo => repo.name.startsWith('huawei-csl/')));
});
