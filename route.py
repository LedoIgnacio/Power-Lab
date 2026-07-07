from controller import (
    home,
    auth_registrarse,
    auth_login_get,
    auth_login_post,
    auth_logout,
    profile_perfil,
    profile_cambiar_email_get,
    profile_cambiar_email_api,
    profile_cambiar_nombre_get,
    profile_cambiar_nombre_api,
    profile_cambiar_telefono_get,
    profile_cambiar_telefono_api,
    profile_cambiar_contra_get,
    profile_cambiar_contra_api,
    profile_eliminar_cuenta_get,
    profile_eliminar_cuenta_api,
    shop_productos,
    shop_carrito,
    shop_pago,
    shop_mis_compras,
    admin_login_get,
    admin_login_post,
    admin_carga,
    admin_estado_compra,
    auth_login_api,
    auth_registrarse_api,
    shop_item,

    # carrito AJAX
    cart_get_api,
    cart_add_api,
    cart_update_api,
    cart_remove_api,
    cart_clear_api,

    # finalizar compra
    pedido_finalizar_post,

    # admin estado pedido
    admin_update_estado_pedido_api,
)

from controller import admin_crear_producto_post

def route(app):

    @app.route("/", methods=["GET"])
    def index():
        return home()

    @app.route("/registrarse", methods=["GET"])
    def registrarse():
        return auth_registrarse()

    @app.route("/login", methods=["GET"])
    def login_get():
        return auth_login_get()

    @app.route("/login", methods=["POST"])
    def login_post():
        return auth_login_post()

    @app.route("/perfil", methods=["GET"])
    def perfil():
        return profile_perfil()

    @app.route("/perfil/email", methods=["GET"])
    def perfil_email():
        return profile_cambiar_email_get()

    @app.route("/api/perfil/email", methods=["POST"])
    def api_perfil_email():
        return profile_cambiar_email_api()

    @app.route("/perfil/nombre", methods=["GET"])
    def perfil_nombre():
        return profile_cambiar_nombre_get()

    @app.route("/api/perfil/nombre", methods=["POST"])
    def api_perfil_nombre():
        return profile_cambiar_nombre_api()

    @app.route("/perfil/telefono", methods=["GET"])
    def perfil_telefono():
        return profile_cambiar_telefono_get()

    @app.route("/api/perfil/telefono", methods=["POST"])
    def api_perfil_telefono():
        return profile_cambiar_telefono_api()

    @app.route("/perfil/contrasena", methods=["GET"])
    def perfil_contra():
        return profile_cambiar_contra_get()

    @app.route("/api/perfil/contrasena", methods=["POST"])
    def api_perfil_contra():
        return profile_cambiar_contra_api()

    @app.route("/perfil/eliminar", methods=["GET"])
    def perfil_eliminar():
        return profile_eliminar_cuenta_get()

    @app.route("/api/perfil/eliminar", methods=["POST"])
    def api_perfil_eliminar():
        return profile_eliminar_cuenta_api()

    @app.route("/productos", methods=["GET"])
    def productos():
        return shop_productos()

    @app.route("/carrito", methods=["GET"])
    def carrito():
        return shop_carrito()

    @app.route("/pago", methods=["GET"])
    def pago():
        return shop_pago()

    @app.route("/mis-compras", methods=["GET"])
    def mis_compras():
        return shop_mis_compras()

    @app.route("/api/login", methods=["POST"])
    def login_api():
        return auth_login_api()

    @app.route("/api/registrarse", methods=["POST"])
    def registrarse_api():
        return auth_registrarse_api()

    @app.route("/logout", endpoint="logout")
    def logout_route():
        return auth_logout()

    @app.route("/admin/login", methods=["GET"])
    def admin_login():
        return admin_login_get()

    @app.route("/admin/login", methods=["POST"])
    def admin_login_post_route():
        return admin_login_post()

    @app.route("/admin/carga", methods=["GET"])
    def admin_carga_route():
        return admin_carga()

    @app.route("/admin/estado-compra", methods=["GET"])
    def admin_estado_compra_route():
        return admin_estado_compra()

    @app.route("/item/<int:id_producto>", methods=["GET"], endpoint="item")
    def item_route(id_producto):
        return shop_item(id_producto)

    # =========================
    # FINALIZAR COMPRA
    # =========================
    @app.route("/pedido/finalizar", methods=["POST"])
    def pedido_finalizar_route():
        return pedido_finalizar_post()

    # =========================
    # API CARRITO (AJAX)
    # =========================
    @app.route("/api/cart/get", methods=["GET"])
    def api_cart_get():
        return cart_get_api()

    @app.route("/api/cart/add", methods=["POST"])
    def api_cart_add():
        return cart_add_api()

    @app.route("/api/cart/update", methods=["POST"])
    def api_cart_update():
        return cart_update_api()

    @app.route("/api/cart/remove", methods=["POST"])
    def api_cart_remove():
        return cart_remove_api()

    @app.route("/api/cart/clear", methods=["POST"])
    def api_cart_clear():
        return cart_clear_api()

    # =========================
    # API ADMIN - ESTADO PEDIDO
    # =========================
    @app.route("/api/admin/pedido/estado", methods=["POST"])
    def api_admin_estado_pedido():
        return admin_update_estado_pedido_api()
    
    @app.route("/admin/producto/crear", methods=["POST"])
    def admin_producto_crear_route():
        return admin_crear_producto_post()