'''### info:
    CONTROL
    Recibe las peticiones que llegan desde el 'route'.
    Resuelve cada petición: valida datos, consulta o actualiza la base de
    datos (a través de los 'model') y arma la respuesta (una página
    renderizada con 'render_template', una redirección o un JSON para AJAX).
'''

from flask import render_template, request, redirect, url_for, session, jsonify
from app.config_db import POWERLAB_DB
from app.models.usuario_model import UsuarioModel
from app.models.producto_model import ProductoModel
from app.models.pedido_model import PedidoModel


# CONSTANTES: valores válidos para categoría y sabor de un producto
# (coinciden con los ENUM de la tabla 'producto' en la base de datos)
CATEGORIAS_OK = {"proteina", "creatina", "preentreno", "recetas", "recuperacion", "energia", "preparacion_peso", "descuento"}
SABORES_OK = {"chocolate", "vainilla", "cookiescream", "strawberry", "neutro", "fruitpunch", "citrus", "uva", "lemonade"}


##########################################################################
# + + I N I C I O + + CARRITO (guardado en la SESSION) + + + + + + + + + +
##########################################################################

def _get_cart():
    ''' Info:
        Obtiene el carrito de compras guardado en la sesión del usuario.
        Retorna un dict (vacío si todavía no hay carrito cargado).
    '''
    return session.get("cart", {})

def _set_cart(cart):
    ''' Info:
        Guarda el diccionario 'cart' en la sesión del usuario.
        Recibe 'cart' el diccionario del carrito actualizado.
    '''
    session["cart"] = cart
    session.modified = True

def _cart_totals(cart):
    ''' Info:
        Calcula los totales del carrito recibido.
        Recibe 'cart' un diccionario con los items del carrito.
        Retorna SIEMPRE 3 valores:
            items: lista de dicts
            total: suma de precio*cantidad
            count: suma de cantidades (contador del carrito)
    '''
    items = list(cart.values())
    total = 0
    count = 0

    for it in items:
        cant = it.get("cantidad", it.get("qty", 1))

        # normalizo para adelante
        it["cantidad"] = cant
        it.pop("qty", None)

        precio = it.get("precio", 0)
        total += (precio * cant)
        count += cant

    return items, total, count

def _img_url(img_value):
    ''' Info:
        Arma la url de la imagen de un producto.
        Recibe 'img_value' que puede ser un link completo (http...) o
        solamente el nombre de un archivo guardado en static/img/productos.
        Retorna la url lista para usar en un tag <img>.
    '''
    img = (img_value or "").strip()
    if img.startswith("http"):
        return img
    return "/static/img/productos/" + img

def _require_login_json():
    ''' Info:
        Valida que haya una sesión activa, para usar al principio de las
        rutas de API (AJAX).
        Retorna None si hay sesión (todo OK), o una respuesta JSON de
        error 401 si no hay sesión.
    '''
    if "user_id" not in session:
        return jsonify({"ok": False, "msg": "No logueado", "redirect": "/login"}), 401
    return None

def _cart_count():
    ''' Info:
        Calcula solamente el contador de items del carrito (lo usan casi
        todas las páginas para mostrar el numerito en el ícono del carrito).
        Retorna un 'int' con la cantidad total de items.
    '''
    cart = _get_cart()
    _, _, count = _cart_totals(cart)
    return count

##########################################################################
# - - F I N - - CARRITO (guardado en la SESSION) - - - - - - - - - - - - -
##########################################################################


##########################################################################
# + + I N I C I O + + PÁGINAS GENERALES + + + + + + + + + + + + + + + + +
##########################################################################

def home():
    ''' Info:
        Carga la página de inicio (home).
        Retorna la página 'public/index.html' renderizada.
    '''
    return render_template("public/index.html", count=_cart_count())

def auth_registrarse():
    ''' Info:
        Carga la página del formulario de registro.
        Retorna la página 'auth/registrarse.html' renderizada.
    '''
    return render_template("auth/registrarse.html", count=_cart_count())

def profile_perfil():
    ''' Info:
        Carga la página de perfil del usuario logueado, con sus datos
        reales traídos de la base de datos.
        Retorna la página 'profile/perfil.html' si hay sesión, o
        redirecciona al login si no la hay.
    '''
    if "user_id" not in session:
        return redirect(url_for("login_get"))
    user = UsuarioModel.obtener_por_id(POWERLAB_DB, session.get("user_id"))
    return render_template("profile/perfil.html", user=user, count=_cart_count())

##########################################################################
# - - F I N - - PÁGINAS GENERALES - - - - - - - - - - - - - - - - - - - -
##########################################################################


##########################################################################
# + + I N I C I O + + PERFIL: EDITAR DATOS DEL USUARIO + + + + + + + + + +
##########################################################################

def profile_cambiar_email_get():
    ''' Info:
        Carga la página para cambiar el email del usuario logueado.
        Retorna la página renderizada, o redirecciona al login si no hay
        sesión.
    '''
    if "user_id" not in session:
        return redirect(url_for("login_get"))
    return render_template("profile/cambiar_email.html", count=_cart_count())

def profile_cambiar_email_api():
    ''' Info:
        Recibe (por AJAX) el nuevo email y lo actualiza en la base de
        datos para el usuario logueado.
        Retorna un JSON con 'ok' True/False y un mensaje si falla.
    '''
    chk = _require_login_json()
    if chk:
        return chk

    data = request.get_json(silent=True) or {}
    email = (data.get("email") or "").strip()

    if not email:
        return jsonify({"ok": False, "msg": "Debe ingresar un correo"}), 400

    ok = UsuarioModel.actualizar_email(POWERLAB_DB, session.get("user_id"), email)
    if ok:
        return jsonify({"ok": True}), 200

    return jsonify({"ok": False, "msg": "No se pudo actualizar (correo duplicado o error de base de datos)"}), 409


def profile_cambiar_nombre_get():
    ''' Info:
        Carga la página para cambiar el nombre y apellido del usuario
        logueado.
        Retorna la página renderizada, o redirecciona al login si no hay
        sesión.
    '''
    if "user_id" not in session:
        return redirect(url_for("login_get"))
    return render_template("profile/cambiar_nombre.html", count=_cart_count())

def profile_cambiar_nombre_api():
    ''' Info:
        Recibe (por AJAX) el nuevo nombre y apellido y los actualiza en
        la base de datos para el usuario logueado.
        Retorna un JSON con 'ok' True/False y un mensaje si falla.
    '''
    chk = _require_login_json()
    if chk:
        return chk

    data = request.get_json(silent=True) or {}
    nombre = (data.get("nombre") or "").strip()
    apellido = (data.get("apellido") or "").strip()

    if not nombre or not apellido:
        return jsonify({"ok": False, "msg": "Debe ingresar nombre y apellido"}), 400

    ok = UsuarioModel.actualizar_nombre(POWERLAB_DB, session.get("user_id"), nombre, apellido)
    if ok:
        session["user_nombre"] = nombre
        return jsonify({"ok": True}), 200

    return jsonify({"ok": False, "msg": "No se pudo actualizar"}), 500


def profile_cambiar_telefono_get():
    ''' Info:
        Carga la página para cambiar el teléfono del usuario logueado.
        Retorna la página renderizada, o redirecciona al login si no hay
        sesión.
    '''
    if "user_id" not in session:
        return redirect(url_for("login_get"))
    return render_template("profile/cambiar_telefono.html", count=_cart_count())

def profile_cambiar_telefono_api():
    ''' Info:
        Recibe (por AJAX) el nuevo teléfono y lo actualiza en la base de
        datos para el usuario logueado.
        Retorna un JSON con 'ok' True/False y un mensaje si falla.
    '''
    chk = _require_login_json()
    if chk:
        return chk

    data = request.get_json(silent=True) or {}
    telefono = (data.get("telefono") or "").strip()

    if not telefono:
        return jsonify({"ok": False, "msg": "Debe ingresar un teléfono"}), 400

    ok = UsuarioModel.actualizar_telefono(POWERLAB_DB, session.get("user_id"), telefono)
    if ok:
        return jsonify({"ok": True}), 200

    return jsonify({"ok": False, "msg": "No se pudo actualizar"}), 500


def profile_cambiar_contra_get():
    ''' Info:
        Carga la página para cambiar la contraseña del usuario logueado.
        Retorna la página renderizada, o redirecciona al login si no hay
        sesión.
    '''
    if "user_id" not in session:
        return redirect(url_for("login_get"))
    return render_template("profile/cambiar_contra.html", count=_cart_count())

def profile_cambiar_contra_api():
    ''' Info:
        Recibe (por AJAX) la nueva contraseña (repetida dos veces para
        confirmar) y la actualiza en la base de datos para el usuario
        logueado.
        Retorna un JSON con 'ok' True/False y un mensaje si falla.
    '''
    chk = _require_login_json()
    if chk:
        return chk

    data = request.get_json(silent=True) or {}
    password = (data.get("pass") or "").strip()
    password2 = (data.get("pass2") or "").strip()

    if not password or not password2:
        return jsonify({"ok": False, "msg": "Debe completar ambos campos"}), 400

    if password != password2:
        return jsonify({"ok": False, "msg": "Las contraseñas no coinciden"}), 400

    if len(password) > 15:
        return jsonify({"ok": False, "msg": "La contraseña puede tener como máximo 15 caracteres"}), 400

    ok = UsuarioModel.actualizar_contra(POWERLAB_DB, session.get("user_id"), password)
    if ok:
        return jsonify({"ok": True}), 200

    return jsonify({"ok": False, "msg": "No se pudo actualizar"}), 500


def profile_eliminar_cuenta_get():
    ''' Info:
        Carga la página para eliminar la cuenta del usuario logueado.
        Retorna la página renderizada, o redirecciona al login si no hay
        sesión.
    '''
    if "user_id" not in session:
        return redirect(url_for("login_get"))
    return render_template("profile/eliminar_cuenta.html", count=_cart_count())

def profile_eliminar_cuenta_api():
    ''' Info:
        Elimina (por AJAX) la cuenta del usuario logueado, siempre que no
        tenga compras registradas.
        Retorna un JSON con 'ok' True/False y un mensaje si falla.
    '''
    chk = _require_login_json()
    if chk:
        return chk

    user_id = session.get("user_id")

    pedidos = PedidoModel.listar_pedidos_por_usuario(POWERLAB_DB, user_id) or []
    if pedidos:
        return jsonify({"ok": False, "msg": "No podés eliminar la cuenta porque tenés compras registradas."}), 409

    ok = UsuarioModel.eliminar_usuario(POWERLAB_DB, user_id)
    if ok:
        session.clear()
        return jsonify({"ok": True, "redirect": "/"}), 200

    return jsonify({"ok": False, "msg": "No se pudo eliminar la cuenta."}), 500

##########################################################################
# - - F I N - - PERFIL: EDITAR DATOS DEL USUARIO - - - - - - - - - - - - -
##########################################################################


##########################################################################
# + + I N I C I O + + CATÁLOGO + + + + + + + + + + + + + + + + + + + + + +
##########################################################################

def shop_productos():
    ''' Info:
        Carga el catálogo de productos, aplicando los filtros de
        categoría, marca y sabor que vengan por query string (GET).
        Retorna la página 'shop/productos.html' renderizada.
    '''
    categoria = (request.args.get("categoria") or "").strip().lower()
    marca = (request.args.get("marca") or "").strip().lower()
    sabor = (request.args.get("sabor") or "").strip().lower()

    if categoria in ("", "todos"):
        categoria = None
    if marca in ("", "todas"):
        marca = None
    if sabor in ("", "todas"):
        sabor = None

    productos = ProductoModel.listar_unicos(
        POWERLAB_DB,
        categoria=categoria,
        marca=marca,
        sabor=sabor
    )

    return render_template(
        "shop/productos.html",
        productos=productos,
        categoria=categoria,
        marca=marca,
        sabor=sabor,
        count=_cart_count()
    )

##########################################################################
# - - F I N - - CATÁLOGO - - - - - - - - - - - - - - - - - - - - - - - - -
##########################################################################


##########################################################################
# + + I N I C I O + + ITEM (detalle de un producto) + + + + + + + + + + +
##########################################################################

def shop_item(id_producto):
    ''' Info:
        Carga la página de detalle de un producto, con los sabores
        disponibles para elegir.
        Recibe 'id_producto' el id del producto a mostrar.
        Retorna la página 'shop/item.html' renderizada, o redirecciona al
        catálogo si el producto no existe.
    '''
    producto = ProductoModel.obtener_unico_por_id(POWERLAB_DB, id_producto)
    if not producto:
        return redirect(url_for("productos"))

    sabores_rows = ProductoModel.listar_sabores_por_id(POWERLAB_DB, id_producto)
    sabores = [row[0] for row in sabores_rows] if sabores_rows else []

    sabor_sel = (request.args.get("sabor") or "").strip()
    if sabor_sel and sabor_sel.lower() not in [s.lower() for s in sabores]:
        sabor_sel = None

    return render_template("shop/item.html", p=producto, sabores=sabores, sabor_sel=sabor_sel)

##########################################################################
# - - F I N - - ITEM (detalle de un producto) - - - - - - - - - - - - - -
##########################################################################


##########################################################################
# + + I N I C I O + + CARRITO (PÁGINAS) + + + + + + + + + + + + + + + + +
##########################################################################

def shop_carrito():
    ''' Info:
        Carga la página del carrito de compras del usuario logueado.
        Retorna la página 'shop/carrito.html' renderizada, o redirecciona
        al login si no hay sesión.
    '''
    if "user_id" not in session:
        return redirect(url_for("login_get"))

    cart = _get_cart()
    items, total, count = _cart_totals(cart)

    return render_template("shop/carrito.html", items=items, total=total, count=count)


def shop_pago():
    ''' Info:
        Carga la página de pago, con el resumen del carrito y la
        dirección guardada del usuario.
        Retorna la página 'shop/pago.html' renderizada, o redirecciona al
        login si no hay sesión.
    '''
    if "user_id" not in session:
        return redirect(url_for("login_get"))

    cart = _get_cart()
    items, total, count = _cart_totals(cart)

    user_id = session.get("user_id")
    user = UsuarioModel.obtener_por_id(POWERLAB_DB, user_id)

    # según el INSERT de la tabla: usuario(id,nombre,apellido,email,telefono,direccion,pass,tipo_usuario)
    direccion = None
    if user:
        try:
            direccion = user[5]
        except IndexError:
            direccion = None

    return render_template("shop/pago.html", items=items, total=total, count=count, direccion=direccion)


def shop_mis_compras():
    ''' Info:
        Carga la página "Mis compras" del usuario logueado, con el
        listado de sus pedidos y los items de cada uno.
        Retorna la página 'shop/mis_compras.html' renderizada, o
        redirecciona al login si no hay sesión.
    '''
    if "user_id" not in session:
        return redirect(url_for("login_get"))

    user_id = session.get("user_id")

    pedidos_rows = PedidoModel.listar_pedidos_por_usuario(POWERLAB_DB, user_id) or []

    pedidos = []
    pedido_ids = []

    for row in pedidos_rows:
        # (id, id_usuario, fecha_hora, estado, total)
        p = {
            "id": row[0],
            "usuario_id": row[1],
            "fecha": row[2],
            "estado": row[3],
            "total": row[4],
            "items": []
        }
        pedidos.append(p)
        pedido_ids.append(row[0])

    items_rows = PedidoModel.listar_items_por_pedido_ids(POWERLAB_DB, pedido_ids) or []
    pedidos_by_id = {p["id"]: p for p in pedidos}

    for it in items_rows:
        # (id_pedido, id_producto, cantidad, precio_uni, nombre, descripcion, imagen, sabor)
        pedido_id = it[0]
        if pedido_id in pedidos_by_id:
            pedidos_by_id[pedido_id]["items"].append({
                "producto_id": it[1],
                "cantidad": it[2],
                "precio": it[3],
                "nombre": it[4],
                "descripcion": it[5],
                "imagen": _img_url(it[6]),
                "sabor": it[7]  # None
            })

    cart = _get_cart()
    _, _, count = _cart_totals(cart)

    return render_template("shop/mis_compras.html", pedidos=pedidos, count=count)

##########################################################################
# - - F I N - - CARRITO (PÁGINAS) - - - - - - - - - - - - - - - - - - - -
##########################################################################


##########################################################################
# + + I N I C I O + + AUTENTICACIÓN (login / logout) + + + + + + + + + + +
##########################################################################

def auth_login_get():
    ''' Info:
        Carga la página de login.
        Retorna la página 'auth/login.html' renderizada.
    '''
    return render_template("auth/login.html", count=_cart_count())

def auth_login_post():
    ''' Info:
        Recibe (por formulario tradicional, POST) el email y la
        contraseña y valida el usuario contra la base de datos.
        Retorna la redirección al home si el login es válido, o la
        página de login otra vez con un mensaje de error.
    '''
    email = request.form.get("email")
    password = request.form.get("pass")

    user = UsuarioModel.login(POWERLAB_DB, email, password)

    if user:
        session["user_id"] = user[0]
        session["user_nombre"] = user[1]
        session["user_tipo"] = user[7]
        return redirect(url_for("index"))

    return render_template("auth/login.html", error="Email o contraseña incorrectos", count=_cart_count())

def auth_logout():
    ''' Info:
        Cierra la sesión del usuario.
        Retorna la redirección al home.
    '''
    session.clear()
    return redirect(url_for("index"))

##########################################################################
# - - F I N - - AUTENTICACIÓN (login / logout) - - - - - - - - - - - - - -
##########################################################################


##########################################################################
# + + I N I C I O + + ADMIN + + + + + + + + + + + + + + + + + + + + + + +
##########################################################################

def admin_carga():
    ''' Info:
        Carga la página del panel de administración para cargar un
        producto nuevo.
        Retorna la página 'admin/carga_admin.html' renderizada, si hay
        sesión de admin; sino redirecciona al login de admin.
    '''
    if "user_id" not in session or session.get("user_tipo") != "admin":
        return redirect(url_for("admin_login"))
    return render_template("admin/carga_admin.html", count=_cart_count())

def admin_estado_compra():
    ''' Info:
        Carga la página del panel de administración con el listado
        completo de pedidos, para consultar y actualizar su estado.
        Retorna la página 'admin/estado_compra.html' renderizada, si hay
        sesión de admin; sino redirecciona al login de admin.
    '''
    if "user_id" not in session or session.get("user_tipo") != "admin":
        return redirect(url_for("admin_login"))

    pedidos_rows = PedidoModel.listar_pedidos_admin(POWERLAB_DB, limit=200) or []

    pedidos = []
    pedido_ids = []

    for r in pedidos_rows:
        # (id, id_usuario, fecha_hora, estado, total, nombre, apellido, email, direccion)
        p = {
            "id": r[0],
            "usuario_id": r[1],
            "fecha": r[2],
            "estado": r[3],
            "total": r[4],
            "usuario_nombre": r[5],
            "usuario_apellido": r[6],
            "usuario_email": r[7],
            "usuario_direccion": r[8],
            "items": []
        }
        pedidos.append(p)
        pedido_ids.append(r[0])

    items_rows = PedidoModel.listar_items_por_pedido_ids(POWERLAB_DB, pedido_ids) or []
    pedidos_by_id = {p["id"]: p for p in pedidos}

    for it in items_rows:
        # (id_pedido, id_producto, cantidad, precio_uni, nombre, descripcion, imagen, sabor)
        pid = it[0]
        if pid in pedidos_by_id:
            pedidos_by_id[pid]["items"].append({
                "producto_id": it[1],
                "cantidad": it[2],
                "precio": it[3],
                "nombre": it[4],
                "descripcion": it[5],
                "imagen": _img_url(it[6]),
                "sabor": it[7],
            })

    # contador carrito en header (por si se quiere mostrar también en admin)
    cart = _get_cart()
    _, _, count = _cart_totals(cart)

    return render_template("admin/estado_compra.html", pedidos=pedidos, count=count)

def admin_login_get():
    ''' Info:
        Carga la página de login del administrador.
        Retorna la página 'admin/login_admin.html' renderizada.
    '''
    return render_template("admin/login_admin.html", count=_cart_count())

def admin_login_post():
    ''' Info:
        Recibe (por formulario tradicional, POST) el email y la
        contraseña y valida que sea un usuario de tipo admin.
        Retorna la redirección al panel de admin si el login es válido, o
        la página de login otra vez con un mensaje de error.
    '''
    email = request.form.get("email")
    password = request.form.get("pass")

    user = UsuarioModel.login(POWERLAB_DB, email, password)

    if user and user[7] == "admin":
        session["user_id"] = user[0]
        session["user_nombre"] = user[1]
        session["user_tipo"] = user[7]
        return redirect(url_for("admin_carga_route"))

    return render_template("admin/login_admin.html", error="Solo admins pueden entrar", count=_cart_count())

##########################################################################
# - - F I N - - ADMIN - - - - - - - - - - - - - - - - - - - - - - - - - -
##########################################################################


##########################################################################
# + + I N I C I O + + API AUTH (AJAX) + + + + + + + + + + + + + + + + + +
##########################################################################

def auth_login_api():
    ''' Info:
        Recibe (por AJAX, en formato JSON) el email y la contraseña y
        valida el usuario contra la base de datos.
        Retorna un JSON con 'ok' True y la url de redirección si el login
        es válido, o 'ok' False con un mensaje de error.
    '''
    data = request.get_json(silent=True) or {}

    email = (data.get("email") or "").strip()
    password = (data.get("pass") or "").strip()

    if not email or not password:
        return jsonify({"ok": False, "msg": "Faltan datos"}), 400

    user = UsuarioModel.login(POWERLAB_DB, email, password)

    if user:
        session["user_id"] = user[0]
        session["user_nombre"] = user[1]
        session["user_tipo"] = user[7]
        return jsonify({"ok": True, "redirect": "/"}), 200

    return jsonify({"ok": False, "msg": "Email o contraseña incorrectos"}), 401


def auth_registrarse_api():
    ''' Info:
        Recibe (por AJAX, en formato JSON) los datos del formulario de
        registro y crea un nuevo usuario en la base de datos.
        Retorna un JSON con 'ok' True y la url de redirección si se pudo
        registrar, o 'ok' False con un mensaje de error.
    '''
    data = request.get_json(silent=True) or {}

    nombre = (data.get("nombre") or "").strip()
    apellido = (data.get("apellido") or "").strip()
    email = (data.get("email") or "").strip()
    direccion = (data.get("direccion") or "").strip()
    telefono = (data.get("telefono") or "").strip()
    password = (data.get("pass") or "").strip()
    password2 = (data.get("pass2") or "").strip()

    if not nombre or not apellido or not email or not direccion or not password or not password2:
        return jsonify({"ok": False, "msg": "Faltan datos obligatorios"}), 400

    if password != password2:
        return jsonify({"ok": False, "msg": "Las contraseñas no coinciden"}), 400

    if telefono == "":
        telefono = None

    ok = UsuarioModel.crear_usuario(POWERLAB_DB, nombre, apellido, email, telefono, direccion, password)

    if ok:
        return jsonify({"ok": True, "redirect": "/login"}), 200

    return jsonify({"ok": False, "msg": "No se pudo registrar (email duplicado o error DB)"}), 409

##########################################################################
# - - F I N - - API AUTH (AJAX) - - - - - - - - - - - - - - - - - - - - -
##########################################################################


##########################################################################
# + + I N I C I O + + API CARRITO (AJAX) + + + + + + + + + + + + + + + + +
##########################################################################

def cart_get_api():
    ''' Info:
        Devuelve (por AJAX) el estado actual del carrito del usuario
        logueado.
        Retorna un JSON con 'ok', 'items', 'total' y 'count'.
    '''
    chk = _require_login_json()
    if chk:
        return chk

    cart = _get_cart()
    items, total, count = _cart_totals(cart)
    return jsonify({"ok": True, "items": items, "total": total, "count": count}), 200


def cart_add_api():
    ''' Info:
        Agrega (por AJAX) un producto con un sabor al carrito del
        usuario logueado. Si ya estaba en el carrito, le suma 1 a la
        cantidad.
        Retorna un JSON con 'ok', 'items', 'total' y 'count'.
    '''
    chk = _require_login_json()
    if chk:
        return chk

    data = request.get_json(silent=True) or {}
    id_producto = int(data.get("id_producto") or 0)
    sabor = (data.get("sabor") or "").strip()

    if id_producto <= 0 or not sabor:
        return jsonify({"ok": False, "msg": "Faltan datos (id_producto/sabor)"}), 400

    producto = ProductoModel.obtener_unico_por_id(POWERLAB_DB, id_producto)
    if not producto:
        return jsonify({"ok": False, "msg": "Producto inexistente"}), 404

    sabores_rows = ProductoModel.listar_sabores_por_id(POWERLAB_DB, id_producto)
    sabores = [row[0] for row in sabores_rows] if sabores_rows else []
    if sabor.lower() not in [s.lower() for s in sabores]:
        return jsonify({"ok": False, "msg": "Sabor inválido"}), 400

    cart = _get_cart()
    key = f"{id_producto}:{sabor.lower()}"

    if key in cart:
        cart[key]["cantidad"] = cart[key].get("cantidad", 1) + 1
    else:
        cart[key] = {
            "key": key,
            "producto_id": producto[0],
            "sabor": sabor,
            "nombre": producto[1],
            "marca": producto[2],
            "precio": producto[4],
            "imagen": _img_url(producto[6]),
            "cantidad": 1
        }

    _set_cart(cart)
    items, total, count = _cart_totals(cart)
    return jsonify({"ok": True, "items": items, "total": total, "count": count}), 200


def cart_update_api():
    ''' Info:
        Actualiza (por AJAX) la cantidad de un item del carrito.
        La acción puede ser "inc" (sumar 1), "dec" (restar 1) o "set"
        (fijar una cantidad exacta). Si la cantidad llega a 0, se elimina
        el item.
        Retorna un JSON con 'ok', 'items', 'total' y 'count'.
    '''
    chk = _require_login_json()
    if chk:
        return chk

    data = request.get_json(silent=True) or {}
    key = (data.get("key") or "").strip()
    action = (data.get("action") or "").strip()  # "inc" | "dec" | "set"
    qty = data.get("qty")

    cart = _get_cart()
    if not key or key not in cart:
        return jsonify({"ok": False, "msg": "Item inexistente"}), 404

    cart[key]["cantidad"] = cart[key].get("cantidad", cart[key].get("qty", 1))
    cart[key].pop("qty", None)

    if action == "set":
        try:
            qty_int = int(qty)
        except (TypeError, ValueError):
            return jsonify({"ok": False, "msg": "qty inválido"}), 400

        if qty_int <= 0:
            cart.pop(key, None)
        else:
            cart[key]["cantidad"] = qty_int

    elif action == "inc":
        cart[key]["cantidad"] += 1

    elif action == "dec":
        cart[key]["cantidad"] -= 1
        if cart[key]["cantidad"] <= 0:
            cart.pop(key, None)

    else:
        return jsonify({"ok": False, "msg": "action inválida"}), 400

    _set_cart(cart)
    items, total, count = _cart_totals(cart)
    return jsonify({"ok": True, "items": items, "total": total, "count": count}), 200


def cart_remove_api():
    ''' Info:
        Elimina (por AJAX) un item del carrito.
        Retorna un JSON con 'ok', 'items', 'total' y 'count'.
    '''
    chk = _require_login_json()
    if chk:
        return chk

    data = request.get_json(silent=True) or {}
    key = (data.get("key") or "").strip()

    cart = _get_cart()
    if key and key in cart:
        cart.pop(key, None)
        _set_cart(cart)

    items, total, count = _cart_totals(cart)
    return jsonify({"ok": True, "items": items, "total": total, "count": count}), 200


def cart_clear_api():
    ''' Info:
        Vacía (por AJAX) por completo el carrito del usuario logueado.
        Retorna un JSON con 'ok' True y los totales en 0.
    '''
    chk = _require_login_json()
    if chk:
        return chk

    session.pop("cart", None)
    session.modified = True
    return jsonify({"ok": True, "items": [], "total": 0, "count": 0}), 200

##########################################################################
# - - F I N - - API CARRITO (AJAX) - - - - - - - - - - - - - - - - - - - -
##########################################################################


##########################################################################
# + + I N I C I O + + FINALIZAR COMPRA (crea pedido + detalles) + + + + +
##########################################################################

def pedido_finalizar_post():
    ''' Info:
        Convierte el carrito de la sesión en un pedido real: crea la
        cabecera del pedido y un detalle por cada item, y después vacía
        el carrito.
        Retorna la redirección a "Mis compras" si se pudo confirmar, o al
        carrito si algo falló o estaba vacío.
    '''
    if "user_id" not in session:
        return redirect(url_for("login_get"))

    cart = _get_cart()
    items, total, count = _cart_totals(cart)

    if not items or count == 0:
        return redirect(url_for("carrito"))

    user_id = session.get("user_id")

    # crea pedido (usamos el estado inicial acorde a la DB)
    PedidoModel.crear_pedido(POWERLAB_DB, user_id, "no_pagado", total)

    pedido_id = PedidoModel.obtener_ultimo_pedido_id_usuario(POWERLAB_DB, user_id)
    if not pedido_id:
        # si falló, no vaciamos el carrito
        return redirect(url_for("carrito"))

    # crea los detalles del pedido
    for it in items:
        PedidoModel.crear_detalle(
            POWERLAB_DB,
            pedido_id,
            it.get("producto_id"),
            it.get("cantidad", 1),
            it.get("precio", 0)
        )

    # vacía el carrito
    session.pop("cart", None)
    session.modified = True

    return redirect(url_for("mis_compras"))

##########################################################################
# - - F I N - - FINALIZAR COMPRA (crea pedido + detalles) - - - - - - - -
##########################################################################


##########################################################################
# + + I N I C I O + + API ADMIN + + + + + + + + + + + + + + + + + + + + +
##########################################################################

def admin_update_estado_pedido_api():
    ''' Info:
        Actualiza (por AJAX) el estado de un pedido. Solo lo puede
        ejecutar un usuario con sesión de tipo admin.
        Retorna un JSON con 'ok' True si se actualizó, o 'ok' False con
        un mensaje de error.
    '''
    if "user_id" not in session or session.get("user_tipo") != "admin":
        return jsonify({"ok": False, "msg": "No autorizado"}), 403

    data = request.get_json(silent=True) or {}
    pedido_id = int(data.get("pedido_id") or 0)
    estado = (data.get("estado") or "").strip()

    if pedido_id <= 0 or not estado:
        return jsonify({"ok": False, "msg": "Faltan datos"}), 400

    estados_ok = {"no_pagado", "en_proceso", "en_envio", "entregado"}
    if estado not in estados_ok:
        return jsonify({"ok": False, "msg": "Estado inválido"}), 400

    res = PedidoModel.actualizar_estado(POWERLAB_DB, pedido_id, estado)
    if res and res > 0:
        return jsonify({"ok": True}), 200

    return jsonify({"ok": False, "msg": "No se actualizó (id inexistente?)"}), 404


def admin_crear_producto_post():
    ''' Info:
        Recibe (por formulario tradicional, POST) los datos de un
        producto nuevo cargado por el admin y lo inserta en la base de
        datos. Solo lo puede ejecutar un usuario con sesión de tipo
        admin.
        Retorna la redirección al panel de carga si se pudo insertar, o
        la misma página con un mensaje de error si faltan datos o son
        inválidos.
    '''
    if "user_id" not in session or session.get("user_tipo") != "admin":
        return redirect(url_for("admin_login"))

    # el form trae estos nombres: NombreMarca, Precio, Descripcion, Categoria, Sabor, Imagen
    nombre_marca = (request.form.get("NombreMarca") or "").strip()
    descripcion = (request.form.get("Descripcion") or "").strip()
    imagen = (request.form.get("Imagen") or "").strip()
    categoria = (request.form.get("Categoria") or "").strip()
    sabor = (request.form.get("Sabor") or "").strip()

    # marca y nombre: si se mandan juntos, se separan simple:
    # "Whey Protein - Ena" => nombre="Whey Protein", marca="Ena"
    nombre = nombre_marca
    marca = ""
    if "-" in nombre_marca:
        parts = [p.strip() for p in nombre_marca.split("-", 1)]
        nombre = parts[0]
        marca = parts[1]

    try:
        precio = int(request.form.get("Precio") or 0)
    except ValueError:
        precio = 0

    stock = 50

    if not nombre or not descripcion or not imagen or precio <= 0:
        return render_template("admin/carga_admin.html", error="Faltan datos o precio inválido", count=_cart_count())

    if categoria not in CATEGORIAS_OK or sabor not in SABORES_OK:
        return render_template("admin/carga_admin.html", error="Categoría o sabor inválido", count=_cart_count())

    ProductoModel.crear_producto(POWERLAB_DB, nombre, marca, descripcion, precio, stock, imagen, categoria, sabor)

    return redirect(url_for("admin_carga_route"))

##########################################################################
# - - F I N - - API ADMIN - - - - - - - - - - - - - - - - - - - - - - - -
##########################################################################
