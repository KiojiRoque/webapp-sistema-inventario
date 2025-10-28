// 🔹 movimientos.js
console.log("🧩 movimientos.js cargado");

async function cargarMovimientos() {
    const tbody = document.getElementById("tabla-movimientos");
    if (!tbody) return console.warn("No se encontró #tabla-movimientos");

    const movimientos = await fetchGET(API.movimientos);
    if (!movimientos) return;

    tbody.innerHTML = "";
    movimientos.forEach(m => {
        const tr = document.createElement("tr");
        tr.innerHTML = `
            <td class="border px-2 py-1">${m.bienCodigo || ''}</td>
            <td class="border px-2 py-1">${m.tipo || ''}</td>
            <td class="border px-2 py-1">${m.fecha || ''}</td>
            <td class="border px-2 py-1">${m.responsable || ''}</td>
            <td class="border px-2 py-1">${m.ubicacion || ''}</td>
        `;
        tbody.appendChild(tr);
    });
}

async function registrarMovimiento(formId) {
    const form = document.getElementById(formId);
    if (!form) return console.warn("Formulario de movimiento no encontrado");

    const data = Object.fromEntries(new FormData(form).entries());
    if (data.bien_id) data.bien_id = parseInt(data.bien_id);

    const res = await fetchPOST(API.movimientos, data);
    if (res) {
        alert("✅ Movimiento registrado");
        form.reset();
        cargarMovimientos();
    } else {
        alert("❌ Error al registrar movimiento");
    }
}

window.cargarMovimientos = cargarMovimientos;
window.registrarMovimiento = registrarMovimiento;

// Inicialización
document.addEventListener("DOMContentLoaded", () => {
    if (document.getElementById("tabla-movimientos")) {
        cargarMovimientos();
    }
});
