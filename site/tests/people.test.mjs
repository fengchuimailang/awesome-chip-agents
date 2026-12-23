import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { test } from 'node:test';

const { resources, organizations, people } = JSON.parse(await readFile(new URL('../src/generated/catalog.json', import.meta.url), 'utf8'));
const ids = new Set(resources.map(resource => resource.id));
const orgIds = new Set(organizations.map(org => org.id));

test('person slugs are unique and URL-safe', () => {
  const slugs = people.map(person => person.slug);
  assert.equal(new Set(slugs).size, slugs.length);
  for (const slug of slugs) assert.match(slug, /^[a-z0-9]+(?:-[a-z0-9]+)*$/);
});

test('person cards only reference recorded resources, organizations, and evidence', () => {
  assert.ok(people.length > 0);
  for (const person of people) {
    assert.ok(Array.isArray(person.label) && person.label.length === 2 && person.label.every(part => part.trim()));
    for (const rid of person.resources) assert.ok(ids.has(rid), person.slug + ': unknown resource ' + rid);
    for (const alias of person.aliases) {
      assert.ok(alias.label.length === 2);
      if (alias.resource_scope) assert.ok(ids.has(alias.resource_scope), person.slug + ': unknown alias resource');
      for (const source of alias.evidence) assert.match(source.url, /^https?:\/\//);
    }
    for (const aff of person.affiliations) {
      assert.ok(orgIds.has(aff.organization), person.slug + ': unknown affiliation organization');
      if (aff.resource) assert.ok(ids.has(aff.resource), person.slug + ': unknown affiliation resource');
    }
    for (const source of person.evidence) {
      assert.match(source.url, /^https?:\/\//);
      assert.ok(source.locator && ['primary', 'catalog'].includes(source.kind));
    }
  }
});

test('Haoxing Ren card merges the reviewed rtlfixer and verilogcoder identities', () => {
  const ren = people.find(person => person.slug === 'haoxing-ren');
  assert.ok(ren, 'haoxing-ren person expected');
  assert.equal(ren.card_kind, 'canonical');
  assert.ok(ren.resources.includes('rtlfixer') && ren.resources.includes('verilogcoder'));
  assert.equal(ren.orcid, '0000-0003-1028-3860');
  assert.ok(ren.aliases.some(alias => alias.basis === 'orcid-work-match'));
  assert.ok(ren.aliases.some(alias => alias.basis === 'editorial-approved-name-affiliation'));
});

test('paper signature cards cover scoped authors without merging same names', () => {
  const signatures = people.filter(person => person.card_kind === 'signature');
  assert.ok(signatures.length > 200, 'expected broad paper-signature coverage');
  for (const card of signatures) {
    assert.ok(card.scope && ids.has(card.scope), card.slug + ': bad scope ' + card.scope);
    assert.equal(card.resources.length, 1, card.slug + ': signature must stay scoped to one paper');
    assert.equal(card.resources[0], card.scope);
    assert.equal(card.aliases.length, 0, card.slug + ': signatures carry no identity mappings');
    assert.equal(card.orcid, null);
    assert.ok(card.evidence.some(source => source.kind === 'primary'), card.slug + ': needs primary evidence');
  }
  // A recurring romanized name must stay as separate per-paper cards.
  const recurring = signatures.filter(card => card.label[0] === 'Wang, Jing');
  assert.ok(recurring.length >= 2, 'same-name authors should not be merged');
  assert.equal(new Set(recurring.map(card => card.scope)).size, recurring.length);
});
