# Lección 08: JavaScript, eventos e interacciones

## Objetivo

Aprender a detectar acciones del usuario y responder mediante JavaScript.

## 1. ¿Qué es un evento?

Un evento es una acción que sucede en una página web.

Ejemplos:
- click: pulsar un elemento.
- input: escribir en un campo.
- submit: enviar un formulario.
- change: cambiar un valor.

## 2. addEventListener

Permite escuchar eventos y ejecutar una función cuando suceden.

    boton.addEventListener("click", function () {
        console.log("Botón pulsado");
    });

## 3. Eventos de formularios

Podemos detectar cuándo se envía un formulario.

    formulario.addEventListener("submit", function(evento) {
        evento.preventDefault();
        console.log("Formulario enviado");
    });

preventDefault evita el comportamiento predeterminado del formulario.

## 4. Leer información de los campos

Podemos obtener el contenido de un campo mediante value.

    const nombre = document.getElementById("nombre").value;

## 5. Modificar elementos

JavaScript puede cambiar el contenido de una página.

    elemento.textContent = "Nuevo contenido";

También puede crear elementos con document.createElement().

## 6. Resumen

Los eventos permiten que una página reaccione a las acciones del usuario.
