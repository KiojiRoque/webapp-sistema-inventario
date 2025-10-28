// 🔹 inventario.js
console.log("🧩 inventario.js cargado");

async function cargarInventario() {
    const tbody = document.getElementById("tabla-inventario");
    if (!tbody) return console.warn("No se encontró #tabla-inventario");

    const bienes = await fetchGET(API.bienes);
    if (!bienes) return;

    tbody.innerHTML = "";
    bienes.forEach(b => {
        const tr = document.createElement("tr");
        tr.innerHTML = `
            <td class="border px-2 py-1">${b.codigo || ''}</td>
            <td class="border px-2 py-1">${b.descripcion || ''}</td>
            <td class="border px-2 py-1">${b.categoria || ''}</td>
            <td class="border px-2 py-1">${b.estado || ''}</td>
            <td class="border px-2 py-1">${b.ubicacion || ''}</td>
            <td class="border px-2 py-1">${b.responsable || ''}</td>
        `;
        tbody.appendChild(tr);
    });
}

window.cargarInventario = cargarInventario;

// Inicialización al cargar la vista
document.addEventListener("DOMContentLoaded", () => {
    if (document.getElementById("tabla-inventario")) {
        cargarInventario();
    }
});
