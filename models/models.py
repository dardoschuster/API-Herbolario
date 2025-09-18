from pydantic import BaseModel

class articulos(BaseModel):
    codigo: str
    descripcion: str
    cod_familia: int
    familia:str
    stock: int
    precio: float
    impuesto: int
    comentario: str

class familias(BaseModel):
    codigo: int
    descripcion: str
    