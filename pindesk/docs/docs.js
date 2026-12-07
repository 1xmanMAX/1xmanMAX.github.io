/* Manual de PinDesk: buscador (índice en busqueda.js, filtrado en el navegador), cajón lateral en móvil,
   «En esta página» con resaltado al desplazar y selector de plataforma. Sin librerías. */
(function () {
  'use strict';
  var raiz = document.body.getAttribute('data-raiz') || '';
  var plat = document.body.getAttribute('data-plataforma') || '';

  // ---------- Selector de plataforma ----------
  var sel = document.querySelector('select[data-ir]');
  if (sel) sel.addEventListener('change', function () { if (sel.value) location.href = sel.value; });

  // ---------- Cajón lateral (móvil) ----------
  var lat = document.getElementById('lateral');
  var btn = document.querySelector('.cajon-btn');
  var velo = document.querySelector('[data-cerrar-cajon]');
  function cajon(abrir) {
    if (!lat || !btn) return;
    lat.classList.toggle('abierto', abrir);
    btn.setAttribute('aria-expanded', abrir ? 'true' : 'false');
    if (velo) velo.hidden = !abrir;
    if (abrir) { var a = lat.querySelector('a.activo') || lat.querySelector('a'); if (a) a.focus(); }
  }
  if (btn && lat) btn.addEventListener('click', function () { cajon(!lat.classList.contains('abierto')); });
  else if (btn) btn.hidden = true;
  if (velo) velo.addEventListener('click', function () { cajon(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && lat && lat.classList.contains('abierto')) { cajon(false); btn.focus(); } });

  // ---------- En esta página ----------
  var enlaces = Array.prototype.slice.call(document.querySelectorAll('.toc a'));
  if (enlaces.length && 'IntersectionObserver' in window) {
    var porId = {};
    enlaces.forEach(function (a) { porId[decodeURIComponent(a.hash.slice(1))] = a; });
    var titulos = enlaces.map(function (a) { return document.getElementById(decodeURIComponent(a.hash.slice(1))); }).filter(Boolean);
    var visibles = {};
    var marcar = function () {
      var activo = null;
      for (var i = 0; i < titulos.length; i++) {
        if (titulos[i].getBoundingClientRect().top <= 140) activo = titulos[i]; else break;
      }
      if (!activo) activo = titulos[0];
      enlaces.forEach(function (a) { a.classList.remove('activo'); a.removeAttribute('aria-current'); });
      var a = activo && porId[activo.id];
      if (a) { a.classList.add('activo'); a.setAttribute('aria-current', 'true'); }
    };
    var io = new IntersectionObserver(function (ents) { ents.forEach(function (e) { visibles[e.target.id] = e.isIntersecting; }); marcar(); }, { rootMargin: '-80px 0px -60% 0px' });
    titulos.forEach(function (t) { io.observe(t); });
    window.addEventListener('scroll', function () { window.requestAnimationFrame(marcar); }, { passive: true });
    marcar();
  }

  // ---------- Buscador ----------
  var q = document.getElementById('q');
  var res = document.getElementById('resultados');
  var datos = window.PINDESK_BUSQUEDA || [];
  if (!q || !res) return;
  var esMac = /Mac|iPhone|iPad/.test(navigator.platform || navigator.userAgent);
  var atajo = document.querySelector('.buscador .atajo kbd');
  if (atajo && esMac) atajo.textContent = '⌘';

  function norm(s) { return String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase(); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function resaltar(texto, palabras) {
    var t = esc(texto);
    palabras.forEach(function (p) {
      if (p.length < 2) return;
      var n = norm(t), out = '', i = 0, k;
      while ((k = n.indexOf(p, i)) !== -1) { out += t.slice(i, k) + '<mark>' + t.slice(k, k + p.length) + '</mark>'; i = k + p.length; }
      t = out + t.slice(i);
    });
    return t;
  }
  function fragmento(texto, palabra) {
    var n = norm(texto), k = n.indexOf(palabra);
    if (k < 0) return texto.slice(0, 110);
    var ini = Math.max(0, k - 40);
    return (ini > 0 ? '…' : '') + texto.slice(ini, ini + 120);
  }
  var indice = datos.map(function (d) {
    return { d: d, t: norm(d.t), s: norm(d.s + ' ' + d.d), h: d.h.map(function (h) { return [h[0], h[1], norm(h[1])]; }), x: norm(d.x) };
  });
  var actual = -1;

  function buscar() {
    var texto = q.value.trim();
    var palabras = norm(texto).split(/\s+/).filter(Boolean);
    if (!palabras.length) { cerrar(); return; }
    var lista = [];
    indice.forEach(function (e) {
      var puntos = 0, ancla = '', todo = true;
      palabras.forEach(function (p) {
        var hit = 0;
        if (e.t.indexOf(p) !== -1) hit += 10;
        if (e.s.indexOf(p) !== -1) hit += 4;
        for (var i = 0; i < e.h.length; i++) if (e.h[i][2].indexOf(p) !== -1) { hit += 5; if (!ancla) ancla = e.h[i][0]; break; }
        if (e.x.indexOf(p) !== -1) hit += 1;
        if (!hit) todo = false;
        puntos += hit;
      });
      if (!todo) return;
      if (e.d.p === plat) puntos += 8;
      lista.push({ e: e, puntos: puntos, ancla: ancla });
    });
    lista.sort(function (a, b) { return b.puntos - a.puntos; });
    lista = lista.slice(0, 12);
    if (!lista.length) {
      res.innerHTML = '<p class="vacio">Nada encontrado para «' + esc(texto) + '».</p>';
    } else {
      res.innerHTML = lista.map(function (r, i) {
        var d = r.e.d;
        var url = raiz + d.u + (r.ancla && r.e.t.indexOf(palabras[0]) === -1 ? '#' + r.ancla : '');
        return '<a role="option" id="r' + i + '" aria-selected="false" href="' + esc(url) + '"><strong><span class="rp">' + esc(d.pn) + '</span>' + resaltar(d.t, palabras) + '</strong><span>' + resaltar(fragmento(d.d ? d.d + ' — ' + d.x : d.x, palabras[0]), palabras) + '</span></a>';
      }).join('');
    }
    res.hidden = false;
    q.setAttribute('aria-expanded', 'true');
    actual = -1;
  }
  function cerrar() { res.hidden = true; q.setAttribute('aria-expanded', 'false'); q.removeAttribute('aria-activedescendant'); actual = -1; }
  function mover(d) {
    var items = res.querySelectorAll('a');
    if (!items.length) return;
    if (actual >= 0) items[actual].setAttribute('aria-selected', 'false');
    actual = (actual + d + items.length) % items.length;
    items[actual].setAttribute('aria-selected', 'true');
    items[actual].scrollIntoView({ block: 'nearest' });
    q.setAttribute('aria-activedescendant', items[actual].id);
  }
  q.addEventListener('input', buscar);
  q.addEventListener('focus', function () { if (q.value.trim()) buscar(); });
  q.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowDown') { e.preventDefault(); if (res.hidden) buscar(); mover(1); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); mover(-1); }
    else if (e.key === 'Enter') {
      var items = res.querySelectorAll('a');
      var a = items[actual >= 0 ? actual : 0];
      if (a) { e.preventDefault(); location.href = a.getAttribute('href'); }
    } else if (e.key === 'Escape') { if (!res.hidden) { cerrar(); } else { q.value = ''; q.blur(); } }
  });
  document.addEventListener('click', function (e) { if (!e.target.closest('.buscador')) cerrar(); });
  document.addEventListener('keydown', function (e) {
    var escribiendo = /^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement && document.activeElement.tagName) || (document.activeElement && document.activeElement.isContentEditable);
    if ((e.ctrlKey || e.metaKey) && (e.key === 'k' || e.key === 'K')) { e.preventDefault(); q.focus(); q.select(); }
    else if (e.key === '/' && !escribiendo) { e.preventDefault(); q.focus(); }
  });
})();
