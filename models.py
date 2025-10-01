"""
Modelos de base de datos para el Sistema de Ventas
"""
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime

class Usuario(Base):
    """Modelo para usuarios del sistema"""
    __tablename__ = "usuarios"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    correo = Column(String(100), unique=True, nullable=False, index=True)
    password = Column(String(100), nullable=False)
    
    def __repr__(self):
        return f"<Usuario(id={self.id}, nombre='{self.nombre}', correo='{self.correo}')>"

class Cliente(Base):
    """Modelo para clientes"""
    __tablename__ = "clientes"
    
    id = Column(Integer, primary_key=True, index=True)
    dni = Column(Integer, unique=True, nullable=False, index=True)
    nombre = Column(String(100), nullable=False)
    telefono = Column(Integer, nullable=False)
    direccion = Column(String(200))
    razon_social = Column(String(200))
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relación con ventas
    ventas = relationship("Venta", back_populates="cliente")
    
    def __repr__(self):
        return f"<Cliente(id={self.id}, nombre='{self.nombre}', dni={self.dni})>"

class Proveedor(Base):
    """Modelo para proveedores"""
    __tablename__ = "proveedores"
    
    id = Column(Integer, primary_key=True, index=True)
    ruc = Column(String(11), unique=True, nullable=False, index=True)
    nombre = Column(String(100), nullable=False)
    telefono = Column(Integer, nullable=False)
    direccion = Column(String(200))
    razon_social = Column(String(200))
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relación con productos
    productos = relationship("Producto", back_populates="proveedor")
    
    def __repr__(self):
        return f"<Proveedor(id={self.id}, nombre='{self.nombre}', ruc='{self.ruc}')>"

class Producto(Base):
    """Modelo para productos"""
    __tablename__ = "productos"
    
    id = Column(Integer, primary_key=True, index=True)
    codigo = Column(String(20), unique=True, nullable=False, index=True)
    descripcion = Column(String(200), nullable=False)
    stock = Column(Integer, default=0)
    precio = Column(Float, nullable=False)
    proveedor_id = Column(Integer, ForeignKey("proveedores.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relación con proveedor
    proveedor = relationship("Proveedor", back_populates="productos")
    
    # Relación con detalles de venta
    detalles_venta = relationship("DetalleVenta", back_populates="producto")
    
    def __repr__(self):
        return f"<Producto(id={self.id}, codigo='{self.codigo}', descripcion='{self.descripcion}')>"

class Venta(Base):
    """Modelo para ventas"""
    __tablename__ = "ventas"
    
    id = Column(Integer, primary_key=True, index=True)
    cliente_id = Column(Integer, ForeignKey("clientes.id"))
    usuario_id = Column(Integer, ForeignKey("usuarios.id"))
    total = Column(Float, nullable=False)
    fecha = Column(DateTime, default=datetime.utcnow)
    estado = Column(String(20), default="completada")  # completada, cancelada
    
    # Relaciones
    cliente = relationship("Cliente", back_populates="ventas")
    usuario = relationship("Usuario")
    detalles = relationship("DetalleVenta", back_populates="venta")
    
    def __repr__(self):
        return f"<Venta(id={self.id}, total={self.total}, fecha='{self.fecha}')>"

class DetalleVenta(Base):
    """Modelo para detalles de venta"""
    __tablename__ = "detalles_venta"
    
    id = Column(Integer, primary_key=True, index=True)
    venta_id = Column(Integer, ForeignKey("ventas.id"))
    producto_id = Column(Integer, ForeignKey("productos.id"))
    cantidad = Column(Integer, nullable=False)
    precio_unitario = Column(Float, nullable=False)
    subtotal = Column(Float, nullable=False)
    
    # Relaciones
    venta = relationship("Venta", back_populates="detalles")
    producto = relationship("Producto", back_populates="detalles_venta")
    
    def __repr__(self):
        return f"<DetalleVenta(id={self.id}, cantidad={self.cantidad}, subtotal={self.subtotal})>"

class Empresa(Base):
    """Modelo para datos de la empresa"""
    __tablename__ = "empresa"
    
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(200), nullable=False)
    ruc = Column(String(11), unique=True, nullable=False)
    direccion = Column(String(300))
    telefono = Column(String(20))
    razon_social = Column(String(200))
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Empresa(id={self.id}, nombre='{self.nombre}', ruc='{self.ruc}')>"
