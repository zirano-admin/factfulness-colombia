const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const dir = process.argv[2];
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await pg.goto('file://' + path.join(dir, 'carrusel.html'));
  await pg.waitForTimeout(300);
  const els = await pg.$$('.s');
  for (let i = 0; i < els.length; i++) await els[i].screenshot({ path: path.join(dir, `lamina-${i + 1}.png`) });
  await pg.pdf({ path: path.join(dir, 'carrusel-salario-minimo.pdf'), width: '1080px', height: '1350px', printBackground: true, margin: { top: 0, bottom: 0, left: 0, right: 0 } });
  await b.close();
})();
