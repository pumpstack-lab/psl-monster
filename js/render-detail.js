export function findBusinessById(businesses, id) {
  return businesses.find((b) => b.id === id);
}

export function buildDetailPanelHtml(business) {
  const planPathDisplay = business.planPath ?? 'なし';
  return `
    <div class="field-label">次にやること</div>
    <div class="field-value">${business.nextAction}</div>
    <div class="field-label">planファイル</div>
    <div class="field-value">${planPathDisplay}</div>
  `.trim();
}
