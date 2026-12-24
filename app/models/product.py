from app.database import Base
from sqlalchemy  import Column, Integer, String, Text, Boolean, DateTime, Numeric, UniqueConstraint, func

class reto2(Base):
    __tablename__='Productos'
    id = Column(Integer, primary_key=True, index=True) #Autoincremental
    nombre = Column(String(200), nullable=False, unique=True) #Falta unico
    descripcion = Column(Text, nullable=True)#TEXT
    precio = Column(Numeric(10,2),nullable= False) #(obligatorio, > 0)
    stock= Column(Integer, nullable=False) #INT (obligatorio, ≥ 0)
    categoria=Column(String(50), nullable=True)#: VARCHAR(50)
    activo = Column(Boolean, default=True, nullable=False)
    fecha_creacion=Column(DateTime(timezone=True),server_default=func.now())
    fecha_actualizacion=Column(DateTime(timezone=True),onupdate=func.now())