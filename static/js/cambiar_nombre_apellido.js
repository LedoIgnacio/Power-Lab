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

async function validarFormularioNombreApellido(evento) {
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

    try {
        const resp = await fetch("/api/perfil/nombre", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ nombre, apellido })
        });

        const data = await resp.json().catch(() => ({}));

        if (resp.ok && data.ok) {
            mensaje.style.color = "green";
            mensaje.innerText = "Tu nombre y apellido fueron actualizados correctamente.";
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
