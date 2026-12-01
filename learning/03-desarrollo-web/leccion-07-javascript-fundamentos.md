# Lección 07: JavaScript desde cero

## Objetivo

Aprender los fundamentos de JavaScript y añadir interactividad a una página web.

## 1. ¿Qué es JavaScript?

JavaScript es un lenguaje de programación que permite añadir comportamiento e interactividad a las páginas web.

HTML crea la estructura, CSS controla el diseño y JavaScript añade funcionalidades.

## 2. Variables

Las variables almacenan información.

- let: permite cambiar el valor.
- const: declara una constante cuyo valor no se puede reasignar.

Ejemplo:

    let nombre = "AI Community Lab";
    const version = 1;

## 3. Tipos de datos

JavaScript dispone de diferentes tipos de datos:

- String: texto.
- Number: números.
- Boolean: verdadero o falso.
- Array: colección ordenada de valores.
- Object: conjunto de propiedades y valores.

Ejemplo:

    let proyecto = "AI Community Lab";
    let usuarios = 10;
    let activo = true;

## 4. Operadores

Los operadores permiten realizar operaciones.

Aritméticos:
- + suma.
- - resta.
- * multiplicación.
- / división.

Comparación:
- === igualdad estricta.
- !== desigualdad estricta.
- > mayor que.
- < menor que.

Lógicos:
- && significa AND.
- || significa OR.
- ! significa NOT.

## 5. Condicionales

Permiten ejecutar código dependiendo de una condición.

Ejemplo:

    let edad = 18;

    if (edad >= 18) {
        console.log("Mayor de edad");
    } else {
        console.log("Menor de edad");
    }

## 6. Bucles

Los bucles permiten repetir instrucciones.

Ejemplo con for:

    for (let i = 1; i <= 5; i++) {
        console.log(i);
    }

## 7. Funciones

Una función agrupa instrucciones que podemos ejecutar cuando las necesitamos.

Ejemplo:

    function saludar(nombre) {
        return "Hola, " + nombre;
    }

    console.log(saludar("Comunidad"));

## 8. Interacción con HTML

JavaScript puede localizar elementos HTML y modificarlos.

Ejemplo:

    const titulo = document.getElementById("titulo");
    titulo.textContent = "Nuevo título";

También podemos reaccionar a eventos, como pulsar un botón.

## 9. Resumen

JavaScript permite almacenar datos, realizar operaciones, tomar decisiones, repetir instrucciones y controlar elementos HTML.
