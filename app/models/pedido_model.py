'''### info:
    ACCESO A LOS DATOS: PEDIDO
    Gestiona todos los accesos a la información de las tablas 'pedido' y
    'pedido_detalle': creación de pedidos al confirmar una compra,
    listados de "Mis compras" y del panel de administración.
    Utiliza el módulo '_mysql_db' para acceder a la base de datos.
'''

from app._mysql_db import selectDB, insertDB, updateDB

class PedidoModel:

    @staticmethod
    def listar_pedidos_por_usuario(configDB, user_id):
        ''' Info:
            Obtiene todos los pedidos de un usuario.
            Recibe 'configDB' los datos de conexión y 'user_id'.
            Retorna una lista con las filas de la tabla 'pedido'.
        '''
        sql = """
            SELECT id, id_usuario, fecha_hora, estado, total
            FROM pedido
            WHERE id_usuario = %s
            ORDER BY fecha_hora DESC, id DESC
        """
        return selectDB(configDB, sql, (user_id,))

    @staticmethod
    def listar_items_por_pedido_ids(configDB, pedido_ids):
        ''' Info:
            Trae los items de varios pedidos a la vez (join con
            'producto' para traer nombre, descripción e imagen).
            Recibe 'configDB' los datos de conexión y 'pedido_ids' una
            lista de ids de pedido.
            Retorna una lista de filas:
                (id_pedido, id_producto, cantidad, precio_uni, nombre,
                 descripcion, imagen, sabor)
            Nota: la tabla 'pedido_detalle' no tiene columna 'sabor', por
            eso se devuelve siempre como NULL.
        '''
        if not pedido_ids:
            return []

        placeholders = ",".join(["%s"] * len(pedido_ids))
        sql = f"""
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
        return selectDB(configDB, sql, tuple(pedido_ids))

    @staticmethod
    def crear_pedido(configDB, user_id, estado, total):
        ''' Info:
            Inserta la cabecera de un pedido nuevo.
            Recibe 'configDB' los datos de conexión, 'user_id', 'estado'
            inicial y 'total' del pedido.
            Retorna la cantidad de filas insertadas.
            Importante: insertDB retorna la cantidad de filas afectadas
            (no el id generado), por eso después hay que consultar el
            último pedido del usuario con 'obtener_ultimo_pedido_id_usuario'.
        '''
        sql = """
            INSERT INTO pedido (id, id_usuario, fecha_hora, estado, total)
            VALUES (NULL, %s, NOW(), %s, %s)
        """
        return insertDB(configDB, sql, (user_id, estado, total))

    @staticmethod
    def obtener_ultimo_pedido_id_usuario(configDB, user_id):
        ''' Info:
            Obtiene el id del último pedido cargado para un usuario.
            Recibe 'configDB' los datos de conexión y 'user_id'.
            Retorna el id (int), o None si el usuario no tiene pedidos.
        '''
        sql = """
            SELECT id
            FROM pedido
            WHERE id_usuario = %s
            ORDER BY id DESC
            LIMIT 1
        """
        rows = selectDB(configDB, sql, (user_id,))
        if rows and len(rows) > 0:
            return rows[0][0]
        return None

    @staticmethod
    def crear_detalle(configDB, id_pedido, id_producto, cantidad, precio_uni):
        ''' Info:
            Inserta un item (detalle) para un pedido.
            Recibe 'configDB' los datos de conexión, 'id_pedido',
            'id_producto', 'cantidad' y 'precio_uni'.
            Retorna la cantidad de filas insertadas.
        '''
        sql = """
            INSERT INTO pedido_detalle (id, id_pedido, id_producto, cantidad, precio_uni)
            VALUES (NULL, %s, %s, %s, %s)
        """
        return insertDB(configDB, sql, (id_pedido, id_producto, cantidad, precio_uni))

    @staticmethod
    def actualizar_estado(configDB, pedido_id, estado):
        ''' Info:
            Actualiza el estado de un pedido.
            Recibe 'configDB' los datos de conexión, 'pedido_id' y el
            nuevo 'estado'.
            Retorna la cantidad de filas afectadas.
        '''
        sql = "UPDATE pedido SET estado = %s WHERE id = %s"
        return updateDB(configDB, sql, (estado, pedido_id))

    # ===== ADMIN: listar todo =====
    @staticmethod
    def listar_pedidos_admin(configDB, limit=200):
        ''' Info:
            Obtiene el listado completo de pedidos (join con 'usuario'
            para mostrar los datos del comprador), para el panel de
            administración.
            Recibe 'configDB' los datos de conexión y 'limit' la
            cantidad máxima de filas a traer.
            Retorna una lista de filas:
                (id, id_usuario, fecha_hora, estado, total, nombre,
                 apellido, email, direccion)
        '''
        sql = """
            SELECT p.id, p.id_usuario, p.fecha_hora, p.estado, p.total,
                   u.nombre, u.apellido, u.email, u.direccion
            FROM pedido p
            INNER JOIN usuario u ON u.id = p.id_usuario
            ORDER BY p.fecha_hora DESC, p.id DESC
            LIMIT %s
        """
        return selectDB(configDB, sql, (int(limit),))
