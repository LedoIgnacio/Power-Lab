# Power.Lab

E-commerce de suplementos deportivos desarrollado como proyecto para la materia Programación Web y Movil de la UCA. Es una tienda funcional hecha con Flask y MySQL: catálogo con filtros, carrito, checkout con historial de compras y un panel de administración para gestionar productos y pedidos.

## Funcionalidades

- Registro e inicio de sesión de usuarios (formulario tradicional y también vía AJAX con respuestas JSON).
- Perfil de usuario editable: nombre y apellido, email, teléfono y contraseña. También permite eliminar la cuenta (solo si no tiene compras registradas).
- Catálogo de productos con filtros combinables por categoría, marca y sabor. Los productos con varios sabores se agrupan para no repetirse en la grilla.
- Página de detalle de cada producto con selección de sabor.
- Carrito de compras guardado en la sesión, manejado por una API AJAX (agregar, cambiar cantidades, quitar items y vaciar) sin recargar la página.
- Checkout que convierte el carrito en un pedido con su detalle, y sección "Mis compras" con el historial del usuario.
- Panel de administración con login propio: alta de productos y listado completo de pedidos con buscador y cambio de estado (no pagado, en proceso, en envío, entregado).

## Tecnologías

- Python 3 con Flask (templates con Jinja2)
- MySQL (mysql-connector-python)
- HTML, CSS y JavaScript puro (fetch / XMLHttpRequest para el AJAX)

## Arquitectura

El proyecto sigue una separación en capas estilo MVC:

```
PL/
├── run.py            # Crea la app Flask, configura y levanta el servidor
├── route.py          # Define las rutas y delega cada petición al controller
├── controller.py     # Lógica de la aplicación: valida, decide y arma las respuestas
├── model.py          # Acceso a datos del dominio (usuarios, productos, pedidos)
├── _mysql_db.py      # Capa de conexión a MySQL (select, insert, update, delete)
├── db/
│   ├── estructura_base_datos.sql   # Crea la base y las tablas
│   └── carga_base_datos.sql        # Datos de prueba
├── static/           # CSS, JavaScript e imágenes
├── templates/        # Vistas HTML (Jinja2)
└── tests/            # Scripts de prueba de los modelos y del carrito
```

Cada petición hace el recorrido `route.py` → `controller.py` → `model.py` → `_mysql_db.py`, y la respuesta vuelve como un template renderizado, una redirección o un JSON.

## Cómo levantarlo en local

1. Clonar el repositorio:

   ```bash
   git clone <url-del-repo>
   cd PL
   ```

2. Instalar las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

3. Levantar MySQL (por ejemplo con XAMPP, iniciando el módulo MySQL).

4. Importar los scripts de la carpeta `db/` en este orden (desde phpMyAdmin o por consola): primero `estructura_base_datos.sql` (crea la base `powerlab` con sus tablas) y después `carga_base_datos.sql` (carga los datos de prueba).

5. Si tu MySQL tiene otro usuario o contraseña, ajustar el diccionario `BASE` que está al final de `_mysql_db.py`. Por defecto usa `localhost`, usuario `root` y contraseña vacía.

6. Ejecutar la aplicación:

   ```bash
   python run.py
   ```

   Queda disponible en `http://localhost:5000`.

## Usuarios de prueba

| Rol     | Email                  | Contraseña |
|---------|------------------------|------------|
| Usuario | ignacio.ledo@demo.com  | 1234       |
| Admin   | alejo.pisani@demo.com  | 4321       |

El panel de administración tiene su propio login en `http://localhost:5000/admin/login`.

## Posibles mejoras

- Las contraseñas de los usuarios de prueba se guardan en texto plano para simplificar la corrección. Una mejora natural sería hashearlas (por ejemplo con `werkzeug.security`).
- La `SECRET_KEY` y los datos de conexión a la base están escritos en el código; podrían moverse a variables de entorno.
- El acceso a datos ya usa consultas parametrizadas en toda la capa de base de datos, lo que protege contra inyección SQL.
