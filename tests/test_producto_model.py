import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from model import *

def main():
    todos = listarProductos()
    print("TODOS:", len(todos))

    creatina = listarProductosXCategoria("creatina")
    print("CREATINA:", len(creatina))

    ena = listarProductosUnicos(marca="ena")
    print("ENA:", len(ena))

    p1 = obtenerProductoXId(1)
    print("ID 1:", p1[1] if p1 else None)

    unico = obtenerProductoUnicoXId(1)
    print("UNICO ID 1:", unico[1] if unico else None)

    sabores = listarSaboresXId(1)
    print("SABORES ID 1:", [s[0] for s in sabores] if sabores else [])

if __name__ == "__main__":
    main()
