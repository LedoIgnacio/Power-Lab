function validarContra() {
    var pass1 = document.getElementById("Clave1").value;
    var pass2 = document.getElementById("Clave2").value;
    var error = "";

    if (pass1 === "" || pass2 === "") {
        error = "Debe completar ambos campos.";
    } else if (pass1 !== pass2) {
        error = "Las contraseñas no coinciden.";
    } else if (pass1.length > 15) {
        error = "La contraseña puede tener como máximo 15 caracteres.";
    }

    var span = document.getElementById("errorMail");
    span.innerText = error;
    span.style.color = "red";

    return error === "";
}

function validarFormulario(evento) {
    evento.preventDefault();

    if (!validarContra()) {
        return;
    }

    var pass = document.getElementById("Clave1").value;
    var pass2 = document.getElementById("Clave2").value;
    var span = document.getElementById("errorMail");

    // Petición AJAX con XMLHttpRequest
    var xhr = new XMLHttpRequest();
    xhr.open("POST", "/api/perfil/contrasena", true);
    xhr.setRequestHeader("Content-Type", "application/json");

    xhr.onload = function () {
        var data = {};
        try {
            data = JSON.parse(xhr.responseText);
        } catch (e) {
            data = {};
        }

        if (xhr.status >= 200 && xhr.status < 300 && data.ok) {
            span.style.color = "green";
            span.innerText = "Tu contraseña fue actualizada correctamente.";
            document.querySelector("form").reset();
            return;
        }

        span.style.color = "red";
        span.innerText = data.msg || "No se pudo actualizar la contraseña.";
    };

    xhr.onerror = function () {
        span.style.color = "red";
        span.innerText = "No se pudo conectar con el servidor.";
    };

    xhr.send(JSON.stringify({ pass: pass, pass2: pass2 }));
}

function prepararMensajesDeError() {
    if (!document.getElementById("errorMail")) {
        var span = document.createElement("span");
        span.id = "errorMail";
        span.style.display = "block";
        span.style.marginTop = "5px";
        document.getElementById("Clave2").after(span);
    }
}

document.addEventListener("DOMContentLoaded", function () {
    prepararMensajesDeError();
    var formulario = document.getElementById("formCambiarContrasena");
    formulario.addEventListener("submit", validarFormulario);
});
