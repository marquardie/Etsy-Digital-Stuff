const { chromium } = require('playwright');
const path = require('path');
const base = path.resolve(__dirname);
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  for (const [s, fmt] of [['letter', 'Letter'], ['a4', 'A4']]) {
    await p.goto('file://' + base + `/planner_${s}.html`);
    await p.pdf({ path: path.resolve(base, `../output/Calm-Cash-Budget-Planner_${fmt}.pdf`), preferCSSPageSize: true, printBackground: true });
  }
  await b.close();
})();
