import { STAGE_ORDER } from './stage-logic.js';

export const VALID_GENRES = [
  'welfare', 'food', 'ai_core', 'fortune', 'sports', 'agri', 'comms', 'media',
];

const REQUIRED_FIELDS = [
  'id', 'name', 'genre', 'stage', 'statusEmoji', 'statusLabel', 'nextAction', 'planPath',
];

export function validateBusiness(business) {
  for (const field of REQUIRED_FIELDS) {
    if (!(field in business)) return false;
  }
  if (!VALID_GENRES.includes(business.genre)) return false;
  if (!STAGE_ORDER.includes(business.stage)) return false;
  return true;
}

export async function loadBusinessData(url = './data/data.json') {
  const response = await fetch(url);
  if (!response.ok) {
    throw new Error(`Failed to load data.json: ${response.status}`);
  }
  const data = await response.json();
  const invalid = data.businesses.filter((b) => !validateBusiness(b));
  if (invalid.length > 0) {
    throw new Error(`Invalid business entries: ${invalid.map((b) => b.id ?? '(no id)').join(', ')}`);
  }
  return data;
}
