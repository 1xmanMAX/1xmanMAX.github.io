// Verifica la web de PinDesk con Playwright (Chromium). Con el sitio servido en local:
//   python3 -I -m http.server 8765 --bind 127.0.0.1      (en la raíz del sitio)
//   node herramientas/verificar-web.js [http://127.0.0.1:8765] [carpeta-de-capturas]
// Comprueba: ningún enlace, recurso ni ancla interna da 404; sin desbordes horizontales ni errores de consola a
// 1440 y 390 px en claro y oscuro; el botón de tema alterna y se recuerda; el buscador encuentra resultados.
const { chromium } = require('playwright');

const BASE = (process.argv[2] || 'http://127.0.0.1:8765').replace(/\/$/, '');
const CAPTURAS = process.argv[3] || '';
const INICIO = ['/', '/pindesk/', '/pindesk/docs/', '/apps.html', '/pixpin.html', '/pindesk-android.html', '/pindesk-privacidad.html', '/pindesk-borrar-cuenta.html', '/pindesk-terminos.html', '/sitemap.xml', '/robots.txt'];
const fallos = [];
const falla = (m) => { fallos.push(m); console.log('FALLO: ' + m); };

function interno(url) { return url.startsWith(BASE + '/'); }
function sinAncla(u) { return u.split('#')[0]; }

(async () => {
  const nav = await chromium.launch();
  const ctx = await nav.newContext({ viewport: { width: 1440, height: 900 } });
  const p = await ctx.newPage();

  // 1. Rastreo de páginas internas y de sus enlaces
  const estados = new Map();
  async function estado(url) {
    const u = sinAncla(url);
    if (!estados.has(u)) {
      const r = await ctx.request.get(u, { failOnStatusCode: false, maxRedirects: 5 });
      estados.set(u, { codigo: r.status(), tipo: r.headers()['content-type'] || '', cuerpo: (r.headers()['content-type'] || '').includes('html') ? await r.text() : '' });
    }
    return estados.get(u);
  }
  const cola = INICIO.map((r) => BASE + r);
  const vistas = new Set();
  const anclas = []; // [pagina, url con #]
  let paginas = 0, enlaces = 0;
  // Las URL del sitemap también se visitan (todas las páginas que se publican).
  const mapa = await estado(BASE + '/sitemap.xml');
  if (mapa.codigo !== 200) falla('sitemap.xml no existe');
  const xml = (await (await ctx.request.get(BASE + '/sitemap.xml')).text());
  for (const m of xml.matchAll(/<loc>https:\/\/mairumax\.me([^<]*)<\/loc>/g)) cola.push(BASE + m[1]);
  while (cola.length) {
    const url = sinAncla(cola.shift());
    if (vistas.has(url)) continue;
    vistas.add(url);
    const e = await estado(url);
    if (e.codigo !== 200) { falla(`${url} → ${e.codigo}`); continue; }
    if (!e.tipo.includes('html')) continue;
    paginas++;
    await p.goto(url, { waitUntil: 'load' });
    const refs = await p.evaluate(() => {
      const out = [];
      document.querySelectorAll('a[href], link[href], script[src], img[src], source[src], video[src]').forEach((el) => {
        const v = el.getAttribute('href') || el.getAttribute('src');
        if (!v || v.startsWith('mailto:') || v.startsWith('tel:') || v.startsWith('data:') || v.startsWith('javascript:')) return;
        out.push(new URL(v, location.href).href);
      });
      return out;
    });
    for (const r of refs) {
      if (!interno(r)) continue;
      enlaces++;
      const e2 = await estado(r);
      if (e2.codigo !== 200) falla(`${url} enlaza a ${r} → ${e2.codigo}`);
      else if (e2.tipo.includes('html') && !vistas.has(sinAncla(r))) cola.push(r);
      if (r.includes('#') && r.split('#')[1]) anclas.push([url, r]);
    }
  }
  // Anclas: el id tiene que existir en la página de destino (después de ejecutar su JS).
  const porPagina = new Map();
  for (const [origen, r] of anclas) {
    const [u, id] = [sinAncla(r), decodeURIComponent(r.split('#')[1])];
    if (!porPagina.has(u)) porPagina.set(u, []);
    porPagina.get(u).push([origen, id]);
  }
  for (const [u, lista] of porPagina) {
    await p.goto(u, { waitUntil: 'networkidle' });
    for (const [origen, id] of lista) {
      const hay = await p.evaluate((i) => !!(document.getElementById(i) || document.getElementsByName(i).length), id);
      if (!hay) falla(`${origen}: ancla rota ${u}#${id}`);
    }
  }
  console.log(`Rastreo: ${paginas} páginas, ${enlaces} enlaces internos, ${anclas.length} anclas.`);

  // 2. Desbordes y consola a 1440 y 390 px, claro y oscuro, en todas las páginas de PinDesk
  const pindesk = [...vistas].filter((u) => estados.get(u) && estados.get(u).tipo.includes('html') && (u.includes('/pindesk') || u === BASE + '/'));
  for (const ancho of [1440, 390]) {
    for (const tema of ['light', 'dark']) {
      const c = await nav.newContext({ viewport: { width: ancho, height: 900 }, colorScheme: tema });
      const pg = await c.newPage();
      let errores = [];
      pg.on('console', (m) => { if (m.type() === 'error') errores.push(m.text()); });
      pg.on('pageerror', (er) => errores.push(String(er)));
      for (const u of pindesk) {
        errores = [];
        await pg.goto(u, { waitUntil: 'networkidle' });
        const [sw, iw] = await pg.evaluate(() => [document.documentElement.scrollWidth, window.innerWidth]);
        if (sw > iw) falla(`${u} desborda a ${ancho}px (${tema}): ${sw} > ${iw}`);
        if (errores.length) falla(`${u} (${ancho}px, ${tema}) consola: ${errores.join(' | ')}`);
      }
      await c.close();
    }
  }
  console.log(`Desbordes y consola: ${pindesk.length} páginas × 2 anchos × 2 temas.`);

  // 3. Botón de tema: alterna, se recuerda y respeta el sistema
  for (const ruta of ['/pindesk-android.html', '/pindesk/docs/windows/tutorial-rapido.html']) {
    const c = await nav.newContext({ viewport: { width: 390, height: 800 }, colorScheme: 'light' });
    const pg = await c.newPage();
    await pg.goto(BASE + ruta, { waitUntil: 'networkidle' });
    const fondo = () => pg.evaluate(() => getComputedStyle(document.body).backgroundColor);
    const antes = await fondo();
    await pg.click('[data-tema-boton]');
    const despues = await fondo();
    const attr = await pg.evaluate(() => document.documentElement.getAttribute('data-theme'));
    if (antes === despues || attr !== 'dark') falla(`${ruta}: el botón de tema no cambia a noche (${antes} → ${despues}, ${attr})`);
    await pg.reload({ waitUntil: 'networkidle' });
    if (await pg.evaluate(() => document.documentElement.getAttribute('data-theme')) !== 'dark') falla(`${ruta}: el tema no se recuerda al recargar`);
    const [sw, iw] = await pg.evaluate(() => [document.documentElement.scrollWidth, window.innerWidth]);
    if (sw > iw) falla(`${ruta}: desborda tras cambiar el tema`);
    await c.close();
  }
  console.log('Botón de tema: comprobado.');

  // 4. Buscador del manual: Ctrl+K enfoca, escribir filtra, Enter navega
  {
    const c = await nav.newContext({ viewport: { width: 1440, height: 900 } });
    const pg = await c.newPage();
    await pg.goto(BASE + '/pindesk/docs/windows/tutorial-rapido.html', { waitUntil: 'networkidle' });
    await pg.keyboard.press('Control+k');
    if (await pg.evaluate(() => document.activeElement.id) !== 'q') falla('Ctrl+K no enfoca el buscador');
    await pg.keyboard.type('sincronizar');
    const n = await pg.locator('#resultados a').count();
    if (!n) falla('El buscador no encuentra «sincronizar»');
    await Promise.all([pg.waitForURL(/sincroniz/, { timeout: 8000 }).catch(() => {}), pg.keyboard.press('Enter')]);
    if (!/sincroniz/.test(pg.url())) falla('Enter en el buscador no abre el resultado: ' + pg.url());
    await pg.goto(BASE + '/pindesk/docs/mac/index.html');
    await pg.keyboard.press('/');
    if (await pg.evaluate(() => document.activeElement.id) !== 'q') falla('«/» no enfoca el buscador');
    console.log(`Buscador: ${n} resultados para «sincronizar».`);
    await c.close();
  }

  // 5. Capturas (deviceScaleFactor 2)
  if (CAPTURAS) {
    const fotos = [
      ['web-portada-claro-1440.png', '/pindesk-android.html', 1440, 'light', true],
      ['web-portada-oscuro-1440.png', '/pindesk-android.html', 1440, 'dark', true],
      ['web-portada-claro-390.png', '/pindesk-android.html', 390, 'light', true],
      ['web-portada-oscuro-390.png', '/pindesk-android.html', 390, 'dark', true],
      ['web-sistema-solar.png', '/pindesk-android.html', 1440, 'dark', '#sistema'],
      ['web-plataformas.png', '/pindesk-android.html', 1440, 'light', '#descargar'],
      ['web-plataformas-oscuro-390.png', '/pindesk-android.html', 390, 'dark', '#descargar'],
      ['web-manual-diagrama.png', '/pindesk/docs/windows/sincronizar.html', 1440, 'light', true],
      ['web-manual-diagrama-oscuro-390.png', '/pindesk/docs/windows/sincronizar.html', 390, 'dark', true],
      ['web-tutorial-rapido.png', '/pindesk/docs/windows/tutorial-rapido.html', 1440, 'dark', true],
      ['web-tutorial-rapido-390.png', '/pindesk/docs/android/tutorial-rapido.html', 390, 'light', true],
      ['web-mac-aviso.png', '/pindesk/docs/mac/instalar.html', 1440, 'light', false],
      ['web-manual-inicio.png', '/pindesk/docs/', 1440, 'dark', true],
      ['web-index-mairumax.png', '/', 1440, 'light', false],
      ['web-manual-sin-internet-oscuro.png', '/pindesk/docs/android/requisitos.html#sin-internet', 1440, 'dark', false],
      ['web-ios-aviso-390.png', '/pindesk/docs/ios/tutorial-rapido.html', 390, 'dark', false],
    ];
    for (const [nombre, ruta, ancho, tema, que] of fotos) {
      const c = await nav.newContext({ viewport: { width: ancho, height: 900 }, colorScheme: tema, deviceScaleFactor: 2 });
      const pg = await c.newPage();
      await pg.goto(BASE + ruta, { waitUntil: 'networkidle' });
      await pg.evaluate(() => document.fonts.ready);
      await pg.waitForTimeout(400);
      const dest = CAPTURAS.replace(/\/$/, '') + '/' + nombre;
      if (typeof que === 'string') await pg.locator(que).screenshot({ path: dest });
      else await pg.screenshot({ path: dest, fullPage: que });
      await c.close();
    }
    console.log(`Capturas: ${fotos.length} en ${CAPTURAS}`);
  }

  await nav.close();
  console.log(fallos.length ? `\n${fallos.length} FALLOS` : '\nTodo correcto: 0 fallos.');
  process.exit(fallos.length ? 1 : 0);
})();
