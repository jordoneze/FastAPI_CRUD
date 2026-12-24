from pydantic import BaseModel, Field
from typing import Optional
from decimal import Decimal
from datetime import datetime

class reto2Entrada_Create(BaseModel): #Validaciones
    nombre : str = Field(...,min_length=1, max_length=100)
    descripcion: Optional[str]=None
    precio: Decimal = Field(..., gt=0, max_digits=10, decimal_places=2)
    stock: int =Field(..., ge=0)
    categoria: Optional[str]= Field(default=None, max_length=50)
    activo: bool = True
'''
class reto2Entrada_Update(BaseModel): #Validaciones
    nombre : str = Field(...,min_length=1, max_length=100)
    descripcion: Optional[str]=None
    precio: Decimal = Field(..., gt=0, max_digits=10, decimal_places=2)
    stock: int =Field(..., ge=0)
    categoria: Optional[str]= Field(default=None, max_length=50)
    activo bool = True
'''
class reto2Salida(BaseModel):
    id: int
    nombre: str
    descripcion: Optional[str]
    precio: Decimal
    stock: int
    categoria: Optional[str]
    activo: bool
    fecha_creacion: datetime
    fecha_actualizacion: Optional[datetime]