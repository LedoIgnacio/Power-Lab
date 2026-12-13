function agregarAlCarrito(id_producto, sabor) {
  // Petición AJAX con XMLHttpRequest
  var xhr = new XMLHttpRequest();
  xhr.open("POST", "/api/cart/add", true);
  xhr.setRequestHeader("Content-Type", "application/json");

  xhr.onload = function () {
    var data = {};
    try {
      data = JSON.parse(xhr.responseText);
    } catch (e) {
      data = {};
    }

    if (xhr.status >= 200 && xhr.status < 300 && data.ok) {
      window.location.href = "/carrito";
      return;
    }

    if (data.redirect) {
      window.location.href = data.redirect;
      return;
    }

    alert(data.msg || "No se pudo agregar al carrito.");
  };

  xhr.onerror = function () {
    alert("No se pudo conectar con el servidor.");
  };

  xhr.send(JSON.stringify({ id_producto: id_producto, sabor: sabor }));
}

document.addEventListener("DOMContentLoaded", function () {
  var btn = document.getElementById("btnAddCart");
  var sel = document.getElementById("Sabores");
  var err = document.getElementById("error-sabor");

  if (!btn) return;

  btn.addEventListener("click", function () {
    var id_producto = parseInt(btn.getAttribute("data-id") || "0", 10);
    var sabor = (sel && sel.value) ? sel.value.trim() : "";

    if (!sabor) {
      if (err) err.textContent = "Elegí un sabor.";
      return;
    }
    if (err) err.textContent = "";

    agregarAlCarrito(id_producto, sabor);
  });
});
