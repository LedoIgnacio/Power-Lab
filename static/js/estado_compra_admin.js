// static/js/admin/estado_compra_admin.js

function toggleDetalle(id) {
  const tr = document.getElementById("det-" + id);
  if (!tr) return;
  tr.style.display = (tr.style.display === "none" ? "table-row" : "none");
}

function hideDetalle(id) {
  const tr = document.getElementById("det-" + id);
  if (!tr) return;
  tr.style.display = "none";
}

function actualizarEstadoPedido(pedidoId, estado) {
  var msg = document.getElementById("msg-" + pedidoId);
  if (msg) msg.textContent = " ...";

  // Petición AJAX con XMLHttpRequest
  var xhr = new XMLHttpRequest();
  xhr.open("POST", "/api/admin/pedido/estado", true);
  xhr.setRequestHeader("Content-Type", "application/json");

  xhr.onload = function () {
    var j = { ok: false, msg: "Respuesta inválida" };
    try {
      j = JSON.parse(xhr.responseText);
    } catch (e) {
      j = { ok: false, msg: "Respuesta inválida" };
    }

    if (msg) {
      msg.textContent = j.ok ? " ✅" : (" ❌ " + (j.msg || "Error"));
    }
  };

  xhr.onerror = function () {
    if (msg) msg.textContent = " ❌ Error de red";
  };

  xhr.send(JSON.stringify({ pedido_id: Number(pedidoId), estado: estado }));
}

document.addEventListener("DOMContentLoaded", () => {
  // Buscar / filtrar
  const buscar = document.getElementById("buscar");
  if (buscar) {
    buscar.addEventListener("input", (e) => {
      const q = (e.target.value || "").trim().toLowerCase();
      const rows = document.querySelectorAll(".row-pedido");

      rows.forEach((r) => {
        const id = "#" + (r.dataset.id || "");
        const nombre = (r.dataset.nombre || "");
        const ok = (q === "") || id.includes(q) || nombre.includes(q);

        r.style.display = ok ? "" : "none";
        if (!ok) hideDetalle(r.dataset.id);
      });
    });
  }

  // Cambiar estado
  document.querySelectorAll(".select-estado").forEach((sel) => {
    sel.addEventListener("change", () => {
      const pedidoId = sel.dataset.pedido;
      const estado = sel.value;
      actualizarEstadoPedido(pedidoId, estado);
    });
  });

  // Ver detalle (delegación simple)
  document.querySelectorAll('button[data-toggle]').forEach((btn) => {
    btn.addEventListener("click", () => {
      const id = btn.getAttribute("data-toggle");
      toggleDetalle(id);
    });
  });
});