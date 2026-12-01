# Lección 05: CSS, diseño y distribución

## Objetivo

Aprender a organizar los elementos de una página web mediante CSS.

## 1. ¿Qué es el diseño y la distribución?

CSS permite controlar dónde aparecen los elementos, cuánto espacio ocupan y cómo se relacionan entre sí.

## 2. La propiedad display

La propiedad display define cómo se comporta un elemento.

- block: ocupa el ancho disponible.
- inline: ocupa solamente el espacio necesario.
- inline-block: permite combinar características de ambos.
- flex: activa el sistema Flexbox.

Ejemplo:

    .contenedor {
        display: flex;
    }

## 3. Flexbox

Flexbox permite organizar elementos en filas o columnas.

Propiedades principales:

- display: flex;
- flex-direction: row;
- flex-direction: column;
- justify-content: center;
- align-items: center;
- gap: 20px;

Ejemplo:

    .contenedor {
        display: flex;
        justify-content: center;
        align-items: center;
        gap: 20px;
    }

## 4. Ancho y alto

- width: establece el ancho.
- height: establece la altura.
- max-width: establece el ancho máximo.
- min-height: establece la altura mínima.

Ejemplo:

    .contenedor {
        width: 100%;
        max-width: 1000px;
        margin: auto;
    }

## 5. Espaciado y distribución

- margin: espacio exterior.
- padding: espacio interior.
- gap: separación entre elementos de Flexbox o Grid.

## 6. CSS Grid

Grid permite organizar elementos en filas y columnas.

Ejemplo:

    .rejilla {
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 20px;
    }

## 7. Resumen

Con CSS podemos controlar la distribución de una página utilizando Flexbox, Grid, display, dimensiones y espaciado.
