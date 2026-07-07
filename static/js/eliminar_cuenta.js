function validarFormularioEliminar(evento) {
    evento.preventDefault();

    var span = document.getElementById("errorEliminar");

    if (!confirm("¿Seguro que querés eliminar tu cuenta? Esta acción no se puede deshacer.")) {
        return;
    }

    // Petición AJAX con XMLHttpRequest
    var xhr = new XMLHttpRequest();
    xhr.open("POST", "/api/perfil/eliminar", true);
    xhr.setRequestHeader("Content-Type", "application/json");

    xhr.onload = function () {
        var data = {};
        try {
            data = JSON.parse(xhr.responseText);
        } catch (e) {
            data = {};
        }

        if (xhr.status >= 200 && xhr.status < 300 && data.ok) {
            window.location.href = data.redirect || "/";
            return;
        }

        span.style.color = "red";
        span.innerText = data.msg || "No se pudo eliminar la cuenta.";
    };

    xhr.onerror = function () {
        span.style.color = "red";
        span.innerText = "No se pudo conectar con el servidor.";
    };

    xhr.send(JSON.stringify({}));
}

document.addEventListener("DOMContentLoaded", function () {
    var formulario = document.getElementById("formEliminarCuenta");
    formulario.addEventListener("submit", validarFormularioEliminar);
});
