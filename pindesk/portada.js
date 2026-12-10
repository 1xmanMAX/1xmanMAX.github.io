/* Portada de PinDesk: pinta el sistema solar, las apps conectadas y las plataformas desde config.js. */
(function () {
  'use strict';
  var D = window.PINDESK;
  var RAIZ = (document.body && document.body.dataset.raiz) || '';
  if (!D) return;
  // ?og: composición de 1200×630 para generar pindesk/og.png (herramientas/og.js).
  if (/[?&]og\b/.test(location.search)) document.documentElement.classList.add('modo-og');

  // Iconos propios (24×24, trazo). No son logotipos de nadie: dibujos sencillos de lo que hace cada app.
  var ICONOS = {
    escaner: '<path d="M4 8V5a1 1 0 0 1 1-1h3M16 4h3a1 1 0 0 1 1 1v3M20 16v3a1 1 0 0 1-1 1h-3M8 20H5a1 1 0 0 1-1-1v-3"/><path d="M3 12h18"/>',
    editor: '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/><path d="M9 13h6M9 17h4"/>',
    calculadora: '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8"/><path d="M8.5 11.5h.01M12 11.5h.01M15.5 11.5h.01M8.5 15h.01M12 15h.01M15.5 15h.01M8.5 18h.01M12 18h.01M15.5 18h.01"/>',
    letras: '<path d="M9 18V5l11-2v13"/><circle cx="6.5" cy="18" r="2.5"/><circle cx="17.5" cy="16" r="2.5"/>',
    lectura: '<path d="M2 5.5A2.5 2.5 0 0 1 4.5 3H11v17H4.5A2.5 2.5 0 0 0 2 22.5z"/><path d="M22 5.5A2.5 2.5 0 0 0 19.5 3H13v17h6.5a2.5 2.5 0 0 1 2.5 2.5z"/><path d="M15.5 8h4M15.5 12h4"/>',
    buscador: '<circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/>',
    plugin: '<path d="M9 3h6v3a2 2 0 1 0 4 0h0v0h2v6h-3a2 2 0 1 0 0 4h3v5H15v-3a2 2 0 1 0-4 0v3H4v-7h3a2 2 0 1 0 0-4H4V3z"/>',
    tarjetas: '<rect x="3" y="7" width="13" height="14" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2h-3"/><path d="M7 13h5M7 16h3"/>',
    agente: '<rect x="4" y="8" width="16" height="12" rx="3"/><path d="M12 8V4M9 14h.01M15 14h.01M9.5 17.5h5"/><circle cx="12" cy="3.5" r="1"/>',
    archivos: '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><path d="M8 13h8"/>',
    citas: '<path d="M4 5h16a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1h-9l-5 4v-4H4a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1z"/><path d="M8 9.5v2.5M11 9.5v2.5M14 9h3M14 12h3"/>',
    generico: '<circle cx="12" cy="12" r="8"/><path d="M8 12h8M12 8v8"/>'
  };
  var PLATAFORMAS = {
    windows: '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/><path d="M3 12.5h18" opacity=".5"/>',
    android: '<rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M10.5 18.5h3"/><path d="M9.5 6.5h5" opacity=".5"/>',
    ios: '<rect x="2.5" y="5" width="13" height="16" rx="2"/><rect x="14.5" y="9" width="7" height="12.5" rx="1.6"/><path d="M8 18.5h2M17.3 19.4h1.4"/>',
    mac: '<rect x="4" y="4.5" width="16" height="11" rx="1.8"/><path d="M2 19h20l-1.5-3.5h-17z"/>',
    linux: '<rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="m7 10 3 2.5L7 15M12.5 15.5H17"/>'
  };
  var COLORES = [['#19D3F5', '#2F5BFF'], ['#2F5BFF', '#8A2BFF'], ['#0FB8DB', '#5A4BFF'], ['#6E5BFF', '#B04BFF'], ['#22C3E6', '#3A7BFF'], ['#4B6BFF', '#9A3BFF']];

  function svg(paths, extra) {
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"' + (extra || '') + '>' + paths + '</svg>';
  }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function estadoRepo(app) {
    if (app.privado) return { url: null, texto: 'Repositorio privado' };
    if (!app.repo) return { url: null, texto: 'Repositorio próximamente' };
    return { url: app.repo, texto: 'Ver el repositorio' };
  }
  function icono(app) { return svg(ICONOS[app.icono] || ICONOS.generico); }

  // ---------- Sistema solar ----------
  var sistema = document.getElementById('sistema');
  var apps = D.apps || [];
  apps.forEach(function (a, i) { a._i = i; });
  if (sistema) {
    var porOrbita = { 1: [], 2: [] };
    apps.forEach(function (a) { (porOrbita[a.orbita === 1 ? 1 : 2]).push(a); });
    // Si una órbita queda vacía, se reparte para que el dibujo no quede cojo.
    if (!porOrbita[1].length || !porOrbita[2].length) {
      var todas = porOrbita[1].concat(porOrbita[2]);
      var corte = Math.ceil(todas.length * 0.45);
      porOrbita = { 1: todas.slice(0, corte), 2: todas.slice(corte) };
    }
    [1, 2].forEach(function (n) {
      var giro = sistema.querySelector('.g' + n);
      var lista = porOrbita[n];
      var desfase = n === 1 ? -90 : -90 + 180 / Math.max(lista.length, 1);
      lista.forEach(function (app, k) {
        var ang = desfase + (360 / lista.length) * k;
        var repo = estadoRepo(app);
        var col = COLORES[app._i % COLORES.length];
        var brazo = document.createElement('div');
        brazo.className = 'brazo' + (app.en_integracion ? ' integra' : '');
        brazo.style.transform = 'rotate(' + ang + 'deg)';
        brazo.style.setProperty('--d', (k * 0.7 + n * 0.35).toFixed(2) + 's');
        var etiqueta = app.en_integracion ? 'En integración' : (repo.url ? 'Abrir el repositorio' : repo.texto);
        var aria = app.nombre + ': ' + (app.en_integracion ? 'en integración. ' : '') + (repo.url ? 'abrir el repositorio (pestaña nueva)' : repo.texto);
        var dentro = icono(app) + '<span class="rotulo">' + esc(app.nombre) + '<small>' + esc(etiqueta) + '</small></span>';
        var estilo = ' style="--c1:' + col[0] + ';--c2:' + col[1] + '"';
        var clase = 'astro' + (app.en_integracion ? ' integra' : '');
        var astro = repo.url
          ? '<a class="' + clase + '"' + estilo + ' href="' + esc(repo.url) + '" target="_blank" rel="noopener" aria-label="' + esc(aria) + '">' + dentro + '</a>'
          : '<span class="' + clase + '"' + estilo + ' tabindex="0" role="img" aria-label="' + esc(aria) + '">' + dentro + '</span>';
        brazo.innerHTML = '<span class="haz"></span><div class="planeta" style="--a-neg:' + (-ang) + 'deg"><div class="contra">' + astro + '</div></div>';
        giro.appendChild(brazo);
      });
    });
  }

  // ---------- Tarjetas de apps conectadas ----------
  var listaApps = document.getElementById('lista-apps');
  if (listaApps) {
    listaApps.innerHTML = apps.map(function (app) {
      var repo = estadoRepo(app);
      var col = COLORES[app._i % COLORES.length];
      var pie = repo.url
        ? '<a href="' + esc(repo.url) + '" target="_blank" rel="noopener">Ver el repositorio<span class="sr"> de ' + esc(app.nombre) + ' (pestaña nueva)</span></a>'
        : '<span class="sin">' + esc(repo.texto) + '</span>';
      return '<li class="app' + (app.en_integracion ? ' integra' : '') + '">' +
        '<div class="app-cab"><span class="app-ico" style="--c1:' + col[0] + ';--c2:' + col[1] + '">' + icono(app) + '</span><h3>' + esc(app.nombre) + '</h3></div>' +
        '<p>' + esc(app.que_hace) + '</p>' +
        '<p><b>Con PinDesk:</b> ' + esc(app.integracion) + '</p>' +
        '<div class="pie">' + (app.en_integracion ? '<span class="etq">En integración</span>' : '') + pie + '</div></li>';
    }).join('');
  }

  // ---------- Plataformas ----------
  var plat = document.getElementById('lista-plataformas');
  if (plat) {
    plat.innerHTML = (D.plataformas || []).map(function (p) {
      var descargas = (p.descargas || []).map(function (d) {
        if (!d.url) {
          return '<span class="btn" role="link" aria-disabled="true">' + esc(d.texto) + ' <small>· Próximamente</small></span>';
        }
        var flecha = svg('<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>', ' width="18" height="18"');
        var externo = /play\.google|apps\.apple|microsoft\.com|docs\.google/.test(d.url);
        return '<a class="btn' + (d.principal ? ' btn-pri' : '') + '" href="' + esc(d.url) + '"' + (externo ? ' target="_blank" rel="noopener"' : ' rel="noopener"') + '>' + (d.principal ? flecha : '') + esc(d.texto) + '</a>';
      }).join('');
      var base = RAIZ + 'docs/' + p.id + '/';
      return '<article class="plat' + (p.estado === 'disponible' ? ' destacada' : '') + '" id="plataforma-' + esc(p.id) + '">' +
        '<div class="plat-cab"><span class="plat-ico">' + svg(PLATAFORMAS[p.id] || ICONOS.generico, ' stroke-width="1.6"') + '</span><span class="chapa ' + esc(p.estado) + '">' + esc(p.estado_texto) + '</span></div>' +
        '<h3>' + esc(p.nombre) + '</h3>' + (p.subtitulo ? '<p class="sub">' + esc(p.subtitulo) + '</p>' : '') +
        '<p class="req">' + svg('<circle cx="12" cy="12" r="9"/><path d="M12 8h.01M11 12h1v5h1"/>', ' width="16" height="16"') + '<span>' + esc(p.requisito) + '</span></p>' +
        '<div class="descargas">' + descargas + '</div>' +
        '<div class="guias"><a class="btn btn-tut" href="' + base + 'tutorial-rapido.html">' + svg('<path d="M8 5.5v13l10-6.5z"/>', ' width="16" height="16"') + 'Tutorial rápido</a><a class="btn" href="' + base + '">Ver manual</a></div>' +
        '</article>';
    }).join('');
  }

  // ---------- Enlaces al manual ----------
  var man = document.getElementById('lista-manual');
  if (man) {
    man.innerHTML = (D.plataformas || []).map(function (p) {
      return '<li><a href="' + RAIZ + 'docs/' + esc(p.id) + '/">Manual de ' + esc(p.nombre) + (p.subtitulo && p.id === 'ios' ? ' (' + esc(p.subtitulo) + ')' : '') + ' <span>' + esc(p.estado_texto) + ' →</span></a></li>';
    }).join('');
  }
})();
