# Sistema de gestión de un restaurante

Aplicación web en Django para gestionar **meseros, platos, comensales y pedidos**.
Primera práctica calificada – Módulo II – Especialización en Python (UNMSM).

**Estudiante:** Takeshi Matsuo Gargate

## Modelos
- **Mesero:** nombre, nacionalidad, edad
- **Plato:** nombre, precio (8 dígitos, 2 decimales)
- **Comensal:** nombre, apellido, DNI (único)
- **Pedido:** fecha, comensal (FK), mesero (FK), plato (FK)

## Instalación
1. Crear y activar un entorno virtual (fuera de la carpeta del proyecto).
2. Instalar dependencias: `python -m pip install -r requirements.txt`
3. Crear en PostgreSQL la base de datos `bd_restaurant_app_tmg`.
4. Crear un archivo `.env` en la raíz con las variables:
   `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT` (el `.env` no se sube a GitHub).
5. Aplicar migraciones: `python manage.py migrate`
6. (Opcional) Cargar datos de ejemplo: `python manage.py loaddata datos_iniciales`
7. Crear superusuario: `python manage.py createsuperuser`
8. Ejecutar: `python manage.py runserver`

## Rutas
- `/platos/` – listado de platos (Bootstrap 5)
- `/admin/` – Django Admin
