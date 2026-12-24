from fastapi import FastAPI
from app.database import engine
from app.models import product
#from app.models.product import reto2
from app.routes.products import router


#Ejecuta creacion de modelo en BD 
product.Base.metadata.create_all(bind=engine)

app = FastAPI(title="API RESTful de Inventario", description="Gestión de productos e inventario",version="1.0.0")

app.include_router(router)

@app.get("/")



def main():
    return{"mensaje": "API de inventario funcionando"}