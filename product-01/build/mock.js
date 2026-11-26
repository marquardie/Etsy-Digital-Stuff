const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs');
const L = path.resolve(__dirname, '../listing');
const pg = n => `file://${L}/pages/h-${String(n).padStart(2,'0')}.png`;
const base = `<style>*{margin:0;box-sizing:border-box}body{width:2000px;height:1600px;font-family:Inter,sans-serif;color:#2e3a33;position:relative;overflow:hidden}
img{box-shadow:0 18px 50px rgba(40,60,50,.28);border-radius:4px}.t{font-family:'DejaVu Serif',serif;color:#4a6655}.pill{display:inline-block;background:#6f8f7a;color:#fff;padding:14px 34px;border-radius:40px;font-size:34px;margin:8px}</style>`;
const slides = {
 '1-main': `<body style="background:#e4ede7">
 <div style="position:absolute;left:90px;top:300px;width:850px"><div style="letter-spacing:10px;font-size:30px;color:#4a6655">PRINTABLE PDF · INSTANT DOWNLOAD</div>
 <div class="t" style="font-size:140px;line-height:1.05;margin:30px 0">Monthly<br>Budget<br>Planner</div>
 <div style="font-size:40px;line-height:1.5;color:#55645b">Zero-based budgeting made simple.<br>10 pages · Letter &amp; A4 · Print or iPad</div>
 <div style="margin-top:50px"><span class="pill">Bills</span><span class="pill">Savings</span><span class="pill">Debt</span><span class="pill">Sinking funds</span></div></div>
 <img src="${pg(3)}" style="position:absolute;left:1060px;top:90px;width:680px;transform:rotate(4deg)">
 <img src="${pg(1)}" style="position:absolute;left:1320px;top:700px;width:580px;transform:rotate(-5deg)">
 <img src="${pg(6)}" style="position:absolute;left:960px;top:820px;width:560px;transform:rotate(-2deg)"></body>`,
 '2-inside': `<body style="background:#faf6ef"><div class="t" style="text-align:center;font-size:90px;margin-top:150px">What's inside — 10 pages</div>
 <div style="display:grid;grid-template-columns:repeat(5,1fr);gap:26px;padding:90px 70px">${[1,2,3,4,5,6,7,8,9,10].map(i=>`<div style="text-align:center"><img src="${pg(i)}" style="width:100%"><div style="font-size:26px;margin-top:14px;color:#4a6655">${['Cover','How to use','Overview','Bills','Weekly','Savings','Sinking funds','Debt','No-spend','Review'][i-1]}</div></div>`).join('')}</div></body>`,
 '3-closeup': `<body style="background:#e4ede7"><img src="${pg(3)}" style="position:absolute;left:100px;top:100px;width:1160px">
 <div style="position:absolute;left:1340px;top:560px;width:600px"><div class="t" style="font-size:90px;line-height:1.1">Give every dollar a job</div><div style="font-size:40px;line-height:1.6;margin-top:40px;color:#55645b">Plan income, set spending limits and see what is left to assign — all on one page.</div></div></body>`,
 '4-how': `<body style="background:#faf6ef"><div class="t" style="text-align:center;font-size:96px;margin-top:280px">Print it. Or use it on your iPad.</div>
 <div style="display:flex;gap:60px;justify-content:center;margin-top:90px;font-size:44px;text-align:center">
 ${[['1','Download the PDF instantly after purchase'],['2','Print at home or at a print shop (Letter or A4)'],['3','Or import into GoodNotes / Notability'],['4','Reuse every month — print what you need']].map(([n,t])=>`<div style="width:400px"><div style="width:130px;height:130px;border-radius:50%;background:#6f8f7a;color:#fff;font-size:70px;line-height:130px;margin:0 auto 30px">${n}</div>${t}</div>`).join('')}</div>
 <div style="text-align:center;margin-top:100px"><span class="pill">US Letter</span><span class="pill">A4</span><span class="pill">10 pages</span><span class="pill">Instant PDF</span></div></body>`,
 '5-info': `<body style="background:#e4ede7"><div class="t" style="text-align:center;font-size:96px;margin-top:260px">What you get</div>
 <div style="font-size:46px;line-height:1.9;margin:60px auto;width:1300px">✔ 2 PDF files: US Letter &amp; A4 (10 pages each)<br>✔ Monthly overview, bills, weekly spending<br>✔ Savings goals, sinking funds, debt payoff<br>✔ No-spend tracker &amp; monthly review<br>✔ Print at home or use digitally<br><span style="color:#8a978f;font-size:34px">Digital download only — no physical item will be shipped. For personal use. Not financial advice.</span></div></body>`
};
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 2000, height: 1600 } });
  for (const [k, v] of Object.entries(slides)) {
    const f = `${L}/_${k}.html`; fs.writeFileSync(f, `<!doctype html><html><head><meta charset="utf-8">${base}</head>${v}</html>`); await p.goto('file://' + f);
    await p.waitForTimeout(300);
    await p.screenshot({ path: `${L}/${k}.png` });
  }
  await b.close();
})();
