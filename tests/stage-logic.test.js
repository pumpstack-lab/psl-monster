import { test } from 'node:test';
import assert from 'node:assert/strict';
import { getStageInfo, STAGE_ORDER } from '../js/stage-logic.js';

test('getStageInfo returns label and occupancy for egg stage', () => {
  const info = getStageInfo('egg');
  assert.equal(info.label, '卵');
  assert.equal(info.occupancy, 10);
});

test('getStageInfo returns label and occupancy for juvenile stage', () => {
  const info = getStageInfo('juvenile');
  assert.equal(info.label, '幼体');
  assert.equal(info.occupancy, 40);
});

test('getStageInfo returns label and occupancy for growth stage', () => {
  const info = getStageInfo('growth');
  assert.equal(info.label, '成長期');
  assert.equal(info.occupancy, 95);
});

test('getStageInfo returns label and occupancy for mature stage', () => {
  const info = getStageInfo('mature');
  assert.equal(info.label, '成熟期');
  assert.equal(info.occupancy, 95);
});

test('getStageInfo returns label and occupancy for complete stage', () => {
  const info = getStageInfo('complete');
  assert.equal(info.label, '完全体');
  assert.equal(info.occupancy, 95);
});

test('getStageInfo returns label and occupancy for ultimate stage', () => {
  const info = getStageInfo('ultimate');
  assert.equal(info.label, '究極体');
  assert.equal(info.occupancy, 95);
});

test('getStageInfo throws on unknown stage', () => {
  assert.throws(() => getStageInfo('unknown'), /Unknown stage: unknown/);
});

test('STAGE_ORDER lists all 6 stages in progression order', () => {
  assert.deepEqual(STAGE_ORDER, ['egg', 'juvenile', 'growth', 'mature', 'complete', 'ultimate']);
});
