// Filtro por ciudad sin recargar. Sin JS, el formulario GET hace lo mismo en el servidor.
(function () {
  var form = document.getElementById("finder");
  var select = document.getElementById("ciudad");
  if (!form || !select) return;

  var sections = Array.prototype.slice.call(document.querySelectorAll(".city"));
  var countN = document.getElementById("count-n");
  var countLabel = document.getElementById("count-label");

  function apply(slug) {
    var total = 0;
    sections.forEach(function (s) {
      var show = !slug || s.getAttribute("data-city") === slug;
      s.hidden = !show;
      if (show) total += s.querySelectorAll(".store").length;
    });
    countN.textContent = total;
    countLabel.textContent = total === 1 ? "tienda" : "tiendas";
  }

  select.addEventListener("change", function () {
    apply(select.value);
    var url = new URL(window.location.href);
    if (select.value) url.searchParams.set("ciudad", select.value);
    else url.searchParams.delete("ciudad");
    window.history.replaceState(null, "", url);
  });
  form.addEventListener("submit", function (e) { e.preventDefault(); });
})();
