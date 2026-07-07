async function validarFormularioEliminar(evento) {
    evento.preventDefault();

    var span = document.getElementById("errorEliminar");

    if (!confirm("¿Seguro que querés eliminar tu cuenta? Esta acción no se puede deshacer.")) {
        return;
    }

    try {
        const resp = await fetch("/api/perfil/eliminar", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({})
        });

        const data = await resp.json().catch(() => ({}));

        if (resp.ok && data.ok) {
            window.location.href = data.redirect || "/";
            return;
        }

        span.style.color = "red";
        span.innerText = data.msg || "No se pudo eliminar la cuenta.";
    } catch (e) {
        span.style.color = "red";
        span.innerText = "No se pudo conectar con el servidor.";
    }
}

document.addEventListener("DOMContentLoaded", function () {
    var formulario = document.getElementById("formEliminarCuenta");
    formulario.addEventListener("submit", validarFormularioEliminar);
});
