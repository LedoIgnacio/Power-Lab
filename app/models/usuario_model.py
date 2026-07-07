'''### info:
    ACCESO A LOS DATOS: USUARIO
    Gestiona todos los accesos a la información de la tabla 'usuario'
    (login, registro, edición de datos y baja de cuenta).
    Utiliza el módulo '_mysql_db' para acceder a la base de datos.
'''

from app._mysql_db import selectDB, insertDB, updateDB, deleteDB

class UsuarioModel:

    @staticmethod
    def login(configDB, email, password):
        ''' Info:
            Busca un usuario a partir del email y la contraseña.
            Recibe 'configDB' los datos de conexión, 'email' y 'password'.
            Retorna la fila del usuario si es válido, o None si no existe.
        '''
        sql = "SELECT * FROM usuario WHERE email = %s AND pass = %s"
        val = (email, password)
        res = selectDB(configDB, sql, val)
        return res[0] if res else None

    @staticmethod
    def obtener_por_id(configDB, user_id):
        ''' Info:
            Obtiene todos los datos de un usuario a partir de su id.
            Recibe 'configDB' los datos de conexión y 'user_id' el id.
            Retorna la fila del usuario, o None si no existe.
        '''
        sql = """
            SELECT id, nombre, apellido, email, telefono, direccion, pass, tipo_usuario
            FROM usuario
            WHERE id = %s
            LIMIT 1
        """
        res = selectDB(configDB, sql, (user_id,))
        return res[0] if res else None

    @staticmethod
    def crear_usuario(configDB, nombre, apellido, email, telefono, direccion, password, tipo_usuario="usuario"):
        ''' Info:
            Agrega un nuevo usuario (un registro) en la tabla 'usuario'.
            Recibe 'configDB' los datos de conexión y los datos del
            usuario a registrar.
            Retorna la cantidad de filas insertadas (1 si salió bien).
        '''
        sql = """
            INSERT INTO usuario(id, nombre, apellido, email, telefono, direccion, pass, tipo_usuario)
            VALUES (NULL, %s, %s, %s, %s, %s, %s, %s)
        """
        val = (nombre, apellido, email, telefono, direccion, password, tipo_usuario)
        return insertDB(configDB, sql, val)

    @staticmethod
    def actualizar_nombre(configDB, user_id, nombre, apellido):
        ''' Info:
            Actualiza el nombre y el apellido de un usuario.
            Recibe 'configDB' los datos de conexión, 'user_id' el id del
            usuario, y los nuevos 'nombre' y 'apellido'.
            Retorna la cantidad de filas afectadas.
        '''
        sql = "UPDATE usuario SET nombre = %s, apellido = %s WHERE id = %s"
        val = (nombre, apellido, user_id)
        return updateDB(configDB, sql, val)

    @staticmethod
    def actualizar_email(configDB, user_id, email):
        ''' Info:
            Actualiza el email de un usuario.
            Recibe 'configDB' los datos de conexión, 'user_id' el id del
            usuario, y el nuevo 'email'.
            Retorna la cantidad de filas afectadas.
        '''
        sql = "UPDATE usuario SET email = %s WHERE id = %s"
        val = (email, user_id)
        return updateDB(configDB, sql, val)

    @staticmethod
    def actualizar_telefono(configDB, user_id, telefono):
        ''' Info:
            Actualiza el teléfono de un usuario.
            Recibe 'configDB' los datos de conexión, 'user_id' el id del
            usuario, y el nuevo 'telefono'.
            Retorna la cantidad de filas afectadas.
        '''
        sql = "UPDATE usuario SET telefono = %s WHERE id = %s"
        val = (telefono, user_id)
        return updateDB(configDB, sql, val)

    @staticmethod
    def actualizar_contra(configDB, user_id, password):
        ''' Info:
            Actualiza la contraseña de un usuario.
            Recibe 'configDB' los datos de conexión, 'user_id' el id del
            usuario, y la nueva contraseña 'password'.
            Retorna la cantidad de filas afectadas.
        '''
        sql = "UPDATE usuario SET pass = %s WHERE id = %s"
        val = (password, user_id)
        return updateDB(configDB, sql, val)

    @staticmethod
    def eliminar_usuario(configDB, user_id):
        ''' Info:
            Elimina un usuario de la tabla 'usuario'.
            Recibe 'configDB' los datos de conexión y 'user_id' el id del
            usuario a eliminar.
            Retorna la cantidad de filas eliminadas.
        '''
        sql = "DELETE FROM usuario WHERE id = %s"
        val = (user_id,)
        return deleteDB(configDB, sql, val)
