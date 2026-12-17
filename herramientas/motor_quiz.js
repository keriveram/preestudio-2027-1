/* Motor de quices autocalificados del preestudio 2027-1.
 * Funciona en el sitio estático (Jupyter Book), en Jupyter y en Colab, sin kernel.
 * Los datos llegan codificados en base64 para que las respuestas no se vean a simple vista.
 * Uso: PQuiz.montar(idDelContenedor, datosBase64, rutaRelativaALaRaizDelSitio)
 */
(function () {
  if (window.PQuiz) { return; }
  var BASE_SITIO = "https://keriveram.github.io/preestudio-2027-1/";

  var CSS = [
    ".pq-caja{border:1px solid rgba(127,127,127,.45);border-radius:10px;padding:14px 16px;margin:12px 0;font-size:15px;line-height:1.5;}",
    ".pq-titulo{font-weight:700;font-size:1.08em;margin-bottom:6px;}",
    ".pq-nota{font-size:.9em;opacity:.8;margin-bottom:8px;}",
    ".pq-pregunta{border-top:1px dashed rgba(127,127,127,.4);padding:10px 0 8px 0;}",
    ".pq-enunciado{margin-bottom:6px;}",
    ".pq-opcion{display:block;margin:3px 0 3px 6px;cursor:pointer;}",
    ".pq-opcion input{margin-right:7px;}",
    ".pq-num{padding:4px 8px;border:1px solid rgba(127,127,127,.6);border-radius:6px;min-width:12em;background:transparent;color:inherit;font-size:15px;}",
    ".pq-boton{margin:6px 8px 0 0;padding:4px 12px;border-radius:6px;border:1px solid rgba(127,127,127,.6);background:rgba(127,127,127,.12);color:inherit;cursor:pointer;font-size:14px;}",
    ".pq-boton:hover{background:rgba(127,127,127,.25);}",
    ".pq-fb{margin-top:6px;padding:6px 10px;border-radius:6px;display:none;}",
    ".pq-bien{background:rgba(40,167,69,.16);border-left:4px solid #28a745;}",
    ".pq-mal{background:rgba(220,53,69,.14);border-left:4px solid #dc3545;}",
    ".pq-info{background:rgba(0,123,255,.12);border-left:4px solid #3b82f6;}",
    ".pq-marcador{margin-top:10px;font-weight:600;}",
    ".pq-tabla{border-collapse:collapse;margin:8px 0;}",
    ".pq-tabla td,.pq-tabla th{border:1px solid rgba(127,127,127,.45);padding:4px 10px;text-align:left;}",
    ".pq-ayuda{font-size:.85em;opacity:.75;margin-left:4px;}"
  ].join("\n");

  function decodificar(b64) {
    var bin = atob(b64);
    var bytes = new Uint8Array(bin.length);
    for (var i = 0; i < bin.length; i++) { bytes[i] = bin.charCodeAt(i); }
    return JSON.parse(new TextDecoder("utf-8").decode(bytes));
  }

  function el(etiqueta, clase, html) {
    var e = document.createElement(etiqueta);
    if (clase) { e.className = clase; }
    if (html !== undefined) { e.innerHTML = html; }
    return e;
  }

  function barajar(arr) {
    var a = arr.slice();
    for (var i = a.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var t = a[i]; a[i] = a[j]; a[j] = t;
    }
    return a;
  }

  /* --- MathJax: usa el de la página si existe; si no, lo carga (Colab, Jupyter). --- */
  var intentosMJ = 0;
  function tipografiar(nodo) {
    var MJ = window.MathJax;
    if (MJ && MJ.typesetPromise) {
      try { MJ.typesetPromise([nodo]).catch(function () {}); } catch (e) {}
      return;
    }
    if (MJ && MJ.startup && MJ.startup.promise) {
      MJ.startup.promise.then(function () { tipografiar(nodo); });
      return;
    }
    var hayScript = document.querySelector('script[src*="mathjax"]');
    if ((hayScript || MJ) && intentosMJ < 40) {
      intentosMJ++;
      setTimeout(function () { tipografiar(nodo); }, 300);
      return;
    }
    if (window.__pqCargandoMJ) {
      window.__pqCargandoMJ.push(nodo);
      return;
    }
    window.__pqCargandoMJ = [nodo];
    window.MathJax = {
      tex: { inlineMath: [["\\(", "\\)"]], displayMath: [["\\[", "\\]"]] },
      startup: { typeset: false },
      options: { processHtmlClass: "pq-caja" }
    };
    var s = document.createElement("script");
    s.src = "https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js";
    s.async = true;
    s.onload = function () {
      window.MathJax.startup.promise.then(function () {
        window.MathJax.typesetPromise(window.__pqCargandoMJ).catch(function () {});
      });
    };
    document.head.appendChild(s);
  }

  /* --- Respuestas numéricas: acepta 0,25  1/4  2*pi  sqrt(2)/2  1e-3 --- */
  function evaluar(texto) {
    var s = String(texto).trim().toLowerCase();
    if (!s) { return NaN; }
    s = s.replace(/\s+/g, "").replace(/,/g, ".").replace(/π/g, "pi").replace(/×|·/g, "*")
         .replace(/−/g, "-").replace(/√/g, "sqrt").replace(/\^/g, "**");
    s = s.replace(/(\d)(pi|sqrt|ln|\()/g, "$1*$2").replace(/\)(\d|pi|\()/g, ")*$1");
    var resto = s.replace(/sqrt|ln|pi/g, "").replace(/(\d)e([+\-]?\d)/g, "$1$2").replace(/e/g, "");
    if (/[^0-9.+\-*/()]/.test(resto)) { return NaN; }
    s = s.replace(/(^|[^0-9.a-z])e(?![0-9a-z])/g, "$1(Math.E)")
         .replace(/sqrt/g, "Math.sqrt").replace(/ln/g, "Math.log").replace(/pi/g, "(Math.PI)");
    try {
      var v = Function('"use strict";return (' + s + ");")();
      return (typeof v === "number") ? v : NaN;
    } catch (e) { return NaN; }
  }

  function numeroCorrecto(p, x) {
    if (isNaN(x)) { return false; }
    var tol = (p.tol !== undefined && p.tol !== null) ? p.tol
            : Math.max(Math.abs(p.valor) * (p.tolRel !== undefined ? p.tolRel : 0.01), 1e-9);
    return Math.abs(x - p.valor) <= tol;
  }

  /* --- Construcción de una pregunta --- */
  function construirPregunta(datos, p, i, uid, modo) {
    var caja = el("div", "pq-pregunta");
    caja.appendChild(el("div", "pq-enunciado", "<b>" + (i + 1) + ".</b> " + p.texto));
    var entrada = { p: p, caja: caja, intentos: 0, resuelta: false };

    if (p.tipo === "numero") {
      var fila = el("div");
      var inp = el("input", "pq-num");
      inp.type = "text";
      inp.placeholder = "Tu respuesta";
      fila.appendChild(inp);
      fila.appendChild(el("span", "pq-ayuda", "Acepta 0,25 · 1/4 · 2*pi · sqrt(2)"));
      caja.appendChild(fila);
      entrada.leer = function () { return evaluar(inp.value); };
      entrada.vacia = function () { return inp.value.trim() === ""; };
      inp.addEventListener("keydown", function (ev) {
        if (ev.key === "Enter" && entrada.comprobar) { entrada.comprobar(); }
      });
    } else {
      var tipoInput = (p.tipo === "multiple") ? "checkbox" : "radio";
      if (p.tipo === "multiple") {
        caja.appendChild(el("div", "pq-ayuda", "Puede haber varias correctas: marca todas."));
      }
      var orden = barajar(p.opciones.map(function (o, k) { return k; }));
      var inputs = [];
      orden.forEach(function (k) {
        var o = p.opciones[k];
        var lab = el("label", "pq-opcion");
        var inp2 = el("input");
        inp2.type = tipoInput;
        inp2.name = uid + "-" + i;
        inp2.value = k;
        lab.appendChild(inp2);
        lab.appendChild(el("span", "", o.t));
        caja.appendChild(lab);
        inputs.push(inp2);
      });
      entrada.leer = function () {
        return inputs.filter(function (x) { return x.checked; }).map(function (x) { return +x.value; });
      };
      entrada.vacia = function () { return entrada.leer().length === 0; };
    }

    var fb = el("div", "pq-fb");
    entrada.fb = fb;

    entrada.evaluar = function () {
      var r = entrada.leer();
      if (p.tipo === "numero") { return { ok: numeroCorrecto(p, r), elegidas: [] }; }
      var correctas = [];
      p.opciones.forEach(function (o, k) { if (o.ok) { correctas.push(k); } });
      var ok = r.length === correctas.length && r.every(function (k) { return correctas.indexOf(k) >= 0; });
      return { ok: ok, elegidas: r };
    };

    entrada.textoRespuesta = function () {
      if (p.tipo === "numero") { return "La respuesta es " + (p.mostrar || String(p.valor)) + "."; }
      var t = p.opciones.filter(function (o) { return o.ok; }).map(function (o) { return o.t; });
      return (t.length > 1 ? "Las correctas son: " : "La correcta es: ") + t.join(" · ");
    };

    entrada.mostrar = function (ok, elegidas, final) {
      var html = "";
      if (ok) {
        html = "✅ <b>¡Correcto!</b>";
        if (p.explicacion) { html += "<br>" + p.explicacion; }
        fb.className = "pq-fb pq-bien";
      } else {
        html = "❌ <b>No todavía.</b>";
        var fbs = [];
        (elegidas || []).forEach(function (k) { if (p.opciones[k].fb) { fbs.push(p.opciones[k].fb); } });
        if (p.tipo === "numero" && p.fb) { fbs.push(p.fb); }
        if (fbs.length) { html += " " + fbs.join(" "); }
        if (final) {
          html += "<br>" + entrada.textoRespuesta();
          if (p.explicacion) { html += "<br>" + p.explicacion; }
        }
        fb.className = "pq-fb pq-mal";
      }
      fb.innerHTML = html;
      fb.style.display = "block";
      tipografiar(fb);
    };

    if (modo === "quiz") {
      var botones = el("div");
      var bC = el("button", "pq-boton", "Comprobar");
      var bV = el("button", "pq-boton", "Ver respuesta");
      bV.style.display = "none";
      botones.appendChild(bC);
      botones.appendChild(bV);
      caja.appendChild(botones);
      entrada.comprobar = function () {
        if (entrada.vacia()) {
          fb.className = "pq-fb pq-info"; fb.innerHTML = "Escribe o elige una respuesta primero.";
          fb.style.display = "block"; return;
        }
        entrada.intentos++;
        var res = entrada.evaluar();
        entrada.mostrar(res.ok, res.elegidas, false);
        if (res.ok && !entrada.resuelta) {
          entrada.resuelta = true;
          if (entrada.intentos === 1) { datos._aciertos++; }
          datos._resueltas++;
          datos._actualizar();
        }
        if (!res.ok && entrada.intentos >= 2) { bV.style.display = "inline-block"; }
      };
      bC.addEventListener("click", entrada.comprobar);
      bV.addEventListener("click", function () {
        entrada.mostrar(false, [], true);
        if (!entrada.resuelta) { entrada.resuelta = true; datos._resueltas++; datos._actualizar(); }
      });
    }
    caja.appendChild(fb);
    return entrada;
  }

  function urlTema(datos, url) {
    if (/^https?:/.test(url)) { return url; }
    var enSitio = (typeof DOCUMENTATION_OPTIONS !== "undefined");
    return (enSitio ? (datos._raiz || "") : BASE_SITIO) + url;
  }

  function calificarDiagnostico(datos, entradas, zona) {
    var porTema = {};
    var total = 0;
    entradas.forEach(function (e) {
      var res = e.evaluar();
      e.mostrar(res.ok, res.elegidas, true);
      if (res.ok) { total++; }
      var t = e.p.tema || "otros";
      if (!porTema[t]) { porTema[t] = { bien: 0, n: 0 }; }
      porTema[t].n++;
      if (res.ok) { porTema[t].bien++; }
    });
    var html = "<div class='pq-titulo'>Resultado: " + total + " de " + entradas.length + "</div>";
    html += "<table class='pq-tabla'><tr><th>Tema</th><th>Aciertos</th><th>Qué hacer</th></tr>";
    var repasar = [];
    Object.keys(datos.temas || {}).forEach(function (clave) {
      var info = datos.temas[clave];
      var r = porTema[clave];
      if (!r) { return; }
      var frac = r.bien / r.n;
      var estado;
      if (frac >= 0.99) { estado = "✅ Listo"; }
      else if (frac >= 0.5) { estado = "🟡 Repaso rápido"; repasar.push(clave); }
      else { estado = "🔴 Repasar con calma"; repasar.push(clave); }
      var enlace = info.url ? " — <a href='" + urlTema(datos, info.url) + "'>ir al repaso</a>" : "";
      html += "<tr><td>" + info.nombre + (info.materias ? "<br><span class='pq-ayuda'>Lo usan: " + info.materias + "</span>" : "") +
              "</td><td>" + r.bien + "/" + r.n + "</td><td>" + estado + (frac < 0.99 ? enlace : "") + "</td></tr>";
    });
    html += "</table>";
    var fracTotal = entradas.length ? total / entradas.length : 0;
    var nivel = (datos.niveles || []).filter(function (n) { return fracTotal >= n.min - 1e-9; })[0];
    if (nivel) {
      html += "<div class='pq-fb pq-info' style='display:block'><b>Veredicto:</b> " + nivel.msg + "</div>";
    }
    if (repasar.length === 0) {
      html += "<p>🎉 Tienes los prerrequisitos frescos. Puedes pasar directo a las unidades.</p>";
    } else {
      html += "<p><b>Plan sugerido:</b> haz primero los repasos marcados con 🔴, luego los 🟡. " +
              "Cada mini-repaso toma 20-40 minutos. Después vuelve a presentar este diagnóstico.</p>";
    }
    zona.innerHTML = html;
    zona.style.display = "block";
    tipografiar(zona);
  }

  function montar(uid, b64, raiz) {
    var cont = document.getElementById(uid);
    if (!cont || cont.getAttribute("data-montado")) { return; }
    cont.setAttribute("data-montado", "1");
    if (!document.getElementById("pq-estilos")) {
      var st = document.createElement("style");
      st.id = "pq-estilos";
      st.textContent = CSS;
      document.head.appendChild(st);
    }
    var datos;
    try { datos = decodificar(b64); } catch (e) { cont.textContent = "No se pudo cargar el quiz."; return; }
    datos._raiz = raiz || "";
    datos._aciertos = 0;
    datos._resueltas = 0;
    var modo = datos.modo || "quiz";
    cont.appendChild(el("div", "pq-titulo", (modo === "diagnostico" ? "🩺 " : "📝 ") + (datos.titulo || "Quiz")));
    if (modo === "quiz") {
      cont.appendChild(el("div", "pq-nota", "Responde y pulsa <i>Comprobar</i>. Tras dos intentos fallidos puedes ver la respuesta."));
    } else {
      cont.appendChild(el("div", "pq-nota", "Responde todo sin consultar (está bien dejar en blanco lo que no sepas) y pulsa <i>Calificar</i> al final."));
    }
    var entradas = datos.preguntas.map(function (p, i) {
      var e = construirPregunta(datos, p, i, uid, modo);
      cont.appendChild(e.caja);
      return e;
    });
    if (modo === "quiz") {
      var marcador = el("div", "pq-marcador");
      datos._actualizar = function () {
        marcador.innerHTML = "Resueltas: " + datos._resueltas + " de " + entradas.length +
          " · Correctas al primer intento: " + datos._aciertos;
      };
      datos._actualizar();
      cont.appendChild(marcador);
    } else {
      var b = el("button", "pq-boton", "Calificar");
      var zona = el("div", "pq-fb pq-info");
      b.addEventListener("click", function () { calificarDiagnostico(datos, entradas, zona); });
      cont.appendChild(b);
      cont.appendChild(zona);
    }
    tipografiar(cont);
  }

  window.PQuiz = { montar: montar, evaluar: evaluar };
})();
