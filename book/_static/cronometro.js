/* Cronómetro de evaluaciones (componente reutilizable del sitio).
 *
 * Uso en cualquier página .md del libro (una línea de HTML, con líneas en blanco alrededor):
 *
 *   <div class="cronometro" data-minutos="110" data-titulo="Parte A" data-id="em-A"></div>
 *
 *   data-minutos  duración sugerida (se puede cambiar en la propia página)      [obligatorio]
 *   data-titulo   texto de la etiqueta superior                                  [opcional]
 *   data-id       nombre estable para recordar el estado entre recargas          [opcional]
 *
 * Qué hace: cuenta regresiva; pasado el cero sigue contando "tiempo de más" hasta que pulses
 * «Terminé», y entonces dice si fuiste sobrado, justo o corto. Solo suena dos veces: a 5 min del
 * final (si la duración es mayor de 5 min) y al llegar a cero. El estado se guarda en el navegador.
 * No depende de librerías ni de la red.
 */
(function () {
  'use strict';

  var PREFIJO = 'cronometro:v1:';
  var AVISO_MS = 5 * 60 * 1000;
  var instancias = [];
  var audioCtx = null;
  var activa = null;      /* cronómetro que se muestra flotante */

  /* ---------- utilidades ---------- */
  function guardar(clave, valor) {
    try { localStorage.setItem(PREFIJO + clave, JSON.stringify(valor)); } catch (e) { /* modo privado */ }
  }
  function leer(clave) {
    try {
      var v = localStorage.getItem(PREFIJO + clave);
      return v ? JSON.parse(v) : null;
    } catch (e) { return null; }
  }
  function dos(n) { return (n < 10 ? '0' : '') + n; }
  function limitar(n, a, b) { return Math.max(a, Math.min(b, n)); }

  function reloj(ms, horas) {
    var s = Math.max(0, Math.floor(ms / 1000));
    var h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60), seg = s % 60;
    return horas ? dos(h) + ':' + dos(m) + ':' + dos(seg) : dos(Math.floor(s / 60)) + ':' + dos(seg);
  }
  function duracion(ms) {
    var s = Math.round(Math.abs(ms) / 1000);
    var h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60), seg = s % 60;
    if (h > 0) return m > 0 ? h + ' h ' + m + ' min' : h + ' h';
    if (m >= 10) return m + ' min';
    if (m > 0) return m + ' min ' + seg + ' s';
    return seg + ' s';
  }

  /* ---------- sonido (solo dos avisos) ---------- */
  function prepararAudio() {
    try {
      var AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return;
      if (!audioCtx) audioCtx = new AC();
      if (audioCtx.state === 'suspended') audioCtx.resume();
    } catch (e) { audioCtx = null; }
  }
  function pitido(inicio, frecuencia, duracionS, volumen) {
    if (!audioCtx) return;
    var t0 = audioCtx.currentTime + inicio;
    var osc = audioCtx.createOscillator();
    var gan = audioCtx.createGain();
    osc.type = 'triangle';
    osc.frequency.value = frecuencia;
    gan.gain.setValueAtTime(0.0001, t0);
    gan.gain.exponentialRampToValueAtTime(volumen, t0 + 0.02);
    gan.gain.exponentialRampToValueAtTime(0.0001, t0 + duracionS);
    osc.connect(gan); gan.connect(audioCtx.destination);
    osc.start(t0); osc.stop(t0 + duracionS + 0.05);
  }
  function sonarAviso() { pitido(0, 880, 0.16, 0.18); pitido(0.26, 880, 0.16, 0.18); }
  function sonarFin() { pitido(0, 660, 0.45, 0.22); pitido(0.6, 660, 0.45, 0.22); pitido(1.2, 880, 0.8, 0.22); }

  /* ---------- componente ---------- */
  function Cronometro(el, indice) {
    this.el = el;
    el.dataset.listo = '1';
    this.sugerido = limitar(parseFloat(el.dataset.minutos) || 60, 1, 600);
    this.titulo = el.dataset.titulo || 'Cronómetro';
    this.clave = (location.pathname.replace(/[^a-z0-9]+/gi, '-') + ':' + (el.dataset.id || indice));
    var g = leer(this.clave) || {};
    this.plan = limitar(Math.round(g.plan || this.sugerido), 1, 600);
    this.acum = g.acum || 0;           /* ms ya usados antes del tramo actual */
    this.t0 = g.t0 || null;            /* marca de inicio del tramo en curso (null si está parado) */
    this.estado = g.estado || 'listo'; /* listo | corriendo | pausa | terminado */
    this.sonido = (leer('sonido') !== false);
    this.flota = (leer('flota') !== false);
    this.avisoDado = false;
    this.finDado = false;
    this.confirmaReinicio = null;
    this.candado = null;
    this.construir();
    this.sincronizarBanderas();
    if (this.estado === 'corriendo' && !this.t0) this.estado = 'pausa';
    if (this.estado === 'corriendo' || (this.estado === 'pausa' && !activa)) activa = this;
    this.pintar();
    var yo = this;
    this.timer = setInterval(function () { yo.tic(); }, 250);
    instancias.push(this);
  }

  Cronometro.prototype.construir = function () {
    var yo = this;
    var e = this.el;
    e.classList.add('cr-listo');
    e.innerHTML =
      '<div class="cr-cuerpo" data-estado="listo">' +
        '<div class="cr-cabecera">' +
          '<span class="cr-etiqueta"></span>' +
          '<span class="cr-estado-txt"></span>' +
        '</div>' +
        '<div class="cr-digitos" role="timer" aria-live="off"><span class="cr-valor"></span></div>' +
        '<div class="cr-controles">' +
          '<button type="button" class="cr-tecla cr-principal"></button>' +
          '<button type="button" class="cr-tecla cr-terminar">Terminé</button>' +
          '<button type="button" class="cr-tecla cr-reiniciar" aria-label="Reiniciar" title="Reiniciar">Reiniciar</button>' +
        '</div>' +
        '<div class="cr-config">' +
          '<span class="cr-stepper">' +
            '<button type="button" class="cr-mini cr-menos" aria-label="Quitar 5 minutos">−</button>' +
            '<input class="cr-min" type="number" inputmode="numeric" min="1" max="600" step="1" aria-label="Duración en minutos">' +
            '<button type="button" class="cr-mini cr-mas" aria-label="Agregar 5 minutos">+</button>' +
          '</span>' +
          '<span class="cr-unidad">min</span>' +
          '<button type="button" class="cr-enlace cr-sug"></button>' +
          '<button type="button" class="cr-enlace cr-snd" aria-pressed="true"></button>' +
          '<button type="button" class="cr-enlace cr-flt" aria-pressed="true"></button>' +
        '</div>' +
        '<p class="cr-resultado" role="status" aria-live="polite"></p>' +
      '</div>';
    var q = function (s) { return e.querySelector(s); };
    this.cuerpo = q('.cr-cuerpo');
    this.etiqueta = q('.cr-etiqueta');
    this.estadoTxt = q('.cr-estado-txt');
    this.valor = q('.cr-valor');
    this.bPrincipal = q('.cr-principal');
    this.bTerminar = q('.cr-terminar');
    this.bReiniciar = q('.cr-reiniciar');
    this.inputMin = q('.cr-min');
    this.bMenos = q('.cr-menos');
    this.bMas = q('.cr-mas');
    this.bSug = q('.cr-sug');
    this.bSnd = q('.cr-snd');
    this.bFlt = q('.cr-flt');
    this.resultado = q('.cr-resultado');
    this.etiqueta.textContent = this.titulo;

    this.bPrincipal.addEventListener('click', function () {
      if (yo.estado === 'corriendo') yo.pausar(); else yo.iniciar();
    });
    this.bTerminar.addEventListener('click', function () { yo.terminar(); });
    this.bReiniciar.addEventListener('click', function () { yo.pedirReinicio(); });
    this.bMenos.addEventListener('click', function () { yo.cambiarPlan(yo.plan - 5); });
    this.bMas.addEventListener('click', function () { yo.cambiarPlan(yo.plan + 5); });
    this.inputMin.addEventListener('change', function () { yo.cambiarPlan(parseInt(yo.inputMin.value, 10)); });
    this.bSug.addEventListener('click', function () { yo.cambiarPlan(yo.sugerido); });
    this.bSnd.addEventListener('click', function () {
      yo.sonido = !yo.sonido;
      guardar('sonido', yo.sonido);
      yo.sincronizarSonidoTecla();
      if (yo.sonido) prepararAudio();
    });
    this.bFlt.addEventListener('click', function () {
      yo.flota = !yo.flota;
      guardar('flota', yo.flota);
      yo.pintar();
    });
  };

  Cronometro.prototype.usado = function () {
    return this.acum + (this.t0 ? Date.now() - this.t0 : 0);
  };
  Cronometro.prototype.restante = function () { return this.plan * 60000 - this.usado(); };

  Cronometro.prototype.sincronizarBanderas = function () {
    /* Al recargar no se repiten los sonidos de umbrales ya superados. */
    var r = this.restante();
    this.avisoDado = (this.plan <= 5) || r <= AVISO_MS;
    this.finDado = r <= 0;
  };

  Cronometro.prototype.persistir = function () {
    guardar(this.clave, { plan: this.plan, acum: this.acum, t0: this.t0, estado: this.estado });
  };

  Cronometro.prototype.iniciar = function () {
    var yo = this;
    if (this.estado === 'terminado') return;
    prepararAudio();
    instancias.forEach(function (o) { if (o !== yo && o.estado === 'corriendo') o.pausar(); });
    if (this.estado === 'listo') { this.acum = 0; this.avisoDado = (this.plan <= 5); this.finDado = false; this.resultado.textContent = ''; }
    this.t0 = Date.now();
    this.estado = 'corriendo';
    activa = this;
    instancias.forEach(function (o) { if (o !== yo) o.pintar(); });
    this.pedirPantallaActiva();
    this.persistir(); this.pintar();
  };
  Cronometro.prototype.pausar = function () {
    if (this.estado !== 'corriendo') return;
    this.acum = this.usado(); this.t0 = null;
    this.estado = 'pausa';
    this.soltarPantallaActiva();
    this.persistir(); this.pintar();
  };
  Cronometro.prototype.terminar = function () {
    if (this.estado === 'listo' || this.estado === 'terminado') return;
    this.acum = this.usado(); this.t0 = null;
    this.estado = 'terminado';
    this.soltarPantallaActiva();
    var usado = this.acum, plan = this.plan * 60000, r = usado / plan, txt;
    var base = 'Usaste ' + duracion(usado) + ' de ' + duracion(plan) + '. ';
    if (r <= 0.85) txt = base + 'Sobrado: te quedaron ' + duracion(plan - usado) + '. Puedes repasar con calma o subir la exigencia.';
    else if (r <= 1) txt = base + 'Justo: terminaste con ' + duracion(plan - usado) + ' de margen.';
    else txt = base + 'Corto: te pasaste ' + duracion(usado - plan) + '. Practica los problemas que más tiempo te tomaron.';
    this.resultado.textContent = txt;
    this.persistir(); this.pintar();
  };
  Cronometro.prototype.pedirReinicio = function () {
    var yo = this;
    if (this.estado === 'listo') return;
    if (this.estado !== 'terminado' && this.confirmaReinicio === null) {
      this.confirmaReinicio = setTimeout(function () { yo.confirmaReinicio = null; yo.pintar(); }, 3000);
      this.pintar();
      return;
    }
    if (this.confirmaReinicio !== null) { clearTimeout(this.confirmaReinicio); this.confirmaReinicio = null; }
    this.acum = 0; this.t0 = null; this.estado = 'listo';
    this.avisoDado = (this.plan <= 5); this.finDado = false;
    this.resultado.textContent = '';
    this.soltarPantallaActiva();
    this.persistir(); this.pintar();
  };
  Cronometro.prototype.cambiarPlan = function (n) {
    if (this.estado !== 'listo' || isNaN(n)) { this.pintar(); return; }
    this.plan = limitar(Math.round(n), 1, 600);
    this.avisoDado = (this.plan <= 5);
    this.persistir(); this.pintar();
  };

  Cronometro.prototype.tic = function () {
    if (this.estado !== 'corriendo') return;
    var r = this.restante();
    if (!this.avisoDado && r <= AVISO_MS) {
      this.avisoDado = true;
      if (this.sonido) sonarAviso();
    }
    if (!this.finDado && r <= 0) {
      this.finDado = true;
      if (this.sonido) sonarFin();
    }
    this.pintar();
  };

  /* Mantiene la pantalla encendida mientras corre (útil en el celular). */
  Cronometro.prototype.pedirPantallaActiva = function () {
    var yo = this;
    try {
      if (navigator.wakeLock && navigator.wakeLock.request) {
        navigator.wakeLock.request('screen').then(function (l) { yo.candado = l; }, function () {});
      }
    } catch (e) { /* no disponible */ }
  };
  Cronometro.prototype.soltarPantallaActiva = function () {
    try { if (this.candado) { this.candado.release(); this.candado = null; } } catch (e) { /* nada */ }
  };

  Cronometro.prototype.sincronizarSonidoTecla = function () {
    this.bSnd.textContent = this.sonido ? 'avisos: sí' : 'avisos: no';
    this.bSnd.setAttribute('aria-pressed', this.sonido ? 'true' : 'false');
  };

  Cronometro.prototype.pintar = function () {
    var plan = this.plan * 60000;
    var horas = this.plan >= 60;
    var r = this.restante();
    var extra = r < 0;
    var txt = extra ? '+' + reloj(-r, horas) : reloj(r, horas);
    if (this.estado === 'listo') txt = reloj(plan, horas);
    this.valor.textContent = txt;

    /* Blanco todo el tiempo; rojo solo en los últimos 5 min (y al pasarse). */
    var rojo = this.estado !== 'listo' && this.estado !== 'terminado' && (extra || (r <= AVISO_MS && this.plan > 5));
    if (this.estado === 'terminado') rojo = extra;
    this.cuerpo.setAttribute('data-estado', this.estado);
    this.cuerpo.setAttribute('data-rojo', rojo ? '1' : '0');

    var etiquetas = { listo: '', corriendo: '', pausa: 'en pausa', terminado: 'terminado' };
    var et = etiquetas[this.estado];
    if (this.estado === 'corriendo' && extra) et = 'tiempo cumplido';
    this.estadoTxt.textContent = et;

    this.bPrincipal.textContent = { corriendo: 'Pausar', pausa: 'Continuar', terminado: 'Terminado', listo: 'Iniciar' }[this.estado];
    this.bPrincipal.disabled = this.estado === 'terminado';
    this.bTerminar.disabled = (this.estado === 'listo' || this.estado === 'terminado');
    this.bReiniciar.disabled = (this.estado === 'listo');
    this.bReiniciar.textContent = this.confirmaReinicio !== null ? '¿Seguro?' : 'Reiniciar';

    var editable = this.estado === 'listo';
    this.inputMin.disabled = !editable; this.bMenos.disabled = !editable || this.plan <= 1; this.bMas.disabled = !editable || this.plan >= 600;
    if (document.activeElement !== this.inputMin) this.inputMin.value = this.plan;
    this.bSug.textContent = 'sugerido ' + this.sugerido + ' min';
    this.bSug.disabled = !editable || this.plan === this.sugerido;
    this.bSnd.style.display = this.bFlt.style.display = this.bSug.style.display = this.estado === 'terminado' ? 'none' : '';
    this.sincronizarSonidoTecla();
    this.bFlt.textContent = this.flota ? 'esquina: sí' : 'esquina: no';
    this.bFlt.setAttribute('aria-pressed', this.flota ? 'true' : 'false');

    /* Flotante: mientras corre o está en pausa se queda fijo en una esquina de la pantalla. */
    var activo = (this.estado === 'corriendo' || this.estado === 'pausa') && this.flota && activa === this;
    if (activo && !this.el.classList.contains('cr-flota-activo')) this.el.style.minHeight = this.el.offsetHeight + 'px';
    if (!activo && this.el.classList.contains('cr-flota-activo')) this.el.style.minHeight = '';
    this.el.classList.toggle('cr-flota-activo', activo);
    this.cuerpo.classList.toggle('cr-flota', activo);
  };

  /* ---------- arranque ---------- */
  function iniciar() {
    var nodos = document.querySelectorAll('.cronometro');
    for (var i = 0; i < nodos.length; i++) {
      if (!nodos[i].dataset.listo) new Cronometro(nodos[i], i);
    }
    instancias.forEach(function (c) { c.pintar(); });
  }
  document.addEventListener('visibilitychange', function () {
    if (document.visibilityState !== 'visible') return;
    instancias.forEach(function (c) { c.tic(); if (c.estado === 'corriendo') c.pedirPantallaActiva(); });
  });
  window.addEventListener('pagehide', function () {
    instancias.forEach(function (c) { c.persistir(); });
  });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', iniciar);
  else iniciar();
})();
