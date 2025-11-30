# 🧪 Proyecto de Pruebas Automatizadas – Registro de Clientes

Este proyecto corresponde a la **Tarea 4 – Pruebas Automatizadas**, donde se construyó una aplicación web para gestionar clientes y se automatizaron varios escenarios usando **Selenium + Pytest**.

## 📁 Contenido del proyecto

- `login.html` – Pantalla de inicio de sesión.
- `index.html` – Panel principal de clientes.
- `styles.css` – Estilos de la aplicación.
- `app.js` – Lógica de CRUD con localStorage.
- Carpeta `tests/` – Pruebas automatizadas con Selenium.
- Carpeta `screenshots/` – Capturas de pantalla de los escenarios.
- `report.html` – Reporte HTML generado por pytest.

## 🧪 Escenarios automatizados

1. Login correcto.
2. Login incorrecto (muestra mensaje de error).
3. Crear cliente.
4. Editar cliente.
5. Eliminar cliente.
6. Buscar cliente.
7. Flujo completo: login → crear → editar → eliminar → buscar.

## ▶️ Ejecución de pruebas

1. Crear entorno virtual (opcional):
   ```bash
   python -m venv venv
   venv\Scripts\activate
