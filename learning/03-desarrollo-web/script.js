// ==========================================
// LECCIÓN 07: FUNDAMENTOS DE JAVASCRIPT
// ==========================================

const nombreProyecto = "AI Community Lab";
let pulsaciones = 0;

const tecnologias = ["HTML", "CSS", "JavaScript"];

function mostrarMensaje() {
    pulsaciones++;

    const resultado = document.getElementById("resultado-javascript");

    if (resultado) {
        resultado.textContent =
            "Has pulsado el botón " + pulsaciones + " veces.";
    }
}

const listaTecnologias = document.getElementById("lista-tecnologias");

if (listaTecnologias) {
    for (const tecnologia of tecnologias) {
        const elemento = document.createElement("li");
        elemento.textContent = tecnologia;
        listaTecnologias.appendChild(elemento);
    }
}

const botonJavaScript = document.getElementById("boton-javascript");

if (botonJavaScript) {
    botonJavaScript.addEventListener("click", mostrarMensaje);
}

// ==========================================
// LECCIONES 08, 09 Y 10
// PANEL DE PROYECTOS
// ==========================================

// Datos iniciales
let projects = [
    {
        id: 1,
        title: "AI Community Lab",
        description: "Comunidad para aprender programación e inteligencia artificial."
    }
];

const projectForm = document.getElementById("project-form");
const projectTitle = document.getElementById("project-title");
const projectDescription = document.getElementById("project-description");
const projectSearch = document.getElementById("project-search");
const projectList = document.getElementById("project-list");
const projectStatus = document.getElementById("project-status");
const apiButton = document.getElementById("api-button");

// Mostrar proyectos
function renderProjects() {
    if (!projectList) return;

    const search = projectSearch.value.trim().toLowerCase();

    const filteredProjects = projects.filter(project => {
        return (
            project.title.toLowerCase().includes(search) ||
            project.description.toLowerCase().includes(search)
        );
    });

    projectList.replaceChildren();

    if (filteredProjects.length === 0) {
        const emptyMessage = document.createElement("li");
        emptyMessage.textContent = "No se encontraron proyectos.";
        projectList.appendChild(emptyMessage);
        return;
    }

    for (const project of filteredProjects) {
        const item = document.createElement("li");
        item.className = "project-card";

        const title = document.createElement("h3");
        title.textContent = project.title;

        const description = document.createElement("p");
        description.textContent = project.description;

        const removeButton = document.createElement("button");
        removeButton.type = "button";
        removeButton.textContent = "Eliminar";
        removeButton.dataset.projectId = String(project.id);
        removeButton.className = "remove-project";

        item.append(title, description, removeButton);
        projectList.appendChild(item);
    }
}

// Lección 08: evento submit
if (projectForm) {
    projectForm.addEventListener("submit", function(event) {
        event.preventDefault();

        const title = projectTitle.value.trim();
        const description = projectDescription.value.trim();

        if (!title || !description) {
            projectStatus.textContent = "Completa los dos campos.";
            return;
        }

        projects.push({
            id: Date.now(),
            title: title,
            description: description
        });

        projectForm.reset();
        renderProjects();
        projectStatus.textContent = "Proyecto añadido correctamente.";
    });
}

// Lección 08: evento input
if (projectSearch) {
    projectSearch.addEventListener("input", function() {
        renderProjects();
        projectStatus.textContent = "Búsqueda actualizada.";
    });
}

// Lección 08: evento click para eliminar
if (projectList) {
    projectList.addEventListener("click", function(event) {
        const button = event.target.closest(".remove-project");

        if (!button) return;

        const projectId = Number(button.dataset.projectId);

        projects = projects.filter(project => project.id !== projectId);

        renderProjects();
        projectStatus.textContent = "Proyecto eliminado.";
    });
}

// Lección 09: solicitar información a una API
async function loadApiProject() {
    apiButton.disabled = true;
    projectStatus.textContent = "Consultando la API...";

    try {
        const response = await fetch(
            "https://jsonplaceholder.typicode.com/posts/1"
        );

        if (!response.ok) {
            throw new Error("La API respondió con un error.");
        }

        const data = await response.json();

        projects.push({
            id: Date.now(),
            title: "Ejemplo API: " + data.title,
            description: data.body
        });

        renderProjects();
        projectStatus.textContent = "Ejemplo cargado correctamente desde la API.";
    } catch (error) {
        projectStatus.textContent =
            "No se pudo conectar con la API. Comprueba tu conexión e inténtalo de nuevo.";

        console.error("Error al consultar la API:", error);
    } finally {
        apiButton.disabled = false;
    }
}

if (apiButton) {
    apiButton.addEventListener("click", loadApiProject);
}

// Mostrar los datos iniciales
renderProjects();
