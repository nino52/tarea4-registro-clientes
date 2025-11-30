// ==============================
// app.js - Manejo de clientes con localStorage
// ==============================

// Si intenta entrar al panel sin login → redirigir
if (location.pathname.endsWith("index.html") || location.pathname === "/") {
  if (localStorage.getItem("logged") !== "true") {
    location.href = "login.html";
  }
}

// Clave del "pseudo" backend en localStorage
const clientsKey = "clients_db_v1";

// ==============================
// Helpers para localStorage
// ==============================
function loadClients() {
  const raw = localStorage.getItem(clientsKey);
  return raw ? JSON.parse(raw) : [];
}

function saveClients(list) {
  localStorage.setItem(clientsKey, JSON.stringify(list));
}

function nextId() {
  const clients = loadClients();
  return clients.length ? Math.max(...clients.map(c => c.id)) + 1 : 1;
}

// ==============================
// Render de tabla
// ==============================
function renderTable() {
  const tbody = document.getElementById("clients-tbody");
  tbody.innerHTML = "";

  const clients = loadClients();

  clients.forEach(c => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td>${c.id}</td>
      <td>${c.name}</td>
      <td>${c.email}</td>
      <td>${c.phone}</td>
      <td>
        <button class="edit-btn" data-id="${c.id}">Editar</button>
        <button class="del-btn" data-id="${c.id}">Eliminar</button>
      </td>
    `;
    tbody.appendChild(tr);
  });
}

// ==============================
// EVENTOS PRINCIPALES
// ==============================
document.addEventListener("DOMContentLoaded", () => {
  renderTable();

  // ---- Nuevo Cliente ----
  document.getElementById("btn-new").addEventListener("click", () => {
    openModal();
  });

  // ---- Acciones en la tabla ----
  document.getElementById("clients-tbody").addEventListener("click", e => {
    // Eliminar
    if (e.target.classList.contains("del-btn")) {
      const id = Number(e.target.dataset.id);
      if (confirm("Eliminar cliente?")) {
        const list = loadClients().filter(c => c.id !== id);
        saveClients(list);
        renderTable();
      }
    }

    // Editar
    if (e.target.classList.contains("edit-btn")) {
      const id = Number(e.target.dataset.id);
      const client = loadClients().find(c => c.id === id);
      openModal(client);
    }
  });

  // ---- Guardar Cliente ----
  document.getElementById("client-form").addEventListener("submit", e => {
    e.preventDefault();

    const idField = document.getElementById("client-id").value;
    const clientData = {
      id: idField ? Number(idField) : nextId(),
      name: document.getElementById("name").value.trim(),
      email: document.getElementById("email").value.trim(),
      phone: document.getElementById("phone").value.trim(),
      address: document.getElementById("address").value.trim(),
      date: document.getElementById("date").value
    };

    let clients = loadClients();

    if (idField) {
      // Editar
      clients = clients.map(c => (c.id === clientData.id ? clientData : c));
    } else {
      // Crear
      clients.push(clientData);
    }

    saveClients(clients);
    closeModal();
    renderTable();
  });

  // ---- Cancelar Modal ----
  document.getElementById("cancel-btn").addEventListener("click", () => {
    closeModal();
  });

  // ---- Logout ----
  document.getElementById("btn-logout")?.addEventListener("click", () => {
    localStorage.removeItem("logged");
    location.href = "login.html";
  });

  // ---- Búsqueda ----
  document.getElementById("search").addEventListener("input", e => {
    const q = e.target.value.toLowerCase();
    const rows = document.querySelectorAll("#clients-tbody tr");

    rows.forEach(tr => {
      const text = tr.innerText.toLowerCase();
      tr.style.display = text.includes(q) ? "" : "none";
    });
  });
});

// ==============================
// MODAL
// ==============================
function openModal(client = null) {
  const modal = document.getElementById("modal");
  modal.classList.remove("hidden");

  if (client) {
    document.getElementById("modal-title").innerText = "Editar Cliente";
    document.getElementById("client-id").value = client.id;
    document.getElementById("name").value = client.name;
    document.getElementById("email").value = client.email;
    document.getElementById("phone").value = client.phone;
    document.getElementById("address").value = client.address;
    document.getElementById("date").value = client.date;
  } else {
    document.getElementById("modal-title").innerText = "Nuevo Cliente";
    document.getElementById("client-form").reset();
    document.getElementById("client-id").value = "";
  }
}

function closeModal() {
  document.getElementById("modal").classList.add("hidden");
}
