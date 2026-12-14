function sumar(key) {
  actualizarCarrito("/api/cart/update", { key: key, action: "inc" });
}

function restar(key) {
  actualizarCarrito("/api/cart/update", { key: key, action: "dec" });
}

function eliminar(key) {
  actualizarCarrito("/api/cart/remove", { key: key });
}

function cambiarCantidad(key, valor) {
  var qty = parseInt(valor, 10);
  if (isNaN(qty) || qty < 1) {
    qty = 1;
  }

  actualizarCarrito("/api/cart/update", { key: key, action: "set", qty: qty });
}

function actualizarCarrito(url, datos) {
  // Petición AJAX con XMLHttpRequest
  var xhr = new XMLHttpRequest();
  xhr.open("POST", url, true);
  xhr.setRequestHeader("Content-Type", "application/json");

  xhr.onload = function () {
    var data = JSON.parse(xhr.responseText);

    if (xhr.status == 200 && data.ok) {
      renderCart(data.items, data.total, data.count);
      return;
    }

    if (data.redirect) {
      window.location.href = data.redirect;
      return;
    }

    alert(data.msg);
  };

  xhr.onerror = function () {
    alert("No se pudo conectar con el servidor.");
  };

  xhr.send(JSON.stringify(datos));
}

function renderCart(items, total, count) {
  var lista = document.getElementById("listaProductos");
  var totalEl = document.getElementById("cartTotal");
  var countEl = document.getElementById("cartCount");

  totalEl.textContent = total;
  countEl.textContent = count;

  if (items.length == 0) {
    lista.innerHTML = '<p style="color:white; padding: 20px;">Tu carrito está vacío.</p>';
    return;
  }

  var html = "";

  for (var i = 0; i < items.length; i++) {
    var it = items[i];

    html += '<div class="Item-carrito">';
    html += '<img src="' + it.imagen + '" alt="' + it.nombre + '">';
    html += '<div class="Info">';
    html += '<h3>' + it.nombre + '</h3>';
    html += '<p>Sabor: ' + it.sabor + '</p>';
    html += '<p>Precio: $' + it.precio + '</p>';
    html += '<div class="Cantidad-control">';
    html += '<button class="btn-cantidad" onclick="restar(\'' + it.key + '\')">-</button>';
    html += '<input type="number" value="' + it.cantidad + '" min="1" class="input-cantidad" onchange="cambiarCantidad(\'' + it.key + '\', this.value)">';
    html += '<button class="btn-cantidad" onclick="sumar(\'' + it.key + '\')">+</button>';
    html += '</div>';
    html += '</div>';
    html += '<button class="Eliminar" onclick="eliminar(\'' + it.key + '\')">';
    html += '<i class="fa-solid fa-trash-can"></i>';
    html += '</button>';
    html += '</div>';

  }

  lista.innerHTML = html;
}
