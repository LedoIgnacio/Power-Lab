'''### info:
    ENRUTAMIENTO DE LA PETICIÓN
    Recibe las peticiones http (get, post) de un cliente.
    Invoca a la función ("enruta") que resuelve la petición.
    La función que resuelve la petición se encuentra en el 'controller'.
    Envía una respuesta al cliente que realizó la petición.
'''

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
    ''' Info:
        Registra en la app de Flask todas las rutas ("endpoints") del
        sitio. Cada ruta recibe la petición http y la delega en la
        función correspondiente del 'controller'.
        Recibe 'app' la instancia de Flask ya creada en run.py.
    '''

    @app.route("/", methods=["GET"])
    def index():
        ''' Info:
            Ruta del home.
        '''
        return home()

    @app.route("/registrarse", methods=["GET"])
    def registrarse():
        ''' Info:
            Ruta de la página de registro.
        '''
        return auth_registrarse()

    @app.route("/login", methods=["GET"])
    def login_get():
        ''' Info:
            Ruta de la página de login (carga el formulario).
        '''
        return auth_login_get()

    @app.route("/login", methods=["POST"])
    def login_post():
        ''' Info:
            Ruta que recibe el formulario de login (email y password).
        '''
        return auth_login_post()

    @app.route("/perfil", methods=["GET"])
    def perfil():
        ''' Info:
            Ruta de la página de perfil del usuario logueado.
        '''
        return profile_perfil()

    @app.route("/perfil/email", methods=["GET"])
    def perfil_email():
        ''' Info:
            Ruta de la página para cambiar el email.
        '''
        return profile_cambiar_email_get()

    @app.route("/api/perfil/email", methods=["POST"])
    def api_perfil_email():
        ''' Info:
            Ruta AJAX que recibe el nuevo email y lo actualiza.
        '''
        return profile_cambiar_email_api()

    @app.route("/perfil/nombre", methods=["GET"])
    def perfil_nombre():
        ''' Info:
            Ruta de la página para cambiar el nombre y apellido.
        '''
        return profile_cambiar_nombre_get()

    @app.route("/api/perfil/nombre", methods=["POST"])
    def api_perfil_nombre():
        ''' Info:
            Ruta AJAX que recibe el nuevo nombre y apellido y los
            actualiza.
        '''
        return profile_cambiar_nombre_api()

    @app.route("/perfil/telefono", methods=["GET"])
    def perfil_telefono():
        ''' Info:
            Ruta de la página para cambiar el teléfono.
        '''
        return profile_cambiar_telefono_get()

    @app.route("/api/perfil/telefono", methods=["POST"])
    def api_perfil_telefono():
        ''' Info:
            Ruta AJAX que recibe el nuevo teléfono y lo actualiza.
        '''
        return profile_cambiar_telefono_api()

    @app.route("/perfil/contrasena", methods=["GET"])
    def perfil_contra():
        ''' Info:
            Ruta de la página para cambiar la contraseña.
        '''
        return profile_cambiar_contra_get()

    @app.route("/api/perfil/contrasena", methods=["POST"])
    def api_perfil_contra():
        ''' Info:
            Ruta AJAX que recibe la nueva contraseña y la actualiza.
        '''
        return profile_cambiar_contra_api()

    @app.route("/perfil/eliminar", methods=["GET"])
    def perfil_eliminar():
        ''' Info:
            Ruta de la página para eliminar la cuenta.
        '''
        return profile_eliminar_cuenta_get()

    @app.route("/api/perfil/eliminar", methods=["POST"])
    def api_perfil_eliminar():
        ''' Info:
            Ruta AJAX que elimina la cuenta del usuario logueado.
        '''
        return profile_eliminar_cuenta_api()

    @app.route("/productos", methods=["GET"])
    def productos():
        ''' Info:
            Ruta del catálogo de productos (admite filtros por query
            string: categoria, marca, sabor).
        '''
        return shop_productos()

    @app.route("/carrito", methods=["GET"])
    def carrito():
        ''' Info:
            Ruta de la página del carrito de compras.
        '''
        return shop_carrito()

    @app.route("/pago", methods=["GET"])
    def pago():
        ''' Info:
            Ruta de la página de pago.
        '''
        return shop_pago()

    @app.route("/mis-compras", methods=["GET"])
    def mis_compras():
        ''' Info:
            Ruta de la página "Mis compras".
        '''
        return shop_mis_compras()

    @app.route("/api/login", methods=["POST"])
    def login_api():
        ''' Info:
            Ruta AJAX de login (recibe JSON, retorna JSON).
        '''
        return auth_login_api()

    @app.route("/api/registrarse", methods=["POST"])
    def registrarse_api():
        ''' Info:
            Ruta AJAX de registro (recibe JSON, retorna JSON).
        '''
        return auth_registrarse_api()

    @app.route("/logout", endpoint="logout")
    def logout_route():
        ''' Info:
            Ruta que cierra la sesión.
        '''
        return auth_logout()

    @app.route("/admin/login", methods=["GET"])
    def admin_login():
        ''' Info:
            Ruta de la página de login del administrador.
        '''
        return admin_login_get()

    @app.route("/admin/login", methods=["POST"])
    def admin_login_post_route():
        ''' Info:
            Ruta que recibe el formulario de login del administrador.
        '''
        return admin_login_post()

    @app.route("/admin/carga", methods=["GET"])
    def admin_carga_route():
        ''' Info:
            Ruta del panel de administración para cargar productos.
        '''
        return admin_carga()

    @app.route("/admin/estado-compra", methods=["GET"])
    def admin_estado_compra_route():
        ''' Info:
            Ruta del panel de administración con el listado de pedidos.
        '''
        return admin_estado_compra()

    @app.route("/item/<int:id_producto>", methods=["GET"], endpoint="item")
    def item_route(id_producto):
        ''' Info:
            Ruta de detalle de un producto.
            Recibe 'id_producto' en la url.
        '''
        return shop_item(id_producto)

    ##########################################################################
    # FINALIZAR COMPRA
    ##########################################################################
    @app.route("/pedido/finalizar", methods=["POST"])
    def pedido_finalizar_route():
        ''' Info:
            Ruta que confirma la compra: crea el pedido y sus detalles a
            partir del carrito de la sesión.
        '''
        return pedido_finalizar_post()

    ##########################################################################
    # API CARRITO (AJAX)
    ##########################################################################
    @app.route("/api/cart/get", methods=["GET"])
    def api_cart_get():
        ''' Info:
            Ruta AJAX que devuelve el estado actual del carrito.
        '''
        return cart_get_api()

    @app.route("/api/cart/add", methods=["POST"])
    def api_cart_add():
        ''' Info:
            Ruta AJAX que agrega un producto al carrito.
        '''
        return cart_add_api()

    @app.route("/api/cart/update", methods=["POST"])
    def api_cart_update():
        ''' Info:
            Ruta AJAX que actualiza la cantidad de un item del carrito.
        '''
        return cart_update_api()

    @app.route("/api/cart/remove", methods=["POST"])
    def api_cart_remove():
        ''' Info:
            Ruta AJAX que elimina un item del carrito.
        '''
        return cart_remove_api()

    @app.route("/api/cart/clear", methods=["POST"])
    def api_cart_clear():
        ''' Info:
            Ruta AJAX que vacía el carrito por completo.
        '''
        return cart_clear_api()

    ##########################################################################
    # API ADMIN - ESTADO PEDIDO
    ##########################################################################
    @app.route("/api/admin/pedido/estado", methods=["POST"])
    def api_admin_estado_pedido():
        ''' Info:
            Ruta AJAX que actualiza el estado de un pedido (solo admin).
        '''
        return admin_update_estado_pedido_api()

    @app.route("/admin/producto/crear", methods=["POST"])
    def admin_producto_crear_route():
        ''' Info:
            Ruta que recibe el formulario de carga de un producto nuevo
            (solo admin).
        '''
        return admin_crear_producto_post()
