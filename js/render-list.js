import { getStageInfo } from './stage-logic.js';

export function buildCardHtml(business) {
  const stageInfo = getStageInfo(business.stage);
  return `
    <a class="business-card" href="monster.html?id=${business.id}">
      <div class="thumb-stage">
        <img class="bg" src="assets/bg/${business.genre}.png" alt="">
        <img class="monster" src="assets/eggs/${business.genre}.png" alt="" style="width: ${stageInfo.occupancy}%;">
      </div>
      <div class="name">${business.statusEmoji} ${business.name}</div>
      <div class="stage-label">${stageInfo.label}・${business.statusLabel}</div>
    </a>
  `.trim();
}

export function renderBusinessList(container, businesses) {
  container.innerHTML = businesses.map(buildCardHtml).join('\n');
}
