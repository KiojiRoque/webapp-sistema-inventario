// Carga dinámica de páginas 
async function cargarPagina(ruta) {
  console.log(`Cargando página: /static/pages/${ruta}.html`);
  const contenedor = document.getElementById("app");
  if (!contenedor) return console.error("❌ No se encontró #mainApp");

  try {
    // 🚀 Agregamos versión aleatoria para evitar el caché
    const url = `/static/pages/${ruta}.html?v=${Date.now()}`;
    const res = await fetch(url, { cache: "no-store" }); // 👈 importante
    if (!res.ok) throw new Error(`No se pudo cargar la vista: ${ruta}`);
    contenedor.innerHTML = await res.text();

    // ✅ Si cargamos el dashboard, inyectamos su script manualmente
    if (ruta === "dashboard/main") {
      await cargarScript("/static/js/dashboard.js");
      // Esperamos a que esté listo y cargamos el panel principal
      setTimeout(() => {
        if (typeof cargarSubPagina === "function") {
          cargarSubPagina("panel");
        } else {
          console.warn("⚠️ dashboard.js no se cargó correctamente");
        }
      }, 100);
      
    }

    if (ruta === "auth/crear-usuario" || ruta === "dasboard/main") {
      console.log("🧩 Detectado crear-usuario.html, cargando dependencias...");
      await cargarScript("/static/js/juzgado.js"); // 🔹 Fuerza a cargar juzgado.js

      // Espera a que se registre en window
      let intentos = 0;
      while (typeof window.loadJuzgados !== "function" && intentos < 10) {
        await new Promise(r => setTimeout(r, 100));
        intentos++;
      }

      if (typeof window.loadJuzgados === "function") {
        console.log("✅ loadJuzgados() disponible, ejecutando...");
        await window.loadJuzgados();
      } else {
        console.error("❌ No se pudo cargar loadJuzgados después de reintentos");
      }
      return;
    }
    
  } catch (err) {
    console.error(err);
    contenedor.innerHTML = `<p class="text-center text-red-600 mt-10">Error al cargar ${nombre}</p>`;
  }
}

// 🔧 Función auxiliar: carga un script dinámicamente
async function cargarScript(src) {
  return new Promise((resolve, reject) => {
    const script = document.createElement("script");
    script.src = src;
    script.onload = resolve;
    script.onerror = reject;
    document.body.appendChild(script);
  });
}

// User menu
function toggleUserMenu() {
  const dropdown = document.getElementById('userDropdown');
  dropdown.classList.toggle('hidden');
}

// Inicialización 
// 🚀 Inicio de la app
document.addEventListener("DOMContentLoaded", async () => {
  const usuario = localStorage.getItem("usuario");
  if (usuario) {
    await cargarPagina("dashboard/main");
  } else {
    cargarPagina("auth/login");
  }
});

 