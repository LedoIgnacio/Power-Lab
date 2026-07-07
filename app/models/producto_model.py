'''### info:
    ACCESO A LOS DATOS: PRODUCTO
    Gestiona todos los accesos a la información de la tabla 'producto':
    alta de productos, listados para el catálogo y consulta de sabores
    disponibles.
    Utiliza el módulo '_mysql_db' para acceder a la base de datos.
'''

from app._mysql_db import selectDB, insertDB


class ProductoModel:

    # =========================
    # LISTADOS "CRUD" (sin agrupar)
    # =========================
    @staticmethod
    def crear_producto(configDB, nombre, marca, descripcion, precio, stock, imagen, categoria, sabor):
        ''' Info:
            Agrega un nuevo producto (un registro) en la tabla
            'producto'.
            Recibe 'configDB' los datos de conexión y los datos del
            producto a cargar.
            Retorna la cantidad de filas insertadas (1 si salió bien).
        '''
        sql = """
            INSERT INTO producto (id, nombre, marca, descripcion, precio, stock, imagen, categoria, sabor)
            VALUES (NULL, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        val = (nombre, marca, descripcion, precio, stock, imagen, categoria, sabor)
        return insertDB(configDB, sql, val)

    @staticmethod
    def listar_todos(configDB):
        ''' Info:
            Obtiene todos los productos de la tabla 'producto', sin
            agrupar.
            Recibe 'configDB' los datos de conexión.
            Retorna una lista con todas las filas de la tabla.
        '''
        sql = """
            SELECT id, nombre, marca, descripcion, precio, stock, imagen, categoria, sabor
            FROM producto
            ORDER BY id DESC
        """
        return selectDB(configDB, sql)

    @staticmethod
    def listar_por_categoria(configDB, categoria):
        ''' Info:
            Obtiene los productos que pertenecen a una categoría.
            Recibe 'configDB' los datos de conexión y 'categoria'.
            Retorna una lista con las filas encontradas.
        '''
        sql = """
            SELECT id, nombre, marca, descripcion, precio, stock, imagen, categoria, sabor
            FROM producto
            WHERE categoria = %s
            ORDER BY id DESC
        """
        return selectDB(configDB, sql, (categoria,))

    @staticmethod
    def obtener_por_id(configDB, id_producto):
        ''' Info:
            Obtiene un producto puntual a partir de su id.
            Recibe 'configDB' los datos de conexión y 'id_producto'.
            Retorna la fila del producto, o None si no existe.
        '''
        sql = """
            SELECT id, nombre, marca, descripcion, precio, stock, imagen, categoria, sabor
            FROM producto
            WHERE id = %s
            LIMIT 1
        """
        res = selectDB(configDB, sql, (id_producto,))
        return res[0] if res else None

    # =========================
    # CATÁLOGO "ÚNICO" (sin repetidos)
    # Agrupa por nombre+marca
    # =========================
    @staticmethod
    def listar_unicos(configDB, categoria=None, marca=None, sabor=None):
        ''' Info:
            Arma el catálogo agrupando los productos por (nombre, marca),
            de forma que cada sabor cargado como fila aparte no se
            repita como si fuera otro producto distinto.
            Recibe 'configDB' los datos de conexión, y opcionalmente
            'categoria', 'marca' y 'sabor' para filtrar el resultado.
            Retorna 1 fila por (nombre, marca):
                - id = MIN(id) (id representativo)
                - stock = SUM(stock) (stock total entre sabores)
                - imagen = MIN(imagen) (una imagen representativa)
                - categoria/sabor = MIN(...) (solo representativo)
        '''
        sql = """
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
        params = []

        if categoria:
            sql += " AND categoria = %s"
            params.append(categoria)

        if marca:
            sql += " AND marca = %s"
            params.append(marca)

        if sabor:
            sql += " AND sabor = %s"
            params.append(sabor)

        sql += """
            GROUP BY nombre, marca
            ORDER BY id DESC
        """

        if params:
            return selectDB(configDB, sql, tuple(params))
        return selectDB(configDB, sql)

    # =========================
    # ITEM "ÚNICO" + SABORES DISPONIBLES
    # =========================
    @staticmethod
    def obtener_unico_por_id(configDB, id_producto):
        ''' Info:
            Dado un id (por ejemplo el MIN(id) que devuelve el
            catálogo), obtiene el producto "único" agregado por
            (nombre, marca).
            Recibe 'configDB' los datos de conexión y 'id_producto'.
            Retorna la fila agregada, o None si no existe.
        '''
        # 1) saco nombre+marca del id
        base = selectDB(
            configDB,
            "SELECT nombre, marca FROM producto WHERE id = %s LIMIT 1",
            (id_producto,)
        )
        if not base:
            return None

        nombre, marca = base[0][0], base[0][1]

        # 2) devuelvo el agregado para ese nombre+marca
        sql = """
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
            WHERE nombre = %s AND marca = %s
            GROUP BY nombre, marca
            LIMIT 1
        """
        res = selectDB(configDB, sql, (nombre, marca))
        return res[0] if res else None

    @staticmethod
    def listar_sabores_por_id(configDB, id_producto):
        ''' Info:
            Obtiene todos los sabores disponibles para el producto
            "único" que comparte el mismo (nombre, marca) que
            'id_producto'.
            Recibe 'configDB' los datos de conexión y 'id_producto'.
            Retorna una lista de filas de un solo campo (el sabor).
        '''
        base = selectDB(
            configDB,
            "SELECT nombre, marca FROM producto WHERE id = %s LIMIT 1",
            (id_producto,)
        )
        if not base:
            return []

        nombre, marca = base[0][0], base[0][1]

        sql = """
            SELECT DISTINCT sabor
            FROM producto
            WHERE nombre = %s AND marca = %s AND sabor IS NOT NULL AND sabor <> ''
            ORDER BY sabor ASC
        """
        return selectDB(configDB, sql, (nombre, marca))
