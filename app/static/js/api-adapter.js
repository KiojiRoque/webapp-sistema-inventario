// 🔹 api-adapter.js
console.log("🧩 api-adapter.js cargado");

const API = {
    bienes: "/api/bienes",
    movimientos: "/api/movimientos",
    usuariosRegister: "/api/usuarios/register",
    usuariosToken: "/api/usuarios/token",
    juzgados: "/api/juzgados"
};

// Helper: safe querySelector
function $(sel) { return document.querySelector(sel); }
function $all(sel) { return Array.from(document.querySelectorAll(sel)); }

async function fetchGET(url) {
    try {
        const res = await fetch(url);
        if (!res.ok) throw new Error(`Error GET ${url} (${res.status})`);
        return await res.json();
    } catch (err) {
        console.error(err);
        return null;
    }
}

async function fetchPOST(url, data) {
    try {
        const res = await fetch(url, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        if (!res.ok) throw new Error(`Error POST ${url} (${res.status})`);
        return await res.json();
    } catch (err) {
        console.error(err);
        return null;
    }
}

async function fetchPUT(url, data) {
    try {
        const res = await fetch(url, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        if (!res.ok) throw new Error(`Error PUT ${url} (${res.status})`);
        return await res.json();
    } catch (err) {
        console.error(err);
        return null;
    }
}

async function fetchDELETE(url) {
    try {
        const res = await fetch(url, { method: 'DELETE' });
        if (!res.ok) throw new Error(`Error DELETE ${url} (${res.status})`);
        return await res.json();
    } catch (err) {
        console.error(err);
        return null;
    }
}

window.API = API;
window.$ = $;
window.$all = $all;
window.fetchGET = fetchGET;
window.fetchPOST = fetchPOST;
window.fetchPUT = fetchPUT;
window.fetchDELETE = fetchDELETE;
