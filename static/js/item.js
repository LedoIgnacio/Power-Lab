function postJSON(url, data, callback) {
  // Petición AJAX con XMLHttpRequest
  var xhr = new XMLHttpRequest();
  xhr.open("POST", url, true);
  xhr.setRequestHeader("Content-Type", "application/json");

  xhr.onload = function () {
    var json = {};
    try {
      json = JSON.parse(xhr.responseText);
    } catch (e) {
      json = {};
    }

    if (xhr.status >= 200 && xhr.status < 300) {
      callback(null, json);
    } else {
      if (json && json.redirect) window.location.href = json.redirect;
      callback(json.msg || "Error", json);
    }
  };

  xhr.onerror = function () {
    callback("No se pudo conectar con el servidor.", {});
  };

  xhr.send(JSON.stringify(data || {}));
}

function refreshCartCount() {
  var xhr = new XMLHttpRequest();
  xhr.open("GET", "/api/cart/get", true);

  xhr.onload = function () {
    var json = {};
    try {
      json = JSON.parse(xhr.responseText);
    } catch (e) {
      json = {};
    }

    if (xhr.status >= 200 && xhr.status < 300 && json.ok) {
      var countEl = document.getElementById("cartCount");
      if (countEl) countEl.textContent = json.count || 0;
    }
  };

  xhr.send();
}

document.addEventListener("DOMContentLoaded", function () {
  refreshCartCount();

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

    postJSON("/api/cart/add", { id_producto: id_producto, sabor: sabor }, function (errMsg, data) {
      if (errMsg) {
        alert(errMsg);
        return;
      }

      var countEl = document.getElementById("cartCount");
      if (countEl) countEl.textContent = data.count || 0;

      // opcional: te lo mando al carrito directo
      window.location.href = "/carrito";
    });
  });
});