# app/models/usuario_model.py

from app._mysql_db import selectDB, insertDB, updateDB, deleteDB

class UsuarioModel:

    @staticmethod
    def login(configDB, email, password):
        sql = "SELECT * FROM usuario WHERE email = %s AND pass = %s"
        val = (email, password)
        res = selectDB(configDB, sql, val)
        return res[0] if res else None

    @staticmethod
    def obtener_por_id(configDB, user_id):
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
        sql = """
            INSERT INTO usuario(id, nombre, apellido, email, telefono, direccion, pass, tipo_usuario)
            VALUES (NULL, %s, %s, %s, %s, %s, %s, %s)
        """
        val = (nombre, apellido, email, telefono, direccion, password, tipo_usuario)
        return insertDB(configDB, sql, val)

    @staticmethod
    def actualizar_nombre(configDB, user_id, nombre, apellido):
        sql = "UPDATE usuario SET nombre = %s, apellido = %s WHERE id = %s"
        val = (nombre, apellido, user_id)
        return updateDB(configDB, sql, val)

    @staticmethod
    def actualizar_email(configDB, user_id, email):
        sql = "UPDATE usuario SET email = %s WHERE id = %s"
        val = (email, user_id)
        return updateDB(configDB, sql, val)

    @staticmethod
    def actualizar_telefono(configDB, user_id, telefono):
        sql = "UPDATE usuario SET telefono = %s WHERE id = %s"
        val = (telefono, user_id)
        return updateDB(configDB, sql, val)

    @staticmethod
    def actualizar_contra(configDB, user_id, password):
        sql = "UPDATE usuario SET pass = %s WHERE id = %s"
        val = (password, user_id)
        return updateDB(configDB, sql, val)

    @staticmethod
    def eliminar_usuario(configDB, user_id):
        sql = "DELETE FROM usuario WHERE id = %s"
        val = (user_id,)
        return deleteDB(configDB, sql, val)