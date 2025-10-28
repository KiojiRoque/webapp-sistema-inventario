// 🔹 reportes.js
console.log("🧩 reportes.js cargado");

// Generación de CSV simple
function descargarCSV(bienes, titulo) {
    let csv = 'Código,Descripción,Categoría,Estado,Ubicación,Responsable\n';
    bienes.forEach(b => {
        const fila = [
            b.codigo,
            `"${b.descripcion}"`,
            b.categoria,
            b.estado,
            b.ubicacion,
            `"${b.responsable}"`
        ].join(',');
        csv += fila + '\n';
    });

    const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `${titulo.replace(/[^a-zA-Z0-9]/g, '_')}_${new Date().toISOString().split('T')[0]}.csv`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);

    alert(`✅ Archivo CSV descargado. Total de bienes: ${bienes.length}`);
}

async function generarReporte(tipo) {
    const bienes = await fetchGET(API.bienes);
    if (!bienes || bienes.length === 0) {
        alert("❌ No hay datos para generar el reporte");
        return;
    }

    if (tipo === 'csv') {
        descargarCSV(bienes, 'Reporte');
    }
}

window.generarReporte = generarReporte;
