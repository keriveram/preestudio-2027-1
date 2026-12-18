// Botones del menú lateral (☰) y del índice de la página.
//
// Con sphinx-book-theme 1.3 + pydata-sphinx-theme 0.17, los dos temas conectan
// su manejador solo al PRIMER botón .primary-toggle / .secondary-toggle de la
// página, que es el de la barra superior de pydata (oculta en este libro).
// El botón visible, el de la cabecera del artículo, se quedaba sin manejador y
// no hacía nada, ni en computador ni en el celular.
//
// Arreglo: un clic en cualquier otro botón con esa clase se reenvía al primero,
// así se usa la lógica de los temas tal cual: en pantallas anchas (>= 992 px)
// oculta o muestra el menú lateral; en angostas (celular, también en vista de
// computador) lo abre como panel encima de la página.
(function () {
  function conectar(selector) {
    var botones = document.querySelectorAll(selector);
    if (botones.length < 2) return;
    var primero = botones[0];
    for (var i = 1; i < botones.length; i++) {
      botones[i].addEventListener("click", function (ev) {
        ev.preventDefault();
        ev.stopPropagation();
        this.blur();
        primero.click();
      });
    }
  }
  function iniciar() {
    conectar(".primary-toggle");
    conectar(".secondary-toggle");
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", iniciar);
  } else {
    iniciar();
  }
})();
