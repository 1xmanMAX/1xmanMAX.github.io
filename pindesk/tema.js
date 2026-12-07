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
  window.PinDeskTema = { actual: actual };
  document.addEventListener('DOMContentLoaded', function () {
    pintarBotones();
    document.addEventListener('click', function (ev) {
      var b = ev.target.closest && ev.target.closest('[data-tema-boton]');
      if (!b) return;
      var nuevo = actual() === 'dark' ? 'light' : 'dark';
      raiz.setAttribute('data-theme', nuevo);
      guardar(nuevo);
      pintarBotones();
    });
    if (window.matchMedia) {
      var mq = window.matchMedia('(prefers-color-scheme: dark)');
      var cambio = function () { if (!leer()) pintarBotones(); };
      if (mq.addEventListener) mq.addEventListener('change', cambio); else if (mq.addListener) mq.addListener(cambio);
    }
  });
})();
