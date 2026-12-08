/* Modo día y noche de la web de PinDesk (portada y manual).
   Se carga en <head> para aplicar el tema guardado antes de pintar. Sin tema guardado manda el sistema
   (prefers-color-scheme). El botón [data-tema-boton] alterna y lo recuerda en localStorage. */
(function () {
  var CLAVE = 'pindesk-tema';
  var raiz = document.documentElement;
  function leer() { try { return localStorage.getItem(CLAVE); } catch (e) { return null; } }
  function guardar(v) { try { localStorage.setItem(CLAVE, v); } catch (e) { /* sin almacenamiento: solo esta visita */ } }
  function sistemaOscuro() { return !!(window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches); }
  function actual() { return raiz.getAttribute('data-theme') || (sistemaOscuro() ? 'dark' : 'light'); }
  var guardado = leer();
  if (guardado === 'dark' || guardado === 'light') raiz.setAttribute('data-theme', guardado);

  function pintarBotones() {
    var oscuro = actual() === 'dark';
    var botones = document.querySelectorAll('[data-tema-boton]');
    for (var i = 0; i < botones.length; i++) {
      botones[i].setAttribute('aria-pressed', oscuro ? 'true' : 'false');
      botones[i].setAttribute('aria-label', oscuro ? 'Cambiar a modo día' : 'Cambiar a modo noche');
      botones[i].title = oscuro ? 'Modo día' : 'Modo noche';
    }
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute('content', oscuro ? '#070B1A' : '#F4F6FB');
  }
  /* Los vídeos del manual traen su versión de noche en data-noche (y el póster en data-poster-noche): se pone la
     del tema que se ve. Con «reducir movimiento» no arrancan solos: se quedan en el póster con sus controles. */
  function videosDelTema() {
    var oscuro = actual() === 'dark';
    var quieto = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var vs = document.querySelectorAll('video[data-poster-noche], video source[data-noche]');
    var hechos = [];
    for (var i = 0; i < vs.length; i++) {
      var v = vs[i].tagName === 'VIDEO' ? vs[i] : vs[i].parentNode;
      if (hechos.indexOf(v) < 0) hechos.push(v);
    }
    for (var k = 0; k < hechos.length; k++) {
      var vid = hechos[k];
      if (!vid.getAttribute('data-poster-dia')) vid.setAttribute('data-poster-dia', vid.getAttribute('poster') || '');
      var cambia = false;
      var fuentes = vid.querySelectorAll('source');
      for (var j = 0; j < fuentes.length; j++) {
        var s = fuentes[j];
        if (!s.getAttribute('data-dia')) s.setAttribute('data-dia', s.getAttribute('src'));
        var quiere = oscuro && s.getAttribute('data-noche') ? s.getAttribute('data-noche') : s.getAttribute('data-dia');
        if (s.getAttribute('src') !== quiere) { s.setAttribute('src', quiere); cambia = true; }
      }
      var poster = oscuro && vid.getAttribute('data-poster-noche') ? vid.getAttribute('data-poster-noche') : vid.getAttribute('data-poster-dia');
      if (poster) vid.setAttribute('poster', poster);
      if (quieto) { vid.removeAttribute('autoplay'); vid.controls = true; if (!vid.paused) vid.pause(); }
      if (cambia) { vid.load(); if (!quieto) { var p = vid.play(); if (p && p.catch) p.catch(function () {}); } }
    }
  }
  window.PinDeskTema = { actual: actual, videos: videosDelTema };
  document.addEventListener('DOMContentLoaded', function () {
    pintarBotones();
    videosDelTema();
    document.addEventListener('click', function (ev) {
      var b = ev.target.closest && ev.target.closest('[data-tema-boton]');
      if (!b) return;
      var nuevo = actual() === 'dark' ? 'light' : 'dark';
      raiz.setAttribute('data-theme', nuevo);
      guardar(nuevo);
      pintarBotones();
      videosDelTema();
    });
    if (window.matchMedia) {
      var mq = window.matchMedia('(prefers-color-scheme: dark)');
      var cambio = function () { if (!leer()) { pintarBotones(); videosDelTema(); } };
      if (mq.addEventListener) mq.addEventListener('change', cambio); else if (mq.addListener) mq.addListener(cambio);
    }
  });
})();
