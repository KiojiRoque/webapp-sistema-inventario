// 🔹 NUEVA FUNCIÓN: Cargar opciones del select de estado
async function loadEstado() {
    const selectEstado = document.getElementById("estado");
    console.log("Cargando estado para el select...", selectEstado);
    if (!selectEstado) return;

    try {
        const response = await fetch('api/estado');
        console.log("Cargando estado para el select...", response);
        if (!response.ok) throw new Error("Error al obtener los estado");

        const estado = await response.json();
        console.log("Estados obtenidos:", estado);
        selectEstado.innerHTML = '<option value="">Seleccionar estado</option>';

        estado.forEach(e => {
            const option = document.createElement("option");
            option.value = e.id;
            option.textContent = e.nombre;
            selectEstado.appendChild(option);
        });

    } catch (error) {
        console.error("Error cargando estado:", error);
    }
}

window.loadEstado = loadEstado;
