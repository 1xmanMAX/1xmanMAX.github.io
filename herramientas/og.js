// Genera pindesk/og.png (1200×630) desde la portada, con Playwright y Chromium.
// Uso, con el sitio servido en local (p. ej. `python3 -I -m http.server 8765` en la raíz):
//   node herramientas/og.js [http://127.0.0.1:8765]
const path = require('path');
const { chromium } = require('playwright');

(async () => {
  const base = (process.argv[2] || 'http://127.0.0.1:8765').replace(/\/$/, '');
  const salida = path.join(__dirname, '..', 'pindesk', 'og.png');
  const navegador = await chromium.launch();
  const pagina = await navegador.newPage({ viewport: { width: 1200, height: 630 }, colorScheme: 'dark', reducedMotion: 'reduce' });
  await pagina.goto(base + '/pindesk/?og', { waitUntil: 'networkidle' });
  await pagina.evaluate(() => document.fonts.ready);
  await pagina.screenshot({ path: salida, clip: { x: 0, y: 0, width: 1200, height: 630 } });
  await navegador.close();
  console.log('og.png escrito en ' + salida);
})();
