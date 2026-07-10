export const STAGE_ORDER = ['egg', 'juvenile', 'growth', 'mature', 'complete', 'ultimate'];

const STAGE_META = {
  egg: { label: '卵', occupancy: 10 },
  juvenile: { label: '幼体', occupancy: 40 },
  growth: { label: '成長期', occupancy: 95 },
  mature: { label: '成熟期', occupancy: 95 },
  complete: { label: '完全体', occupancy: 95 },
  ultimate: { label: '究極体', occupancy: 95 },
};

export function getStageInfo(stage) {
  const info = STAGE_META[stage];
  if (!info) {
    throw new Error(`Unknown stage: ${stage}`);
  }
  return info;
}
