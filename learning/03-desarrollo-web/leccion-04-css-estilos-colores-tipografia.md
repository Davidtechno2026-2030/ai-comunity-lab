# Lección 04: CSS, estilos, colores y tipografía

## Objetivo

Aprender a diseñar páginas web utilizando CSS (Cascading Style Sheets).

## 1. ¿Qué es CSS?

CSS es un lenguaje que permite controlar la apariencia visual de una página HTML.

Con CSS podemos modificar:

- Colores.
- Fondos.
- Tamaños de texto.
- Tipografías.
- Márgenes.
- Bordes.

HTML define la estructura y CSS controla la presentación.

## 2. ¿Cómo se utiliza CSS?

Podemos escribir CSS dentro de una etiqueta style en el documento HTML.

Ejemplo:

    <style>
        h1 {
            color: blue;
        }
    </style>

Este código cambia el color de los títulos h1.

## 3. Selectores CSS

Los selectores permiten elegir los elementos HTML que queremos modificar.

Ejemplos:

    h1 {
        color: blue;
    }

    p {
        font-size: 18px;
    }

    body {
        background-color: lightgray;
    }

## 4. Propiedades de color

CSS permite cambiar el color del texto y del fondo.

Propiedades:

- color: color del texto.
- background-color: color de fondo.

Ejemplo:

    body {
        background-color: #f0f0f0;
    }

    h1 {
        color: #2563eb;
    }

Los colores también pueden escribirse mediante nombres, RGB o códigos HEX.

## 5. Tipografía

Podemos controlar la apariencia del texto.

Propiedades importantes:

- font-family: tipo de letra.
- font-size: tamaño.
- font-weight: grosor.
- text-align: alineación.

Ejemplo:

    h1 {
        font-family: Arial, sans-serif;
        font-size: 32px;
        font-weight: bold;
        text-align: center;
    }

## 6. Márgenes y espacios

CSS permite controlar las separaciones.

- margin: espacio exterior.
- padding: espacio interior.

Ejemplo:

    p {
        margin: 20px;
        padding: 10px;
    }

## 7. Bordes

La propiedad border permite añadir bordes.

Ejemplo:

    section {
        border: 1px solid gray;
    }

También podemos redondear las esquinas:

    section {
        border-radius: 10px;
    }

## 8. Comentarios CSS

Los comentarios permiten añadir explicaciones al código.

    /* Este es un comentario CSS */

El navegador no muestra los comentarios.

## 9. Resumen

En esta lección hemos aprendido:

- Qué es CSS.
- Cómo aplicar estilos.
- Cómo utilizar selectores.
- Cambiar colores y fondos.
- Modificar tipografías.
- Controlar márgenes y espacios.
- Añadir bordes y esquinas redondeadas.
