import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from model import *

def main():
    # Simula lo que hace pedido_finalizar_post: login -> crear pedido -> crear detalle

    user = obtenerUsuarioXEmailPass("ignacioledo@uca.edu.ar", "1234")
    if not user:
        print("LOGIN FAIL")
        return
    id_usuario = user[0]
    print("USUARIO ID:", id_usuario)

    p = obtenerProductoUnicoXId(1)
    if not p:
        print("NO EXISTE PRODUCTO ID 1")
        return

    id_producto = p[0]
    precio = p[4]
    cantidad = 2
    total = precio * cantidad

    crearPedido(id_usuario, "no_pagado", total)

    id_pedido = obtenerUltimoPedidoIdXUsuario(id_usuario)
    if not id_pedido:
        print("NO SE PUDO CREAR EL PEDIDO")
        return
    print("PEDIDO CREADO:", id_pedido)

    crearDetalle(id_pedido, id_producto, cantidad, precio)
    print("DETALLE AGREGADO:", id_producto, "x", cantidad)

    # Mis compras: el pedido tiene que aparecer
    pedidos = listarPedidosXUsuario(id_usuario) or []
    print("MIS COMPRAS:", len(pedidos))

    items = listarItemsXPedidoIds([id_pedido]) or []
    print("ITEMS DEL PEDIDO:", len(items))
    for it in items:
        # (id_pedido, id_producto, cantidad, precio_uni, nombre, descripcion, imagen, sabor)
        print(it)

if __name__ == "__main__":
    main()
