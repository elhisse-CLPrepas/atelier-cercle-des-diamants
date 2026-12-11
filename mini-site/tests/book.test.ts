import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { manuscriptPages, clampPage, renderBlock } from '../src/book.ts';

for (const [file, chapter] of [['INTRODUCTION.md', 'Introduction'], ['CH01_PILOTE.md', 'Chapitre 1']]) {
  test(`${file}: conserve tous les paragraphes, citations et tableaux dans leur ordre`, () => {
    const original = readFileSync(new URL(`../../03_MANUSCRIT/${file}`, import.meta.url), 'utf8');
    const expected = original.replace(/^\uFEFF/, '').trim().split(/\r?\n\s*\r?\n/).filter(block => !/^#{1,2} /.test(block));
    const pages = manuscriptPages(original, chapter, file);
    assert.deepEqual(pages.flatMap(page => page.blocks), expected);
    assert.equal(new Set(pages.map(page => page.id)).size, pages.length);
    assert.ok(pages.every(page => page.chapter === chapter && page.title && page.blocks.length));
  });
}

test('navigation bornée : première, dernière page, valeurs invalides', () => {
  assert.equal(clampPage(-1, 10), 0);
  assert.equal(clampPage(10, 10), 9);
  assert.equal(clampPage(NaN, 10), 0);
  assert.equal(clampPage(4.8, 10), 4);
});

test('le contenu HTML est échappé et les citations sont conservées', () => {
  const html = renderBlock('<script>alert(1)</script> [S001, p. 8]');
  assert.ok(!html.includes('<script>'));
  assert.ok(html.includes('&lt;script&gt;'));
  assert.ok(html.includes('[S001, p. 8]'));
});

test('le tableau documentaire garde son en-tête et ses cellules', () => {
  const html = renderBlock('| Source | Usage |\n| --- | --- |\n| S001 | Lecture |');
  assert.ok(html.includes('<th>Source</th>'));
  assert.ok(html.includes('<td>S001</td>'));
  assert.ok(!html.includes('<td>---</td>'));
});
