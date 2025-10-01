"""
Clases DAO (Data Access Object) para el Sistema de Ventas
"""
from sqlalchemy.orm import Session
from models import Cliente, Proveedor, Producto, Venta, DetalleVenta, Empresa
from database import SessionLocal
from typing import List, Optional
from datetime import datetime

class ClienteDAO:
    """DAO para gestión de clientes"""
    
    def __init__(self):
        self.db = SessionLocal()
    
    def __del__(self):
        if hasattr(self, 'db'):
            self.db.close()
    
    def listar_clientes(self) -> List[Cliente]:
        """Listar todos los clientes"""
        try:
            return self.db.query(Cliente).all()
        except Exception as e:
            print(f"Error al listar clientes: {e}")
            return []
    
    def obtener_cliente_por_id(self, cliente_id: int) -> Optional[Cliente]:
        """Obtener cliente por ID"""
        try:
            return self.db.query(Cliente).filter(Cliente.id == cliente_id).first()
        except Exception as e:
            print(f"Error al obtener cliente: {e}")
            return None
    
    def registrar_cliente(self, cliente: Cliente) -> bool:
        """Registrar nuevo cliente"""
        try:
            self.db.add(cliente)
            self.db.commit()
            return True
        except Exception as e:
            print(f"Error al registrar cliente: {e}")
            self.db.rollback()
            return False
    
    def modificar_cliente(self, cliente: Cliente) -> bool:
        """Modificar cliente existente"""
        try:
            self.db.merge(cliente)
            self.db.commit()
            return True
        except Exception as e:
            print(f"Error al modificar cliente: {e}")
            self.db.rollback()
            return False
    
    def eliminar_cliente(self, cliente_id: int) -> bool:
        """Eliminar cliente"""
        try:
            cliente = self.db.query(Cliente).filter(Cliente.id == cliente_id).first()
            if cliente:
                self.db.delete(cliente)
                self.db.commit()
                return True
            return False
        except Exception as e:
            print(f"Error al eliminar cliente: {e}")
            self.db.rollback()
            return False
    
    def obtener_cliente_por_dni(self, dni: int) -> Optional[Cliente]:
        """Obtener cliente por DNI"""
        try:
            return self.db.query(Cliente).filter(Cliente.dni == dni).first()
        except Exception as e:
            print(f"Error al obtener cliente por DNI: {e}")
            return None

class ProveedorDAO:
    """DAO para gestión de proveedores"""
    
    def __init__(self):
        self.db = SessionLocal()
    
    def __del__(self):
        if hasattr(self, 'db'):
            self.db.close()
    
    def listar_proveedores(self) -> List[Proveedor]:
        """Listar todos los proveedores"""
        try:
            return self.db.query(Proveedor).all()
        except Exception as e:
            print(f"Error al listar proveedores: {e}")
            return []
    
    def obtener_proveedor_por_id(self, proveedor_id: int) -> Optional[Proveedor]:
        """Obtener proveedor por ID"""
        try:
            return self.db.query(Proveedor).filter(Proveedor.id == proveedor_id).first()
        except Exception as e:
            print(f"Error al obtener proveedor: {e}")
            return None
    
    def registrar_proveedor(self, proveedor: Proveedor) -> bool:
        """Registrar nuevo proveedor"""
        try:
            self.db.add(proveedor)
            self.db.commit()
            return True
        except Exception as e:
            print(f"Error al registrar proveedor: {e}")
            self.db.rollback()
            return False
    
    def modificar_proveedor(self, proveedor: Proveedor) -> bool:
        """Modificar proveedor existente"""
        try:
            self.db.merge(proveedor)
            self.db.commit()
            return True
        except Exception as e:
            print(f"Error al modificar proveedor: {e}")
            self.db.rollback()
            return False
    
    def eliminar_proveedor(self, proveedor_id: int) -> bool:
        """Eliminar proveedor"""
        try:
            proveedor = self.db.query(Proveedor).filter(Proveedor.id == proveedor_id).first()
            if proveedor:
                self.db.delete(proveedor)
                self.db.commit()
                return True
            return False
        except Exception as e:
            print(f"Error al eliminar proveedor: {e}")
            self.db.rollback()
            return False
    
    def obtener_proveedor_por_ruc(self, ruc: str) -> Optional[Proveedor]:
        """Obtener proveedor por RUC"""
        try:
            return self.db.query(Proveedor).filter(Proveedor.ruc == ruc).first()
        except Exception as e:
            print(f"Error al obtener proveedor por RUC: {e}")
            return None

class ProductoDAO:
    """DAO para gestión de productos"""
    
    def __init__(self):
        self.db = SessionLocal()
    
    def __del__(self):
        if hasattr(self, 'db'):
            self.db.close()
    
    def listar_productos(self) -> List[Producto]:
        """Listar todos los productos"""
        try:
            return self.db.query(Producto).all()
        except Exception as e:
            print(f"Error al listar productos: {e}")
            return []
    
    def obtener_producto_por_id(self, producto_id: int) -> Optional[Producto]:
        """Obtener producto por ID"""
        try:
            return self.db.query(Producto).filter(Producto.id == producto_id).first()
        except Exception as e:
            print(f"Error al obtener producto: {e}")
            return None
    
    def obtener_producto_por_codigo(self, codigo: str) -> Optional[Producto]:
        """Obtener producto por código"""
        try:
            return self.db.query(Producto).filter(Producto.codigo == codigo).first()
        except Exception as e:
            print(f"Error al obtener producto por código: {e}")
            return None
    
    def registrar_producto(self, producto: Producto) -> bool:
        """Registrar nuevo producto"""
        try:
            self.db.add(producto)
            self.db.commit()
            return True
        except Exception as e:
            print(f"Error al registrar producto: {e}")
            self.db.rollback()
            return False
    
    def modificar_producto(self, producto: Producto) -> bool:
        """Modificar producto existente"""
        try:
            self.db.merge(producto)
            self.db.commit()
            return True
        except Exception as e:
            print(f"Error al modificar producto: {e}")
            self.db.rollback()
            return False
    
    def eliminar_producto(self, producto_id: int) -> bool:
        """Eliminar producto"""
        try:
            producto = self.db.query(Producto).filter(Producto.id == producto_id).first()
            if producto:
                self.db.delete(producto)
                self.db.commit()
                return True
            return False
        except Exception as e:
            print(f"Error al eliminar producto: {e}")
            self.db.rollback()
            return False
    
    def actualizar_stock(self, producto_id: int, cantidad: int) -> bool:
        """Actualizar stock del producto"""
        try:
            producto = self.db.query(Producto).filter(Producto.id == producto_id).first()
            if producto:
                producto.stock += cantidad
                self.db.commit()
                return True
            return False
        except Exception as e:
            print(f"Error al actualizar stock: {e}")
            self.db.rollback()
            return False

class VentaDAO:
    """DAO para gestión de ventas"""
    
    def __init__(self):
        self.db = SessionLocal()
    
    def __del__(self):
        if hasattr(self, 'db'):
            self.db.close()
    
    def listar_ventas(self) -> List[Venta]:
        """Listar todas las ventas"""
        try:
            return self.db.query(Venta).all()
        except Exception as e:
            print(f"Error al listar ventas: {e}")
            return []
    
    def obtener_venta_por_id(self, venta_id: int) -> Optional[Venta]:
        """Obtener venta por ID"""
        try:
            return self.db.query(Venta).filter(Venta.id == venta_id).first()
        except Exception as e:
            print(f"Error al obtener venta: {e}")
            return None
    
    def registrar_venta(self, venta: Venta) -> int:
        """Registrar nueva venta y retornar el ID"""
        try:
            self.db.add(venta)
            self.db.flush()  # Para obtener el ID
            venta_id = venta.id
            self.db.commit()
            return venta_id
        except Exception as e:
            print(f"Error al registrar venta: {e}")
            self.db.rollback()
            return 0
    
    def registrar_detalle_venta(self, detalle: DetalleVenta) -> bool:
        """Registrar detalle de venta"""
        try:
            self.db.add(detalle)
            self.db.commit()
            return True
        except Exception as e:
            print(f"Error al registrar detalle de venta: {e}")
            self.db.rollback()
            return False
    
    def obtener_ventas_por_fecha(self, fecha_inicio: datetime, fecha_fin: datetime) -> List[Venta]:
        """Obtener ventas por rango de fechas"""
        try:
            return self.db.query(Venta).filter(
                Venta.fecha >= fecha_inicio,
                Venta.fecha <= fecha_fin
            ).all()
        except Exception as e:
            print(f"Error al obtener ventas por fecha: {e}")
            return []

class EmpresaDAO:
    """DAO para gestión de datos de la empresa"""
    
    def __init__(self):
        self.db = SessionLocal()
    
    def __del__(self):
        if hasattr(self, 'db'):
            self.db.close()
    
    def obtener_datos_empresa(self) -> Optional[Empresa]:
        """Obtener datos de la empresa"""
        try:
            return self.db.query(Empresa).first()
        except Exception as e:
            print(f"Error al obtener datos de empresa: {e}")
            return None
    
    def actualizar_datos_empresa(self, empresa: Empresa) -> bool:
        """Actualizar datos de la empresa"""
        try:
            existing = self.db.query(Empresa).first()
            if existing:
                existing.nombre = empresa.nombre
                existing.ruc = empresa.ruc
                existing.direccion = empresa.direccion
                existing.telefono = empresa.telefono
                existing.razon_social = empresa.razon_social
                existing.updated_at = datetime.utcnow()
            else:
                self.db.add(empresa)
            self.db.commit()
            return True
        except Exception as e:
            print(f"Error al actualizar datos de empresa: {e}")
            self.db.rollback()
            return False
