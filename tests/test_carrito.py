import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from controller import _cart_totals

def main():
    # el carrito real vive en la sesión de Flask (dict de key -> item),
    # acá lo simulamos para probar el cálculo de totales/contador

    # carrito vacío
    items, total, count = _cart_totals({})
    print("VACIO -> items:", len(items), "total:", total, "count:", count)

    # carrito con un producto
    cart = {
        "5:chocolate": {
            "key": "5:chocolate",
            "producto_id": 5,
            "sabor": "chocolate",
            "nombre": "Whey X Pro",
            "marca": "Ena",
            "precio": 45900,
            "imagen": "/static/img/productos/WheyXpro.jpg",
            "cantidad": 2
        }
    }
    items, total, count = _cart_totals(cart)
    print("1 ITEM x2 -> items:", len(items), "total:", total, "count:", count)

    # carrito con dos productos distintos
    cart["8:neutro"] = {
        "key": "8:neutro",
        "producto_id": 8,
        "sabor": "neutro",
        "nombre": "Creatina Micronizada",
        "marca": "Ena",
        "precio": 38000,
        "imagen": "/static/img/productos/EnaCreatina.jpg",
        "cantidad": 1
    }
    items, total, count = _cart_totals(cart)
    print("2 ITEMS -> items:", len(items), "total:", total, "count:", count)

if __name__ == "__main__":
    main()
