// 🔹 NUEVA FUNCIÓN: Cargar opciones del select de categoria
async function loadCategoria() {
    const selectCategoria = document.getElementById("categoria");
    console.log("Cargando categoria para el select...", selectCategoria);
    if (!selectCategoria) return;

    try {
        const response = await fetch('api/categoria');
        console.log("Cargando categoria para el select...", response);
        if (!response.ok) throw new Error("Error al obtener las categorias");

        const categoria = await response.json();
        console.log("Estados obtenidos:", categoria);
        selectCategoria.innerHTML = '<option value="">Seleccionar categoria</option>';

        categoria.forEach(c => {
            const option = document.createElement("option");
            option.value = c.id;
            option.textContent = c.nombre;
            selectCategoria.appendChild(option);
        });

    } catch (error) {
        console.error("Error cargando categoria:", error);
    }
}

window.loadCategoria = loadCategoria;
