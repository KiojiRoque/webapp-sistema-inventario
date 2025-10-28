console.log("🔐 bien.js cargado");

document.addEventListener("DOMContentLoaded", async () => {
  // Verifica si el usuario ya está logueado

  if (document.getElementById("registroBien") && typeof loadEstado === "function") {
    console.log("🧩 Inicializando crear usuario: cargando bien...");
    await loadEstado();
  }

// Esto solo se ejecutará si existe el formulario del registro de bien
  const formRegistro = document.getElementById("formRegistroBien");
  if (!formRegistro) return;

  console.log("🧱 Registro de bien cargado, inicializando...");

  // Verifica que loadJuzgados esté disponible (desde juzgado.js)
  if (typeof loadJuzgados === "function") {
    loadJuzgados("ubicacionBien"); // 👈 id del select en registro-bien.html
  } else {
    console.warn("⚠️ loadJuzgados() no está disponible todavía");
  }

});

//Registrar Bien
document.addEventListener("click", (e) => {
    if (e.target && e.target.id === "btnRegistrarBien") {
        e.preventDefault();
        registrarBien();
    }
});

async function registrarBien() {
    try {
        const form = document.getElementById('formRegistroBien');
        if (!form) {
            alert('Formulario de bien no encontrado');
            return;
        }

        // Obtiene los datos del formulario (usa "name" en los inputs)
        const data = Object.fromEntries(new FormData(form).entries());
        console.log('Registrando bien:', data);

        const res = await fetch("/api/bien/registro", {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data),
        });

        if (res.ok) {
            alert('✅ Bien registrado correctamente');
            form.reset();
        } else {
            const err = await res.json().catch(() => null);
            alert('⚠️ Error al registrar bien: ' + JSON.stringify(err));
            console.error('Error al registrar bien:', err);
        }
    } catch (err) {
        console.error(err);
        alert('❌ Error al registrar bien: ' + err.message);
    }
}

