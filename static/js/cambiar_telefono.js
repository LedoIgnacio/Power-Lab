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

function validarFormularioTelefono(evento) {
    evento.preventDefault();

    if (!validarTelefono("Telefono", "errorTelefono")) {
        return;
    }

    var telefono = document.getElementById("Telefono").value.trim();
    var mensaje = document.getElementById("errorTelefono");

    // Petición AJAX con XMLHttpRequest
    var xhr = new XMLHttpRequest();
    xhr.open("POST", "/api/perfil/telefono", true);
    xhr.setRequestHeader("Content-Type", "application/json");

    xhr.onload = function () {
        var data = {};
        try {
            data = JSON.parse(xhr.responseText);
        } catch (e) {
            data = {};
        }

        if (xhr.status >= 200 && xhr.status < 300 && data.ok) {
            mensaje.style.color = "green";
            mensaje.innerText = "Tu número de teléfono fue actualizado correctamente.";
            document.querySelector("form").reset();
            return;
        }

        mensaje.style.color = "red";
        mensaje.innerText = data.msg || "No se pudo actualizar.";
    };

    xhr.onerror = function () {
        mensaje.style.color = "red";
        mensaje.innerText = "No se pudo conectar con el servidor.";
    };

    xhr.send(JSON.stringify({ telefono: telefono }));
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
