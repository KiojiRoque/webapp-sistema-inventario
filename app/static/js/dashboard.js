// app/static/js/dashboard.js
async function cargarSubPagina(nombre) {
  console.log("Cargando sección:", nombre);
  const contenedor = document.getElementById("contenidoDashboard");
  if (!contenedor) {
    console.warn("⚠️ No se encontró el contenedor #contenidoDashboard");
    return;
  }

  try {
    const res = await fetch(`/static/pages/dashboard/${nombre}.html`);
    console.log("Respuesta de fetch:", res);
    if (!res.ok) throw new Error(`No se pudo cargar la vista: ${nombre}`);
    contenedor.innerHTML = await res.text();

      await cargarScript("/static/js/estado.js"); // 🔹 Fuerza a cargar estado.js

      await cargarScript("/static/js/categoria.js"); // 🔹 Fuerza a cargar categoria.js

      // Espera a que se registre en window
      let intentos = 0;
      while (typeof window.loadEstado !== "function" && intentos < 10) {
        await new Promise(r => setTimeout(r, 100));
        intentos++;
      }

      if (typeof window.loadEstado === "function") {
        console.log("✅ loadEstado() disponible, ejecutando...");
        await window.loadEstado();
      } else {
        console.error("❌ No se pudo cargar loadEstado después de reintentos");
      }
      
      while (typeof window.loadCategoria !== "function" && intentos < 10) {
        await new Promise(r => setTimeout(r, 100));
        intentos++;
      }

      if (typeof window.loadCategoria === "function") {
        console.log("✅ loadCategoria() disponible, ejecutando...");
        await window.loadCategoria();
      } else {
        console.error("❌ No se pudo cargar loadCategoria después de reintentos");
      }

      if (nombre === "registro-bien") {
      console.log("🧱 Detectado registro-bien.html, cargando dependencias...");
      await cargarScript("/static/js/juzgado.js");
      await cargarScript("/static/js/bien.js");

      // Esperar a que loadJuzgados se registre
      let intentos = 0;
      while (typeof window.loadJuzgados !== "function" && intentos < 10) {
        await new Promise(r => setTimeout(r, 100));
        intentos++;
      }

      if (typeof window.loadJuzgados === "function") {
        console.log("✅ Ejecutando loadJuzgados para registro-bien...");
        await window.loadJuzgados("ubicacionBien"); // 👈 id del select en esa página
      } else {
        console.error("⚠️ loadJuzgados no disponible para registro-bien");
      }

    }

  } catch (err) {
    console.error("Error cargando sección:", err);
    contenedor.innerHTML = `<p class="text-center text-red-600 mt-10">Error al cargar la sección ${nombre}</p>`;
  }
}
