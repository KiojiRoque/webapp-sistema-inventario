console.log("🧩 usuario.js cargado");

//Registrar Usuario
document.addEventListener("click", (e) => {
    if (e.target && e.target.id === "btnRegistrarUsuario") {
        e.preventDefault();
        registrarUsuario();
    }
});

async function registrarUsuario() {
    try {
        const form = document.getElementById('registroUsuarioForm');
        if (!form) {
            alert('Formulario de usuario no encontrado');
            return;
        }

        // Obtiene los datos del formulario (usa "name" en los inputs)
        const data = Object.fromEntries(new FormData(form).entries());
        console.log('Registrando usuario:', data);

        const res = await fetch(API.usuariosRegister, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data),
        });

        if (res.ok) {
            alert('✅ Usuario registrado correctamente');
            form.reset();
        } else {
            const err = await res.json().catch(() => null);
            alert('⚠️ Error al registrar usuario: ' + JSON.stringify(err));
            console.error('Error al registrar usuario:', err);
        }
    } catch (err) {
        console.error(err);
        alert('❌ Error al registrar usuario: ' + err.message);
    }
}
