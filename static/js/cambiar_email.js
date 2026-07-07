function validarEmail(idInput, idError) {
    var email = document.getElementById(idInput).value.trim();
    var error = "";

    if (email === "") {
        error = "Debe ingresar un correo.";
    } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
        error = "El correo no es válido.";
    }

    document.getElementById(idError).innerHTML = error;
    document.getElementById(idError).style.color = "red";

    return error === "";
}

function validarFormularioEmail(evento) {
    evento.preventDefault();

    if (!validarEmail("Email", "errorEmail")) {
        return;
    }

    var email = document.getElementById("Email").value.trim();
    var mensaje = document.getElementById("errorEmail");

    // Petición AJAX con XMLHttpRequest
    var xhr = new XMLHttpRequest();
    xhr.open("POST", "/api/perfil/email", true);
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
            mensaje.innerText = "Tu correo fue actualizado correctamente.";
            document.querySelector("form").reset();
            return;
        }

        mensaje.style.color = "red";
        mensaje.innerText = data.msg || "No se pudo actualizar el correo.";
    };

    xhr.onerror = function () {
        mensaje.style.color = "red";
        mensaje.innerText = "No se pudo conectar con el servidor.";
    };

    xhr.send(JSON.stringify({ email: email }));
}

function prepararMensajesDeError() {
    if (!document.getElementById("errorEmail")) {
        var span = document.createElement("span");
        span.id = "errorEmail";
        document.getElementById("Email").after(span);
    }
}

document.addEventListener("DOMContentLoaded", function () {
    prepararMensajesDeError();
    var formulario = document.querySelector("form");
    formulario.addEventListener("submit", validarFormularioEmail);
});
