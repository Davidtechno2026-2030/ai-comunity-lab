# Lección 09: APIs y comunicación con servicios

## Objetivo

Aprender cómo una página web puede solicitar y recibir información de otros servicios.

## 1. ¿Qué es una API?

Una API permite que diferentes aplicaciones se comuniquen e intercambien información.

Por ejemplo, una página puede solicitar datos de un servicio externo.

## 2. JSON

JSON es un formato habitual para intercambiar datos.

Ejemplo:

    {
        "nombre": "AI Community Lab",
        "version": "1.0"
    }

## 3. Fetch

La función fetch permite realizar solicitudes HTTP.

Ejemplo:

    fetch("https://jsonplaceholder.typicode.com/posts/1")
        .then(respuesta => respuesta.json())
        .then(datos => console.log(datos))
        .catch(error => console.error(error));

## 4. Async y await

También podemos utilizar async y await para trabajar con solicitudes.

    async function cargarDatos() {
        const respuesta = await fetch(
            "https://jsonplaceholder.typicode.com/posts/1"
        );

        if (!respuesta.ok) {
            throw new Error("Error en la solicitud");
        }

        const datos = await respuesta.json();
        console.log(datos);
    }

## 5. Tratamiento de errores

Una solicitud puede fallar por diferentes motivos:

- Falta de conexión.
- Servicio no disponible.
- Respuesta HTTP incorrecta.
- Problemas al interpretar los datos.

Podemos utilizar try y catch para controlar estos errores.

## 6. API de pruebas

En esta lección utilizaremos JSONPlaceholder, un servicio público de pruebas.

No requiere cuenta ni clave API. Sus datos son de ejemplo.

## 7. Seguridad básica

- No publiques claves API privadas en JavaScript del navegador.
- No introduzcas contraseñas en ejemplos públicos.
- Comprueba las respuestas antes de utilizar sus datos.

## 8. Resumen

Las APIs permiten conectar una página web con otros servicios y obtener información mediante solicitudes HTTP.
