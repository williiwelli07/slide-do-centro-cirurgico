const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + __dirname + '/atlas.html', { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: __dirname + '/centro-cirurgico-canvas-design.pdf', width: '1920px', height: '1080px', printBackground: true });
  // text boxes that collide with each other or leave the frame
  const issues = await p.evaluate(() => {
    const out = [];
    document.querySelectorAll('svg').forEach((s, n) => {
      const t = [...s.querySelectorAll('text')].map(e => ({ e: e.textContent, b: e.getBBox() }));
      t.forEach((a, i) => {
        if (a.b.x < 60 || a.b.x + a.b.width > 1860) out.push(`p${n + 1} outside: ${a.e} ${Math.round(a.b.x)}..${Math.round(a.b.x + a.b.width)}`);
        t.slice(i + 1).forEach(c => {
          const w = Math.min(a.b.x + a.b.width, c.b.x + c.b.width) - Math.max(a.b.x, c.b.x);
          const h = Math.min(a.b.y + a.b.height, c.b.y + c.b.height) - Math.max(a.b.y, c.b.y);
          if (w > 4 && h > 10) out.push(`p${n + 1} overlap: "${a.e}" / "${c.e}" ${Math.round(w)}x${Math.round(h)}`);
        });
      });
    });
    return out;
  });
  console.log(issues.join('\n') || 'no text collisions');
  await b.close();
})();
