import { test } from 'node:test';
import assert from 'node:assert/strict';
import { validateBusiness } from '../js/data-loader.js';

test('validateBusiness accepts a well-formed business object', () => {
  const business = {
    id: 'test-biz',
    name: 'テスト事業',
    genre: 'ai_core',
    stage: 'egg',
    statusEmoji: '🆕',
    statusLabel: '着想段階',
    nextAction: '設計する',
    planPath: null,
  };
  assert.equal(validateBusiness(business), true);
});

test('validateBusiness rejects an object missing required fields', () => {
  const business = { id: 'test-biz', name: 'テスト事業' };
  assert.equal(validateBusiness(business), false);
});

test('validateBusiness rejects an unknown genre', () => {
  const business = {
    id: 'test-biz', name: 'テスト事業', genre: 'not-a-genre',
    stage: 'egg', statusEmoji: '🆕', statusLabel: 'x', nextAction: 'x', planPath: null,
  };
  assert.equal(validateBusiness(business), false);
});

test('validateBusiness rejects an unknown stage', () => {
  const business = {
    id: 'test-biz', name: 'テスト事業', genre: 'ai_core',
    stage: 'not-a-stage', statusEmoji: '🆕', statusLabel: 'x', nextAction: 'x', planPath: null,
  };
  assert.equal(validateBusiness(business), false);
});
