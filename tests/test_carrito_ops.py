import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from controller import _cart_totals

def main():
    # simula las mismas operaciones que /api/cart/update y /api/cart/remove
    # hacen sobre el dict de carrito guardado en sesión

    cart = {
        "1:vainilla": {
            "key": "1:vainilla",
            "producto_id": 1,
            "sabor": "vainilla",
            "nombre": "Whey Protein",
            "marca": "Ena",
            "precio": 38900,
            "imagen": "/static/img/productos/WheyProtein.jpg",
            "cantidad": 1
        }
    }

    # inc
    cart["1:vainilla"]["cantidad"] += 1
    items, total, count = _cart_totals(cart)
    print("INC -> cantidad:", cart["1:vainilla"]["cantidad"], "count:", count)

    # set a 5
    cart["1:vainilla"]["cantidad"] = 5
    items, total, count = _cart_totals(cart)
    print("SET 5 -> cantidad:", cart["1:vainilla"]["cantidad"], "total:", total)

    # dec hasta llegar a 0 -> se elimina
    cart["1:vainilla"]["cantidad"] -= 1
    if cart["1:vainilla"]["cantidad"] <= 0:
        cart.pop("1:vainilla", None)
    items, total, count = _cart_totals(cart)
    print("DEC a 4 -> items:", len(items), "count:", count)

    # remove directo
    cart["1:vainilla"] = {
        "key": "1:vainilla", "producto_id": 1, "sabor": "vainilla",
        "nombre": "Whey Protein", "marca": "Ena", "precio": 38900,
        "imagen": "/static/img/productos/WheyProtein.jpg", "cantidad": 3
    }
    cart.pop("1:vainilla", None)
    items, total, count = _cart_totals(cart)
    print("REMOVE -> items:", len(items), "total:", total, "count:", count)

if __name__ == "__main__":
    main()
