function validarTelefono(idInput, idError) {
    var telefono = document.getElementById(idInput).value.trim();
    var error = "";

    if (telefono === "") {
        error = "Debe ingresar un número de teléfono.";
    } else if (!/^\d{8,15}$/.test(telefono)) {
        error = "El teléfono debe tener solo números y entre 8 y 15 dígitos.";
    }

    var spanError = document.getElementById(idError);
    spanError.innerHTML = error;
    spanError.style.color = "red";

    return error === "";
}

async function validarFormularioTelefono(evento) {
    evento.preventDefault();

    if (!validarTelefono("Telefono", "errorTelefono")) {
        return;
    }

    var telefono = document.getElementById("Telefono").value.trim();
    var mensaje = document.getElementById("errorTelefono");

    try {
        const resp = await fetch("/api/perfil/telefono", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ telefono })
        });

        const data = await resp.json().catch(() => ({}));

        if (resp.ok && data.ok) {
            mensaje.style.color = "green";
            mensaje.innerText = "Tu número de teléfono fue actualizado correctamente.";
            document.querySelector("form").reset();
            return;
        }

        mensaje.style.color = "red";
        mensaje.innerText = data.msg || "No se pudo actualizar.";
    } catch (e) {
        mensaje.style.color = "red";
        mensaje.innerText = "No se pudo conectar con el servidor.";
    }
}

function prepararMensajesDeError() {
    if (!document.getElementById("errorTelefono")) {
        var span = document.createElement("span");
        span.id = "errorTelefono";
        document.getElementById("Telefono").after(span);
    }
}

document.addEventListener("DOMContentLoaded", function () {
    prepararMensajesDeError();
    var formulario = document.querySelector("form");
    formulario.addEventListener("submit", validarFormularioTelefono);
});
