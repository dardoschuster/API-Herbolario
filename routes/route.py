from fastapi import APIRouter, Query
from models.models import articulos
from models.models import familias
from config.database import coleccion_articulos
from config.database import coleccion_familias
from schema.schemas import list_serial
from schema.schemas import list_familias
import math

from bson import ObjectId

router = APIRouter()

#Aqui hacemos el metodo get

@router.get("/")
async def get_articulos(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1),
    familia: int = Query(None, description="Filtrar por familia (numérico)")
):
    filtro = {}
    if familia is not None:
        filtro["cod_familia"] = familia  # Ahora numerico

    total_registros = coleccion_articulos.count_documents(filtro)
    total_paginas = math.ceil(total_registros / page_size)
    skip = (page - 1) * page_size

    articulos = list_serial(
        coleccion_articulos.find(filtro).skip(skip).limit(page_size)
    )
    familias = list_familias(
        coleccion_familias.find()
    )

    return {
        "pagina": page,
        "tamano_pagina": page_size,
        "total_paginas": total_paginas,
        "total_registros": total_registros,
        "articulos": articulos,
        "familias":familias
    }

