# Lección 03: Formularios y botones HTML

## Objetivo

Aprender a crear formularios para recoger información de los visitantes de una página web.

## 1. ¿Qué es un formulario?

Un formulario permite introducir y enviar información desde una página web.

Se utiliza, por ejemplo, para:

- Registrarse en una comunidad.
- Enviar un mensaje.
- Introducir un nombre o correo electrónico.

La etiqueta principal es form.

## 2. Etiqueta form

Define el inicio y el final de un formulario.

    <form>
        <!-- Campos del formulario -->
    </form>

## 3. Etiqueta label

Permite identificar un campo del formulario.

    <label for="nombre">Nombre:</label>

El atributo for relaciona la etiqueta con el campo que tiene el mismo id.

## 4. Etiqueta input

Permite introducir datos.

Ejemplos:

    <input type="text" id="nombre" name="nombre">

    <input type="email" id="correo" name="correo">

    <input type="password" id="clave" name="clave">

Tipos importantes:

- text: texto normal.
- email: dirección de correo electrónico.
- password: campo de contraseña.
- number: valores numéricos.
- checkbox: casilla de selección.

## 5. Atributos importantes

- id: identifica un elemento.
- name: identifica el dato que se enviará.
- placeholder: muestra un texto de ayuda.
- required: indica que el campo es obligatorio.
- value: establece un valor inicial.

Ejemplo:

    <input type="text" name="nombre" placeholder="Escribe tu nombre" required>

## 6. Etiqueta textarea

Permite escribir textos más largos.

    <textarea name="mensaje" rows="4" placeholder="Escribe tu mensaje"></textarea>

## 7. Etiqueta button

Crea un botón interactivo.

    <button type="submit">Enviar</button>

Tipos principales:

- submit: envía el formulario.
- button: botón normal.
- reset: restablece los campos.

## 8. Ejemplo completo

    <form>
        <label for="nombre">Nombre:</label>
        <input type="text" id="nombre" name="nombre" required>

        <label for="correo">Correo:</label>
        <input type="email" id="correo" name="correo" required>

        <label for="mensaje">Mensaje:</label>
        <textarea id="mensaje" name="mensaje"></textarea>

        <button type="submit">Enviar</button>
    </form>

Este ejemplo crea un formulario, pero todavía no almacena ni envía los datos a un servidor.

## 9. Resumen

En esta lección hemos aprendido:

- Crear formularios con form.
- Identificar campos con label.
- Introducir información con input.
- Escribir mensajes con textarea.
- Crear botones con button.
- Utilizar atributos para configurar los campos.
