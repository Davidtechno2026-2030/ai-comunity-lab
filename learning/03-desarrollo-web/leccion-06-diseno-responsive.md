# Lección 06: Diseño responsive

## Objetivo

Aprender a adaptar una página web a móviles, tablets y ordenadores.

## 1. ¿Qué es el diseño responsive?

Es una técnica de desarrollo web que permite que una página se adapte automáticamente al tamaño de la pantalla.

## 2. Meta viewport

Esta etiqueta permite que el navegador adapte la página al ancho del dispositivo.

    <meta name="viewport" content="width=device-width, initial-scale=1.0">

## 3. Unidades flexibles

CSS permite utilizar diferentes unidades:

- px: píxeles.
- %: porcentaje del espacio disponible.
- vw: porcentaje del ancho de la pantalla.
- vh: porcentaje de la altura de la pantalla.
- rem: unidad relativa al tamaño de fuente raíz.

## 4. Imágenes adaptables

Podemos evitar que una imagen sobresalga de su contenedor:

    img {
        max-width: 100%;
        height: auto;
    }

## 5. Media queries

Las media queries permiten aplicar estilos según el tamaño de pantalla.

Ejemplo:

    @media (max-width: 600px) {
        body {
            padding: 15px;
        }
    }

## 6. Puntos de adaptación

Podemos establecer diferentes diseños:

- Móviles: hasta 600 px.
- Tablets: entre 601 y 900 px.
- Ordenadores: más de 900 px.

Son referencias orientativas, no tamaños obligatorios.

## 7. Diseño mobile-first

Consiste en comenzar diseñando para pantallas pequeñas y añadir mejoras para pantallas mayores.

## 8. Resumen

El diseño responsive mejora la accesibilidad y la experiencia de navegación en diferentes dispositivos.
