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

async function validarFormularioEmail(evento) {
    evento.preventDefault();

    if (!validarEmail("Email", "errorEmail")) {
        return;
    }

    var email = document.getElementById("Email").value.trim();
    var mensaje = document.getElementById("errorEmail");

    try {
        const resp = await fetch("/api/perfil/email", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ email })
        });

        const data = await resp.json().catch(() => ({}));

        if (resp.ok && data.ok) {
            mensaje.style.color = "green";
            mensaje.innerText = "Tu correo fue actualizado correctamente.";
            document.querySelector("form").reset();
            return;
        }

        mensaje.style.color = "red";
        mensaje.innerText = data.msg || "No se pudo actualizar el correo.";
    } catch (e) {
        mensaje.style.color = "red";
        mensaje.innerText = "No se pudo conectar con el servidor.";
    }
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
