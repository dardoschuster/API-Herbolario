from pymongo import MongoClient
client = MongoClient("mongodb+srv://dardo:Ds276846@cluster0.aycnp.gcp.mongodb.net")

db= client.kfc

coleccion_articulos = db["articulos_totales"]
coleccion_familias = db["familias"]