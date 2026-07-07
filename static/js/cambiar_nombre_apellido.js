function validarNombreApellido(idInput, idError) {
    var texto = document.getElementById(idInput).value.trim();
    var error = "";

    if (texto === "") {
        error = "Este campo es obligatorio.";
    } else if (texto.charAt(0) !== texto.charAt(0).toUpperCase()) {
        error = "Debe comenzar con mayúscula.";
    }
    var span = document.getElementById(idError);
    span.innerHTML = error;
    span.style.color = "red";

    return error === "";
}

function validarFormularioNombreApellido(evento) {
    evento.preventDefault();

    var valido = true;
    if (!validarNombreApellido("Nombre", "errorNombre")) valido = false;
    if (!validarNombreApellido("Apellido", "errorApellido")) valido = false;

    if (!valido) {
        return;
    }

    var nombre = document.getElementById("Nombre").value.trim();
    var apellido = document.getElementById("Apellido").value.trim();
    var mensaje = document.getElementById("errorApellido");

    // Petición AJAX con XMLHttpRequest
    var xhr = new XMLHttpRequest();
    xhr.open("POST", "/api/perfil/nombre", true);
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
            mensaje.innerText = "Tu nombre y apellido fueron actualizados correctamente.";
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

    xhr.send(JSON.stringify({ nombre: nombre, apellido: apellido }));
}

function prepararMensajesDeError() {
    if (!document.getElementById("errorNombre")) {
        var span = document.createElement("span");
        span.id = "errorNombre";
        document.getElementById("Nombre").after(span);
    }
    if (!document.getElementById("errorApellido")) {
        var span2 = document.createElement("span");
        span2.id = "errorApellido";
        document.getElementById("Apellido").after(span2);
    }
}

document.addEventListener("DOMContentLoaded", function () {
    prepararMensajesDeError();
    var formulario = document.querySelector("form");
    formulario.addEventListener("submit", validarFormularioNombreApellido);
});
