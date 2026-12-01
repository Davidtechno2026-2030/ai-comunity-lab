
# Lección 2: Textos, enlaces, imágenes y listas

## Objetivo

Aprender a organizar textos, crear enlaces, insertar imágenes y utilizar diferentes tipos de listas en HTML.

## 1. Encabezados

HTML permite crear seis niveles de encabezados:

    <h1>Título principal</h1>
    <h2>Subtítulo</h2>
    <h3>Sección</h3>

Se utilizan desde h1 hasta h6, según su nivel de importancia.

## 2. Formato de texto

Podemos destacar partes del contenido:

    <strong>Texto importante</strong>
    <em>Texto enfatizado</em>
    <mark>Texto resaltado</mark>

## 3. Enlaces

La etiqueta a permite enlazar otras páginas:

    <a href="https://github.com">
        Visitar GitHub
    </a>

El atributo href indica la dirección de destino.

Para abrir un enlace en otra pestaña:

    <a href="https://github.com" target="_blank" rel="noopener noreferrer">
        Abrir GitHub
    </a>

## 4. Imágenes

La etiqueta img permite insertar imágenes:

    <img src="imagen.jpg" alt="Descripción de la imagen">

Atributos principales:

- src: indica la ubicación de la imagen.
- alt: proporciona una descripción alternativa.
- width: establece la anchura.
- height: establece la altura.

La etiqueta img no necesita cierre.

## 5. Listas

### Listas desordenadas

Utilizan ul y li:

    <ul>
        <li>Python</li>
        <li>HTML</li>
        <li>CSS</li>
    </ul>

### Listas ordenadas

Utilizan ol y li:

    <ol>
        <li>Aprender HTML</li>
        <li>Aprender CSS</li>
        <li>Aprender JavaScript</li>
    </ol>

## 6. Otros elementos útiles

- br: introduce un salto de línea.
- hr: representa una separación temática.
- p: crea párrafos.

## 7. Resumen

HTML permite organizar información mediante encabezados, textos, enlaces, imágenes y listas.

Estos elementos ayudan a construir páginas web claras y bien estructuradas.
