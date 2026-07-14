'''### info:
    ACCESO A LOS DATOS
    Gestiona todos los accesos a la información que necesita la aplicación,
    tanto consultas como actualizaciones sobre las tablas 'usuario',
    'producto', 'pedido' y 'pedido_detalle'.

    Las peticiones de acceso o manipulación de información llegan al 'model'
    a través del 'controller'.

    Nota: Utiliza un módulo específico para acceder a la base de datos. En
    este caso usamos mySql; por tanto utilizamos el módulo desarrollado
    '_mysql_db' para la ocasión.
'''
from _mysql_db import *


##########################################################################
# + + I N I C I O + + USUARIO + + + + + + + + + + + + + + + + + + + + + +
##########################################################################

def obtenerUsuarioXEmailPass(email,password):
    '''### Información:
        Busca un usuario a partir del email y la contraseña.
        Recibe 'email' y 'password'.
        Retorna la fila del usuario si es válido, o None si no existe.
    '''
    sQuery="SELECT * FROM usuario WHERE email=%s AND pass=%s"
    val=(email,password)
    res=selectDB(BASE,sQuery,val)
    return res[0] if res else None

def obtenerUsuarioXId(id_usuario):
    '''### Información:
        Obtiene todos los datos de un usuario a partir de su id.
        Recibe 'id_usuario' el id del usuario.
        Retorna la fila del usuario, o None si no existe.
    '''
    sQuery="""
        SELECT id, nombre, apellido, email, telefono, direccion, pass, tipo_usuario
        FROM usuario
        WHERE id=%s
        LIMIT 1
    """
    res=selectDB(BASE,sQuery,(id_usuario,))
    return res[0] if res else None

def crearUsuario(nombre,apellido,email,telefono,direccion,password,tipo_usuario="usuario"):
    '''### Información:
        Agrega un nuevo usuario (un registro) en la tabla 'usuario'.
        Recibe los datos del usuario a registrar.
        Retorna la cantidad de filas insertadas (1 si salió bien).
    '''
    sQuery="""
        INSERT INTO usuario(id, nombre, apellido, email, telefono, direccion, pass, tipo_usuario)
        VALUES (NULL, %s, %s, %s, %s, %s, %s, %s)
    """
    val=(nombre,apellido,email,telefono,direccion,password,tipo_usuario)
    return insertDB(BASE,sQuery,val)

def actualizarNombre(id_usuario,nombre,apellido):
    '''### Información:
        Actualiza el nombre y el apellido de un usuario.
        Recibe 'id_usuario' el id del usuario, y los nuevos 'nombre' y
        'apellido'.
        Retorna la cantidad de filas afectadas.
    '''
    sQuery="UPDATE usuario SET nombre=%s, apellido=%s WHERE id=%s"
    val=(nombre,apellido,id_usuario)
    return updateDB(BASE,sQuery,val)

def actualizarEmail(id_usuario,email):
    '''### Información:
        Actualiza el email de un usuario.
        Recibe 'id_usuario' el id del usuario, y el nuevo 'email'.
        Retorna la cantidad de filas afectadas.
    '''
    sQuery="UPDATE usuario SET email=%s WHERE id=%s"
    val=(email,id_usuario)
    return updateDB(BASE,sQuery,val)

def actualizarTelefono(id_usuario,telefono):
    '''### Información:
        Actualiza el teléfono de un usuario.
        Recibe 'id_usuario' el id del usuario, y el nuevo 'telefono'.
        Retorna la cantidad de filas afectadas.
    '''
    sQuery="UPDATE usuario SET telefono=%s WHERE id=%s"
    val=(telefono,id_usuario)
    return updateDB(BASE,sQuery,val)

def actualizarContra(id_usuario,password):
    '''### Información:
        Actualiza la contraseña de un usuario.
        Recibe 'id_usuario' el id del usuario, y la nueva contraseña
        'password'.
        Retorna la cantidad de filas afectadas.
    '''
    sQuery="UPDATE usuario SET pass=%s WHERE id=%s"
    val=(password,id_usuario)
    return updateDB(BASE,sQuery,val)

def eliminarUsuario(id_usuario):
    '''### Información:
        Elimina un usuario de la tabla 'usuario'.
        Recibe 'id_usuario' el id del usuario a eliminar.
        Retorna la cantidad de filas eliminadas.
    '''
    sQuery="DELETE FROM usuario WHERE id=%s"
    val=(id_usuario,)
    return deleteDB(BASE,sQuery,val)

##########################################################################
# - - F I N - - USUARIO - - - - - - - - - - - - - - - - - - - - - - - - -
##########################################################################


##########################################################################
# + + I N I C I O + + PRODUCTO + + + + + + + + + + + + + + + + + + + + + +
##########################################################################

def crearProducto(nombre,marca,descripcion,precio,stock,imagen,categoria,sabor):
    '''### Información:
        Agrega un nuevo producto (un registro) en la tabla 'producto'.
        Recibe los datos del producto a cargar.
        Retorna la cantidad de filas insertadas (1 si salió bien).
    '''
    sQuery="""
        INSERT INTO producto (id, nombre, marca, descripcion, precio, stock, imagen, categoria, sabor)
        VALUES (NULL, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    val=(nombre,marca,descripcion,precio,stock,imagen,categoria,sabor)
    return insertDB(BASE,sQuery,val)

def listarProductos():
    '''### Información:
        Obtiene todos los productos de la tabla 'producto', sin agrupar.
        Retorna una lista con todas las filas de la tabla.
    '''
    sQuery="""
        SELECT id, nombre, marca, descripcion, precio, stock, imagen, categoria, sabor
        FROM producto
        ORDER BY id DESC
    """
    return selectDB(BASE,sQuery)

def listarProductosXCategoria(categoria):
    '''### Información:
        Obtiene los productos que pertenecen a una categoría.
        Recibe 'categoria'.
        Retorna una lista con las filas encontradas.
    '''
    sQuery="""
        SELECT id, nombre, marca, descripcion, precio, stock, imagen, categoria, sabor
        FROM producto
        WHERE categoria=%s
        ORDER BY id DESC
    """
    return selectDB(BASE,sQuery,(categoria,))

def obtenerProductoXId(id_producto):
    '''### Información:
        Obtiene un producto puntual a partir de su id.
        Recibe 'id_producto'.
        Retorna la fila del producto, o None si no existe.
    '''
    sQuery="""
        SELECT id, nombre, marca, descripcion, precio, stock, imagen, categoria, sabor
        FROM producto
        WHERE id=%s
        LIMIT 1
    """
    res=selectDB(BASE,sQuery,(id_producto,))
    return res[0] if res else None

def listarProductosUnicos(categoria=None,marca=None,sabor=None):
    '''### Información:
        Arma el catálogo agrupando los productos por (nombre, marca), de
        forma que cada sabor cargado como fila aparte no se repita como si
        fuera otro producto distinto.
        Recibe opcionalmente 'categoria', 'marca' y 'sabor' para filtrar.
        Retorna 1 fila por (nombre, marca):
            - id = MIN(id) (id representativo)
            - stock = SUM(stock) (stock total entre sabores)
            - imagen = MIN(imagen) (una imagen representativa)
            - categoria/sabor = MIN(...) (solo representativo)
    '''
    sQuery="""
        SELECT
            MIN(id)            AS id,
            nombre,
            marca,
            MIN(descripcion)   AS descripcion,
            MIN(precio)        AS precio,
            SUM(stock)         AS stock,
            MIN(imagen)        AS imagen,
            MIN(categoria)     AS categoria,
            MIN(sabor)         AS sabor
        FROM producto
        WHERE 1=1
    """
    params=[]

    if categoria:
        sQuery+=" AND categoria=%s"
        params.append(categoria)

    if marca:
        sQuery+=" AND marca=%s"
        params.append(marca)

    if sabor:
        sQuery+=" AND sabor=%s"
        params.append(sabor)

    sQuery+="""
        GROUP BY nombre, marca
        ORDER BY id DESC
    """

    if params:
        return selectDB(BASE,sQuery,tuple(params))
    return selectDB(BASE,sQuery)

def obtenerProductoUnicoXId(id_producto):
    '''### Información:
        Dado un id (por ejemplo el MIN(id) que devuelve el catálogo),
        obtiene el producto "único" agregado por (nombre, marca).
        Recibe 'id_producto'.
        Retorna la fila agregada, o None si no existe.
    '''
    # 1) saco nombre+marca del id
    base=selectDB(
        BASE,
        "SELECT nombre, marca FROM producto WHERE id=%s LIMIT 1",
        (id_producto,)
    )
    if not base:
        return None

    nombre,marca=base[0][0],base[0][1]

    # 2) devuelvo el agregado para ese nombre+marca
    sQuery="""
        SELECT
            MIN(id)            AS id,
            nombre,
            marca,
            MIN(descripcion)   AS descripcion,
            MIN(precio)        AS precio,
            SUM(stock)         AS stock,
            MIN(imagen)        AS imagen,
            MIN(categoria)     AS categoria
        FROM producto
        WHERE nombre=%s AND marca=%s
        GROUP BY nombre, marca
        LIMIT 1
    """
    res=selectDB(BASE,sQuery,(nombre,marca))
    return res[0] if res else None

def listarSaboresXId(id_producto):
    '''### Información:
        Obtiene todos los sabores disponibles para el producto "único"
        que comparte el mismo (nombre, marca) que 'id_producto'.
        Recibe 'id_producto'.
        Retorna una lista de filas de un solo campo (el sabor).
    '''
    base=selectDB(
        BASE,
        "SELECT nombre, marca FROM producto WHERE id=%s LIMIT 1",
        (id_producto,)
    )
    if not base:
        return []

    nombre,marca=base[0][0],base[0][1]

    sQuery="""
        SELECT DISTINCT sabor
        FROM producto
        WHERE nombre=%s AND marca=%s AND sabor IS NOT NULL AND sabor <> ''
        ORDER BY sabor ASC
    """
    return selectDB(BASE,sQuery,(nombre,marca))

##########################################################################
# - - F I N - - PRODUCTO - - - - - - - - - - - - - - - - - - - - - - - - -
##########################################################################


##########################################################################
# + + I N I C I O + + PEDIDO Y PEDIDO_DETALLE + + + + + + + + + + + + + +
##########################################################################

def listarPedidosXUsuario(id_usuario):
    '''### Información:
        Obtiene todos los pedidos de un usuario.
        Recibe 'id_usuario'.
        Retorna una lista con las filas de la tabla 'pedido'.
    '''
    sQuery="""
        SELECT id, id_usuario, fecha_hora, estado, total
        FROM pedido
        WHERE id_usuario=%s
        ORDER BY fecha_hora DESC, id DESC
    """
    return selectDB(BASE,sQuery,(id_usuario,))

def listarItemsXPedidoIds(pedido_ids):
    '''### Información:
        Trae los items de varios pedidos a la vez (join con 'producto'
        para traer nombre, descripción e imagen).
        Recibe 'pedido_ids' una lista de ids de pedido.
        Retorna una lista de filas:
            (id_pedido, id_producto, cantidad, precio_uni, nombre,
             descripcion, imagen, sabor)
        Nota: la tabla 'pedido_detalle' no tiene columna 'sabor', por eso
        se devuelve siempre como NULL.
    '''
    if not pedido_ids:
        return []

    placeholders=",".join(["%s"]*len(pedido_ids))
    sQuery=f"""
        SELECT
            d.id_pedido,
            d.id_producto,
            d.cantidad,
            d.precio_uni,
            p.nombre,
            p.descripcion,
            p.imagen,
            NULL as sabor
        FROM pedido_detalle d
        INNER JOIN producto p ON p.id = d.id_producto
        WHERE d.id_pedido IN ({placeholders})
        ORDER BY d.id_pedido DESC, d.id DESC
    """
    return selectDB(BASE,sQuery,tuple(pedido_ids))

def crearPedido(id_usuario,estado,total):
    '''### Información:
        Inserta la cabecera de un pedido nuevo.
        Recibe 'id_usuario', 'estado' inicial y 'total' del pedido.
        Retorna la cantidad de filas insertadas.
        Importante: insertDB retorna la cantidad de filas afectadas (no el
        id generado), por eso después hay que consultar el último pedido
        del usuario con 'obtenerUltimoPedidoIdXUsuario'.
    '''
    sQuery="""
        INSERT INTO pedido (id, id_usuario, fecha_hora, estado, total)
        VALUES (NULL, %s, NOW(), %s, %s)
    """
    return insertDB(BASE,sQuery,(id_usuario,estado,total))

def obtenerUltimoPedidoIdXUsuario(id_usuario):
    '''### Información:
        Obtiene el id del último pedido cargado para un usuario.
        Recibe 'id_usuario'.
        Retorna el id (int), o None si el usuario no tiene pedidos.
    '''
    sQuery="""
        SELECT id
        FROM pedido
        WHERE id_usuario=%s
        ORDER BY id DESC
        LIMIT 1
    """
    rows=selectDB(BASE,sQuery,(id_usuario,))
    if rows and len(rows)>0:
        return rows[0][0]
    return None

def crearDetalle(id_pedido,id_producto,cantidad,precio_uni):
    '''### Información:
        Inserta un item (detalle) para un pedido.
        Recibe 'id_pedido', 'id_producto', 'cantidad' y 'precio_uni'.
        Retorna la cantidad de filas insertadas.
    '''
    sQuery="""
        INSERT INTO pedido_detalle (id, id_pedido, id_producto, cantidad, precio_uni)
        VALUES (NULL, %s, %s, %s, %s)
    """
    return insertDB(BASE,sQuery,(id_pedido,id_producto,cantidad,precio_uni))

def actualizarEstadoPedido(pedido_id,estado):
    '''### Información:
        Actualiza el estado de un pedido.
        Recibe 'pedido_id' y el nuevo 'estado'.
        Retorna la cantidad de filas afectadas.
    '''
    sQuery="UPDATE pedido SET estado=%s WHERE id=%s"
    return updateDB(BASE,sQuery,(estado,pedido_id))

def listarPedidosAdmin(limit=200):
    '''### Información:
        Obtiene el listado completo de pedidos (join con 'usuario' para
        mostrar los datos del comprador), para el panel de administración.
        Recibe 'limit' la cantidad máxima de filas a traer.
        Retorna una lista de filas:
            (id, id_usuario, fecha_hora, estado, total, nombre, apellido,
             email, direccion)
    '''
    sQuery="""
        SELECT p.id, p.id_usuario, p.fecha_hora, p.estado, p.total,
               u.nombre, u.apellido, u.email, u.direccion
        FROM pedido p
        INNER JOIN usuario u ON u.id = p.id_usuario
        ORDER BY p.fecha_hora DESC, p.id DESC
        LIMIT %s
    """
    return selectDB(BASE,sQuery,(int(limit),))

##########################################################################
# - - F I N - - PEDIDO Y PEDIDO_DETALLE - - - - - - - - - - - - - - - - -
##########################################################################
