function actualizarCarrito(url, datos) {
  // Petición AJAX con XMLHttpRequest
  var xhr = new XMLHttpRequest();
  xhr.open("POST", url, true);
  xhr.setRequestHeader("Content-Type", "application/json");

  xhr.onload = function () {
    var data = {};
    try {
      data = JSON.parse(xhr.responseText);
    } catch (e) {
      data = {};
    }

    if (xhr.status >= 200 && xhr.status < 300 && data.ok) {
      renderCart(data.items, data.total, data.count);
      return;
    }

    if (data.redirect) {
      window.location.href = data.redirect;
      return;
    }

    alert(data.msg || "No se pudo actualizar el carrito.");
  };

  xhr.onerror = function () {
    alert("No se pudo conectar con el servidor.");
  };

  xhr.send(JSON.stringify(datos));
}

function renderCart(items, total, count) {
  const lista = document.getElementById("listaProductos");
  const totalEl = document.getElementById("cartTotal");
  const countEl = document.getElementById("cartCount");

  totalEl.textContent = total || 0;
  countEl.textContent = count || 0;

  if (!items || items.length === 0) {
    lista.innerHTML = `<p style="color:white; padding: 20px;">Tu carrito está vacío.</p>`;
    return;
  }

  lista.innerHTML = items.map(it => `
    <div class="Item-carrito" data-key="${it.key}">
      <img src="${it.imagen}" alt="${it.nombre}">
      <div class="Info">
        <h3>${it.nombre}</h3>
        <p>Sabor: ${it.sabor}</p>
        <p>Precio: $${it.precio}</p>

        <div class="Cantidad-control">
          <button class="btn-cantidad" data-action="dec">-</button>
          <input type="number" value="${it.cantidad}" min="1" class="input-cantidad">
          <button class="btn-cantidad" data-action="inc">+</button>
        </div>
      </div>

      <button class="Eliminar" data-action="remove">
        <i class="fa-solid fa-trash-can"></i>
      </button>
    </div>
  `).join("");
}

document.addEventListener("click", function (e) {
  var btn = e.target.closest("[data-action]");
  if (!btn) return;

  var item = btn.closest(".Item-carrito");
  if (!item) return;

  var key = item.getAttribute("data-key");
  var action = btn.getAttribute("data-action");

  if (action === "inc" || action === "dec") {
    actualizarCarrito("/api/cart/update", { key: key, action: action });
  }

  if (action === "remove") {
    actualizarCarrito("/api/cart/remove", { key: key });
  }
});

document.addEventListener("change", function (e) {
  var input = e.target.closest(".input-cantidad");
  if (!input) return;

  var item = input.closest(".Item-carrito");
  var key = item.getAttribute("data-key");

  var qty = parseInt(input.value || "1", 10);
  if (isNaN(qty) || qty < 1) qty = 1;

  actualizarCarrito("/api/cart/update", { key: key, action: "set", qty: qty });
});