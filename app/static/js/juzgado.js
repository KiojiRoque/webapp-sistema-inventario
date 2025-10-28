// 🔹 NUEVA FUNCIÓN: Cargar opciones del select de juzgados
async function loadJuzgados(selectId = "ubicacionUsuario") {
  const select = document.getElementById(selectId);
  if (!select) return console.warn(`⚠️ No se encontró el select con id ${selectId}`);

  try {
    const response = await fetch('api/juzgados');
    if (!response.ok) throw new Error("Error al obtener los juzgados");

    const juzgados = await response.json();
    select.innerHTML = '<option value="">Seleccionar juzgado</option>';

    juzgados.forEach(j => {
      const option = document.createElement("option");
      option.value = j.id;
      option.textContent = j.nombre;
      select.appendChild(option);
    });
  } catch (error) {
    console.error("Error cargando juzgados:", error);
  }
}

window.loadJuzgados = loadJuzgados;