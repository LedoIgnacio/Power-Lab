import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app.config_db import POWERLAB_DB
from app.models.producto_model import ProductoModel

def main():
    todos = ProductoModel.listar_todos(POWERLAB_DB)
    print("TODOS:", len(todos))

    creatina = ProductoModel.listar_por_categoria(POWERLAB_DB, "creatina")
    print("CREATINA:", len(creatina))

    ena = ProductoModel.listar_unicos(POWERLAB_DB, marca="ena")
    print("ENA:", len(ena))

    p1 = ProductoModel.obtener_por_id(POWERLAB_DB, 1)
    print("ID 1:", p1[1] if p1 else None)

    unico = ProductoModel.obtener_unico_por_id(POWERLAB_DB, 1)
    print("UNICO ID 1:", unico[1] if unico else None)

    sabores = ProductoModel.listar_sabores_por_id(POWERLAB_DB, 1)
    print("SABORES ID 1:", [s[0] for s in sabores] if sabores else [])

if __name__ == "__main__":
    main()
