import { test } from 'node:test';
import assert from 'node:assert/strict';
import { buildDetailPanelHtml, findBusinessById } from '../js/render-detail.js';

test('buildDetailPanelHtml shows next action and plan path when present', () => {
  const business = {
    id: 'test-biz', name: 'テスト事業', genre: 'ai_core', stage: 'egg',
    statusEmoji: '🆕', statusLabel: '着想段階', nextAction: '設計する',
    planPath: 'docs/plan.md',
  };
  const html = buildDetailPanelHtml(business);
  assert.match(html, /設計する/);
  assert.match(html, /docs\/plan\.md/);
});

test('buildDetailPanelHtml shows "なし" when planPath is null', () => {
  const business = {
    id: 'test-biz', name: 'テスト事業', genre: 'ai_core', stage: 'egg',
    statusEmoji: '🆕', statusLabel: '着想段階', nextAction: '設計する',
    planPath: null,
  };
  const html = buildDetailPanelHtml(business);
  assert.match(html, /なし/);
});

test('findBusinessById returns the matching business', () => {
  const businesses = [
    { id: 'a', name: 'A' },
    { id: 'b', name: 'B' },
  ];
  const found = findBusinessById(businesses, 'b');
  assert.equal(found.name, 'B');
});

test('findBusinessById returns undefined when no match', () => {
  const businesses = [{ id: 'a', name: 'A' }];
  const found = findBusinessById(businesses, 'missing');
  assert.equal(found, undefined);
});
