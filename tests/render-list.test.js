import { test } from 'node:test';
import assert from 'node:assert/strict';
import { buildCardHtml } from '../js/render-list.js';

test('buildCardHtml includes business name and stage label', () => {
  const business = {
    id: 'test-biz', name: 'テスト事業', genre: 'ai_core', stage: 'egg',
    statusEmoji: '🆕', statusLabel: '着想段階', nextAction: '設計する', planPath: null,
  };
  const html = buildCardHtml(business);
  assert.match(html, /テスト事業/);
  assert.match(html, /卵/);
  assert.match(html, /monster\.html\?id=test-biz/);
});

test('buildCardHtml references the correct genre background and egg image paths', () => {
  const business = {
    id: 'test-biz', name: 'テスト事業', genre: 'fortune', stage: 'egg',
    statusEmoji: '🆕', statusLabel: '着想段階', nextAction: '設計する', planPath: null,
  };
  const html = buildCardHtml(business);
  assert.match(html, /assets\/bg\/fortune\.png/);
  assert.match(html, /assets\/eggs\/fortune\.png/);
});
