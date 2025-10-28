console.log("🔐 auth.js cargado");

document.addEventListener("DOMContentLoaded", async () => {
  // Verifica si el usuario ya está logueado
  const usuario = localStorage.getItem("usuario");
  if (usuario) {
    cargarPagina("dashboard/main");
  }

  if (document.getElementById("registroUsuarioForm") && typeof loadJuzgados === "function") {
    console.log("🧩 Inicializando crear usuario: cargando juzgados...");
    await loadJuzgados();
  }
});

// 🔹 LOGIN
document.addEventListener("submit", async (e) => {
  if (e.target.id === "form-usuario") {
    e.preventDefault();

    const username = document.getElementById("username").value.trim();
    const password = document.getElementById("password").value.trim();
    const loginError = document.getElementById("loginError");

    if (!username || !password) {
      alert("Por favor ingrese usuario y contraseña");
      return;
    }

    try {
      const res = await fetch("/api/usuarios/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ username, password }),
      });

      if (res.ok) {
        const data = await res.json();
        console.log("✅ Inicio de sesión exitoso:", data);

        if (data.access_token) {
          localStorage.setItem("token", data.access_token);
        }

        localStorage.setItem("usuario", JSON.stringify(data));
        loginError.classList.add("hidden");
        cargarPagina("dashboard/main");
      } else {
        const err = await res.json().catch(() => ({}));
        loginError.classList.remove("hidden");
        loginError.textContent = err.detail || "Usuario o contraseña incorrectos";
      }
    } catch (error) {
      console.error("Error de conexión:", error);
      alert("⚠️ No se pudo conectar al servidor: " + error.message);
    }
  }
});

// 🔹 REGISTRO DE USUARIO (desde el login)
document.addEventListener("click", async (e) => {
  if (e.target.id === "btnRegistrarUsuario") {
    e.preventDefault();
    try {
      const form = document.getElementById("registroUsuarioForm");
      if (!form) {
        alert("No se encontró el formulario de registro");
        return;
      }

      const data = Object.fromEntries(new FormData(form).entries());
      console.log("🧩 Registrando usuario:", data);

      const res = await fetch("/api/usuarios/register", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data),
      });

      if (res.ok) {
        alert("✅ Usuario registrado correctamente");
        form.reset();
        cargarPagina("auth/login"); // vuelve al login después de registrar
      } else {
        const err = await res.json().catch(() => null);
        alert("⚠️ Error al registrar usuario: " + (err?.detail || "Desconocido"));
      }
    } catch (err) {
      console.error(err);
      alert("❌ Error al registrar usuario: " + err.message);
    }
  }
});

function togglePasswordVisibility() {
  const passwordInput = document.getElementById("password");
  const eyeIcon = document.getElementById("eyeIcon");
  const eyeOffIcon = document.getElementById("eyeOffIcon");

  if (passwordInput.type === "password") {
    passwordInput.type = "text";
    eyeIcon.classList.add("hidden");
    eyeOffIcon.classList.remove("hidden");
  } else {
    passwordInput.type = "password";
    eyeIcon.classList.remove("hidden");
    eyeOffIcon.classList.add("hidden");
  }
}

function cerrarSesion() {
  localStorage.removeItem("usuario");
  localStorage.removeItem("token");
  cargarPagina("auth/login");
}

function crearUsuario() {
  cargarPagina("auth/crear-usuario");
}
