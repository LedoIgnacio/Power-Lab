import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app.config_db import POWERLAB_DB
from app.models.usuario_model import UsuarioModel
from app.models.producto_model import ProductoModel
from app.models.pedido_model import PedidoModel

def main():
    # Simula lo que hace pedido_finalizar_post: login -> crear pedido -> crear detalle

    user = UsuarioModel.login(POWERLAB_DB, "ignacioledo@uca.edu.ar", "1234")
    if not user:
        print("LOGIN FAIL")
        return
    id_usuario = user[0]
    print("USUARIO ID:", id_usuario)

    p = ProductoModel.obtener_unico_por_id(POWERLAB_DB, 1)
    if not p:
        print("NO EXISTE PRODUCTO ID 1")
        return

    id_producto = p[0]
    precio = p[4]
    cantidad = 2
    total = precio * cantidad

    PedidoModel.crear_pedido(POWERLAB_DB, id_usuario, "no_pagado", total)

    id_pedido = PedidoModel.obtener_ultimo_pedido_id_usuario(POWERLAB_DB, id_usuario)
    if not id_pedido:
        print("NO SE PUDO CREAR EL PEDIDO")
        return
    print("PEDIDO CREADO:", id_pedido)

    PedidoModel.crear_detalle(POWERLAB_DB, id_pedido, id_producto, cantidad, precio)
    print("DETALLE AGREGADO:", id_producto, "x", cantidad)

    # Mis compras: el pedido tiene que aparecer
    pedidos = PedidoModel.listar_pedidos_por_usuario(POWERLAB_DB, id_usuario) or []
    print("MIS COMPRAS:", len(pedidos))

    items = PedidoModel.listar_items_por_pedido_ids(POWERLAB_DB, [id_pedido]) or []
    print("ITEMS DEL PEDIDO:", len(items))
    for it in items:
        # (id_pedido, id_producto, cantidad, precio_uni, nombre, descripcion, imagen, sabor)
        print(it)

if __name__ == "__main__":
    main()
