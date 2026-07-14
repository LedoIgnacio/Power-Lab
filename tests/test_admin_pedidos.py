import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from model import *

def main():
    # 1) listar pedidos (vista admin, con datos del usuario)
    pedidos = listarPedidosAdmin()
    print("PEDIDOS:", len(pedidos))
    if not pedidos:
        return

    # (id, id_usuario, fecha_hora, estado, total, nombre, apellido, email, direccion)
    p = pedidos[0]
    id_pedido = p[0]
    print("PRIMERO:", id_pedido, p[3], p[4], "-", p[5], p[6])

    # 2) ver detalle del pedido
    items = listarItemsXPedidoIds([id_pedido]) or []
    print("DETALLE ITEMS:", len(items))
    for it in items[:5]:
        print(it)

    # 3) cambiar estado (demo: si está en_proceso -> en_envio)
    if p[3] == "en_proceso":
        actualizarEstadoPedido(id_pedido, "en_envio")
        print("CAMBIADO A EN_ENVIO:", id_pedido)
    else:
        print("ESTADO ACTUAL (sin cambios):", p[3])

if __name__ == "__main__":
    main()
