def individual_serial(articulos) -> dict:
    return{
        "id": str(articulos["_id"]),
        "codigo": str(articulos["codigo"]),
        "descripcion": articulos["descripcion"],
        "cod_familia": articulos["cod_familia"],
        "familia": articulos["familia"],
        "stock": articulos["stock"],
        "precio":str(articulos["precio"]),
        "impuesto":articulos["impuesto"],
        "comentario": articulos["comentario"]
    }

def list_serial(articulos) -> list:
    return[individual_serial(articulo) for articulo in articulos] 

def individual_familias(familias) -> dict:
    return{
        "id": str(familias["_id"]),
        "codigo": str(familias["codigo"]),
        "descripcion": familias["descripcion"]
    }

def list_familias(familias) -> list:
    return[individual_familias(familia) for familia in familias] 