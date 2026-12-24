from app.database import localSession
from app.models.product import reto2
from app.schemas.product import *
from sqlalchemy.orm import Session 
from fastapi import APIRouter, Depends, status, HTTPException
from typing import List
from sqlalchemy.exc import SQLAlchemyError

router = APIRouter()

def get_db():
    db = localSession()
    try:
        yield db
    finally:
        db.close()



#Ruta que devuelve un producto

@router.get('/productos/{id}', response_model=reto2Salida, status_code=status.HTTP_200_OK)

def show_producto(id:int, db:Session = Depends(get_db)):
    try:
        producto = db.query(reto2).filter(reto2.id == id).first()

        if producto is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail='Producto no encontrado')
        return producto

    except SQLAlchemyError:
        raise HTTPException(status_code=500,detail='Error al consultar el producto')



#Ruta que devuelve todos los productos
@router.get('/productos', response_model=List[reto2Salida], status_code=status.HTTP_200_OK)

def show_productos_all(db: Session = Depends(get_db)):
    try:
        productos = db.query(reto2).all()
        if len(productos) == 0:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='La lista de productos está vacia')
        return productos 
    except SQLAlchemyError:
        raise HTTPException(status_code=500,detail='Error al consultar los productos')




# Crear productos 
@router.post('/productos',response_model= reto2Entrada_Create, status_code=status.HTTP_201_CREATED)
def add_product(producto:reto2Entrada_Create,db: Session = Depends(get_db)):
    try:
        existente = db.query(reto2).filter(
            reto2.nombre == producto.nombre
        ).first()

        if existente:
            raise HTTPException(
                status_code=409,
                detail="El nombre del producto ya existe"
            )

        nuevo_producto = reto2(**producto.model_dump())

        db.add(nuevo_producto)
        db.commit()
        db.refresh(nuevo_producto)
        return nuevo_producto
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error al registrar el producto"
        )



#Actualizar producto con id

@router.put("/productos/{id}", response_model=reto2Entrada_Create)
def actualizar_producto(id: int, producto: reto2Entrada_Create, db: Session = Depends(get_db)): 
    try:
        producto_db = db.query(reto2).filter(reto2.id == id).first()

        if not producto_db:
            raise HTTPException(
                status_code=404,
                detail="Producto no encontrado"
            )

        existente = db.query(reto2).filter(reto2.nombre == producto.nombre, reto2.nombre != producto.nombre).first()

        if existente:
            raise HTTPException(
                status_code=409,
                detail="El nombre del producto ya existe"
            )

        datos = producto.model_dump()

        for campo, valor in datos.items():
            setattr(producto_db, campo, valor)

        db.commit()
        db.refresh(producto_db)

        return producto_db
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error al actualizar el producto"
        )

@router.delete('/productos/{id}')

def eliminar_producto(id: int,db: Session = Depends(get_db)):
    try:
        producto_db = db.query(reto2).filter(reto2.id == id).first()

        if not producto_db:
            raise HTTPException(
                status_code=404,
                detail="Producto no encontrado"
            )

        db.delete(producto_db)
        db.commit()

        return {"mensaje": "Producto eliminado correctamente", "nombre": producto_db.nombre}

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error al eliminar el producto"
        )