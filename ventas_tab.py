"""
Pestaña de Ventas del Sistema
"""
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from dao import ClienteDAO, ProductoDAO, VentaDAO
from models import Venta, DetalleVenta

class VentasTab:
    """Pestaña para gestionar ventas"""
    
    def __init__(self, parent, usuario):
        self.parent = parent
        self.usuario = usuario
        self.frame = tk.Frame(parent)
        self.setup_widgets()
        
        # DAOs
        self.cliente_dao = ClienteDAO()
        self.producto_dao = ProductoDAO()
        self.venta_dao = VentaDAO()
        
        # Variables para la venta actual
        self.carrito = []  # Lista de productos en el carrito
        self.total_venta = 0.0
        self.cliente_actual = None
        
    def setup_widgets(self):
        """Configurar los widgets de la pestaña"""
        # Frame principal
        main_frame = tk.Frame(self.frame, bg='white')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Crear secciones
        self.create_product_section(main_frame)
        self.create_cart_section(main_frame)
        self.create_customer_section(main_frame)
        self.create_total_section(main_frame)
    
    def create_product_section(self, parent):
        """Crear sección de selección de productos"""
        # Frame para productos
        product_frame = tk.LabelFrame(parent, text="Seleccionar Producto", 
                                     font=("Arial", 12, "bold"), bg='white')
        product_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Campos de producto
        fields_frame = tk.Frame(product_frame, bg='white')
        fields_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Código
        tk.Label(fields_frame, text="Código:", font=("Arial", 10, "bold"), bg='white').grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.codigo_entry = tk.Entry(fields_frame, width=10)
        self.codigo_entry.grid(row=0, column=1, padx=(0, 20))
        self.codigo_entry.bind('<Return>', lambda e: self.buscar_producto())
        
        # Descripción
        tk.Label(fields_frame, text="Descripción:", font=("Arial", 10, "bold"), bg='white').grid(row=0, column=2, sticky=tk.W, padx=(0, 5))
        self.descripcion_entry = tk.Entry(fields_frame, width=20, state='readonly')
        self.descripcion_entry.grid(row=0, column=3, padx=(0, 20))
        
        # Cantidad
        tk.Label(fields_frame, text="Cantidad:", font=("Arial", 10, "bold"), bg='white').grid(row=1, column=0, sticky=tk.W, padx=(0, 5), pady=(10, 0))
        self.cantidad_entry = tk.Entry(fields_frame, width=10)
        self.cantidad_entry.grid(row=1, column=1, padx=(0, 20), pady=(10, 0))
        self.cantidad_entry.insert(0, "1")
        
        # Precio
        tk.Label(fields_frame, text="Precio:", font=("Arial", 10, "bold"), bg='white').grid(row=1, column=2, sticky=tk.W, padx=(0, 5), pady=(10, 0))
        self.precio_entry = tk.Entry(fields_frame, width=15, state='readonly')
        self.precio_entry.grid(row=1, column=3, padx=(0, 20), pady=(10, 0))
        
        # Stock
        tk.Label(fields_frame, text="Stock:", font=("Arial", 10, "bold"), bg='white').grid(row=2, column=0, sticky=tk.W, padx=(0, 5), pady=(10, 0))
        self.stock_entry = tk.Entry(fields_frame, width=10, state='readonly')
        self.stock_entry.grid(row=2, column=1, padx=(0, 20), pady=(10, 0))
        
        # Botones
        buttons_frame = tk.Frame(product_frame, bg='white')
        buttons_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        tk.Button(buttons_frame, text="Buscar", command=self.buscar_producto, 
                 bg='#007bff', fg='white', font=("Arial", 10, "bold")).pack(side=tk.LEFT, padx=(0, 10))
        
        tk.Button(buttons_frame, text="Agregar al Carrito", command=self.agregar_al_carrito, 
                 bg='#28a745', fg='white', font=("Arial", 10, "bold")).pack(side=tk.LEFT, padx=(0, 10))
        
        tk.Button(buttons_frame, text="Eliminar", command=self.eliminar_del_carrito, 
                 bg='#dc3545', fg='white', font=("Arial", 10, "bold")).pack(side=tk.LEFT)
    
    def create_cart_section(self, parent):
        """Crear sección del carrito de compras"""
        cart_frame = tk.LabelFrame(parent, text="Carrito de Compras", 
                                  font=("Arial", 12, "bold"), bg='white')
        cart_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Treeview para el carrito
        columns = ("Código", "Descripción", "Cantidad", "Precio", "Subtotal")
        self.cart_tree = ttk.Treeview(cart_frame, columns=columns, show="headings", height=8)
        
        # Configurar columnas
        for col in columns:
            self.cart_tree.heading(col, text=col)
            self.cart_tree.column(col, width=120, anchor=tk.CENTER)
        
        # Scrollbar para el carrito
        cart_scrollbar = ttk.Scrollbar(cart_frame, orient=tk.VERTICAL, command=self.cart_tree.yview)
        self.cart_tree.configure(yscrollcommand=cart_scrollbar.set)
        
        # Pack del carrito
        self.cart_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0), pady=10)
        cart_scrollbar.pack(side=tk.RIGHT, fill=tk.Y, padx=(0, 10), pady=10)
    
    def create_customer_section(self, parent):
        """Crear sección de datos del cliente"""
        customer_frame = tk.LabelFrame(parent, text="Datos del Cliente", 
                                      font=("Arial", 12, "bold"), bg='white')
        customer_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Campos del cliente
        fields_frame = tk.Frame(customer_frame, bg='white')
        fields_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # DNI/RUC
        tk.Label(fields_frame, text="DNI/RUC:", font=("Arial", 10, "bold"), bg='white').grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.dni_entry = tk.Entry(fields_frame, width=15)
        self.dni_entry.grid(row=0, column=1, padx=(0, 20))
        self.dni_entry.bind('<Return>', lambda e: self.buscar_cliente())
        
        # Nombre
        tk.Label(fields_frame, text="Nombre:", font=("Arial", 10, "bold"), bg='white').grid(row=0, column=2, sticky=tk.W, padx=(0, 5))
        self.nombre_entry = tk.Entry(fields_frame, width=25, state='readonly')
        self.nombre_entry.grid(row=0, column=3, padx=(0, 20))
        
        # Teléfono
        tk.Label(fields_frame, text="Teléfono:", font=("Arial", 10, "bold"), bg='white').grid(row=1, column=0, sticky=tk.W, padx=(0, 5), pady=(10, 0))
        self.telefono_entry = tk.Entry(fields_frame, width=15, state='readonly')
        self.telefono_entry.grid(row=1, column=1, padx=(0, 20), pady=(10, 0))
        
        # Dirección
        tk.Label(fields_frame, text="Dirección:", font=("Arial", 10, "bold"), bg='white').grid(row=1, column=2, sticky=tk.W, padx=(0, 5), pady=(10, 0))
        self.direccion_entry = tk.Entry(fields_frame, width=25, state='readonly')
        self.direccion_entry.grid(row=1, column=3, padx=(0, 20), pady=(10, 0))
        
        # Razón Social
        tk.Label(fields_frame, text="Razón Social:", font=("Arial", 10, "bold"), bg='white').grid(row=2, column=0, sticky=tk.W, padx=(0, 5), pady=(10, 0))
        self.razon_entry = tk.Entry(fields_frame, width=25, state='readonly')
        self.razon_entry.grid(row=2, column=1, padx=(0, 20), pady=(10, 0))
        
        # Botón buscar cliente
        tk.Button(fields_frame, text="Buscar Cliente", command=self.buscar_cliente, 
                 bg='#17a2b8', fg='white', font=("Arial", 10, "bold")).grid(row=2, column=2, pady=(10, 0), padx=(10, 0))
    
    def create_total_section(self, parent):
        """Crear sección del total y botones finales"""
        total_frame = tk.Frame(parent, bg='white')
        total_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Total
        tk.Label(total_frame, text="TOTAL:", font=("Arial", 14, "bold"), bg='white', fg='#0066cc').pack(side=tk.LEFT, padx=(0, 10))
        self.total_label = tk.Label(total_frame, text="S/ 0.00", font=("Arial", 16, "bold"), 
                                   bg='white', fg='#28a745')
        self.total_label.pack(side=tk.LEFT, padx=(0, 20))
        
        # Botones
        buttons_frame = tk.Frame(total_frame, bg='white')
        buttons_frame.pack(side=tk.RIGHT)
        
        tk.Button(buttons_frame, text="Generar Venta", command=self.generar_venta, 
                 bg='#28a745', fg='white', font=("Arial", 12, "bold"), width=15).pack(side=tk.LEFT, padx=(0, 10))
        
        tk.Button(buttons_frame, text="Limpiar", command=self.limpiar_venta, 
                 bg='#6c757d', fg='white', font=("Arial", 12, "bold"), width=10).pack(side=tk.LEFT)
    
    def buscar_producto(self):
        """Buscar producto por código"""
        codigo = self.codigo_entry.get().strip()
        if not codigo:
            messagebox.showwarning("Advertencia", "Ingrese un código de producto")
            return
        
        producto = self.producto_dao.obtener_producto_por_codigo(codigo)
        if producto:
            self.descripcion_entry.config(state='normal')
            self.descripcion_entry.delete(0, tk.END)
            self.descripcion_entry.insert(0, producto.descripcion)
            self.descripcion_entry.config(state='readonly')
            
            self.precio_entry.config(state='normal')
            self.precio_entry.delete(0, tk.END)
            self.precio_entry.insert(0, f"{producto.precio:.2f}")
            self.precio_entry.config(state='readonly')
            
            self.stock_entry.config(state='normal')
            self.stock_entry.delete(0, tk.END)
            self.stock_entry.insert(0, str(producto.stock))
            self.stock_entry.config(state='readonly')
            
            # Guardar referencia al producto
            self.producto_actual = producto
        else:
            messagebox.showerror("Error", "Producto no encontrado")
            self.limpiar_campos_producto()
    
    def buscar_cliente(self):
        """Buscar cliente por DNI"""
        dni = self.dni_entry.get().strip()
        if not dni:
            messagebox.showwarning("Advertencia", "Ingrese un DNI/RUC")
            return
        
        try:
            dni_int = int(dni)
            cliente = self.cliente_dao.obtener_cliente_por_dni(dni_int)
            if cliente:
                self.nombre_entry.config(state='normal')
                self.nombre_entry.delete(0, tk.END)
                self.nombre_entry.insert(0, cliente.nombre)
                self.nombre_entry.config(state='readonly')
                
                self.telefono_entry.config(state='normal')
                self.telefono_entry.delete(0, tk.END)
                self.telefono_entry.insert(0, str(cliente.telefono))
                self.telefono_entry.config(state='readonly')
                
                self.direccion_entry.config(state='normal')
                self.direccion_entry.delete(0, tk.END)
                self.direccion_entry.insert(0, cliente.direccion or "")
                self.direccion_entry.config(state='readonly')
                
                self.razon_entry.config(state='normal')
                self.razon_entry.delete(0, tk.END)
                self.razon_entry.insert(0, cliente.razon_social or "")
                self.razon_entry.config(state='readonly')
                
                self.cliente_actual = cliente
            else:
                messagebox.showerror("Error", "Cliente no encontrado")
                self.limpiar_campos_cliente()
        except ValueError:
            messagebox.showerror("Error", "El DNI debe ser un número válido")
    
    def agregar_al_carrito(self):
        """Agregar producto al carrito"""
        if not hasattr(self, 'producto_actual') or not self.producto_actual:
            messagebox.showwarning("Advertencia", "Busque un producto primero")
            return
        
        try:
            cantidad = int(self.cantidad_entry.get())
            if cantidad <= 0:
                messagebox.showerror("Error", "La cantidad debe ser mayor a 0")
                return
            
            if cantidad > self.producto_actual.stock:
                messagebox.showerror("Error", "No hay suficiente stock disponible")
                return
            
            # Verificar si el producto ya está en el carrito
            for item in self.carrito:
                if item['producto'].id == self.producto_actual.id:
                    item['cantidad'] += cantidad
                    break
            else:
                # Agregar nuevo producto al carrito
                subtotal = cantidad * self.producto_actual.precio
                self.carrito.append({
                    'producto': self.producto_actual,
                    'cantidad': cantidad,
                    'precio': self.producto_actual.precio,
                    'subtotal': subtotal
                })
            
            self.actualizar_carrito()
            self.calcular_total()
            self.limpiar_campos_producto()
            
        except ValueError:
            messagebox.showerror("Error", "La cantidad debe ser un número válido")
    
    def eliminar_del_carrito(self):
        """Eliminar producto del carrito"""
        selection = self.cart_tree.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Seleccione un producto del carrito")
            return
        
        item = self.cart_tree.item(selection[0])
        codigo = item['values'][0]
        
        # Buscar y eliminar del carrito
        for i, carrito_item in enumerate(self.carrito):
            if carrito_item['producto'].codigo == codigo:
                del self.carrito[i]
                break
        
        self.actualizar_carrito()
        self.calcular_total()
    
    def actualizar_carrito(self):
        """Actualizar la visualización del carrito"""
        # Limpiar el treeview
        for item in self.cart_tree.get_children():
            self.cart_tree.delete(item)
        
        # Agregar items del carrito
        for item in self.carrito:
            self.cart_tree.insert('', tk.END, values=(
                item['producto'].codigo,
                item['producto'].descripcion,
                item['cantidad'],
                f"S/ {item['precio']:.2f}",
                f"S/ {item['subtotal']:.2f}"
            ))
    
    def calcular_total(self):
        """Calcular el total de la venta"""
        self.total_venta = sum(item['subtotal'] for item in self.carrito)
        self.total_label.config(text=f"S/ {self.total_venta:.2f}")
    
    def generar_venta(self):
        """Generar la venta"""
        if not self.carrito:
            messagebox.showwarning("Advertencia", "El carrito está vacío")
            return
        
        if not self.cliente_actual:
            messagebox.showwarning("Advertencia", "Seleccione un cliente")
            return
        
        try:
            # Crear la venta
            venta = Venta(
                cliente_id=self.cliente_actual.id,
                usuario_id=self.usuario.id,
                total=self.total_venta
            )
            
            venta_id = self.venta_dao.registrar_venta(venta)
            
            if venta_id:
                # Crear los detalles de venta
                for item in self.carrito:
                    detalle = DetalleVenta(
                        venta_id=venta_id,
                        producto_id=item['producto'].id,
                        cantidad=item['cantidad'],
                        precio_unitario=item['precio'],
                        subtotal=item['subtotal']
                    )
                    self.venta_dao.registrar_detalle_venta(detalle)
                    
                    # Actualizar stock
                    self.producto_dao.actualizar_stock(item['producto'].id, -item['cantidad'])
                
                messagebox.showinfo("Éxito", f"Venta generada exitosamente\nNúmero de venta: {venta_id}")
                self.limpiar_venta()
            else:
                messagebox.showerror("Error", "No se pudo generar la venta")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al generar la venta: {str(e)}")
    
    def limpiar_venta(self):
        """Limpiar toda la venta"""
        self.carrito = []
        self.total_venta = 0.0
        self.cliente_actual = None
        self.producto_actual = None
        
        self.actualizar_carrito()
        self.calcular_total()
        self.limpiar_campos_producto()
        self.limpiar_campos_cliente()
    
    def limpiar_campos_producto(self):
        """Limpiar campos de producto"""
        self.codigo_entry.delete(0, tk.END)
        self.descripcion_entry.config(state='normal')
        self.descripcion_entry.delete(0, tk.END)
        self.descripcion_entry.config(state='readonly')
        self.cantidad_entry.delete(0, tk.END)
        self.cantidad_entry.insert(0, "1")
        self.precio_entry.config(state='normal')
        self.precio_entry.delete(0, tk.END)
        self.precio_entry.config(state='readonly')
        self.stock_entry.config(state='normal')
        self.stock_entry.delete(0, tk.END)
        self.stock_entry.config(state='readonly')
    
    def limpiar_campos_cliente(self):
        """Limpiar campos de cliente"""
        self.dni_entry.delete(0, tk.END)
        self.nombre_entry.config(state='normal')
        self.nombre_entry.delete(0, tk.END)
        self.nombre_entry.config(state='readonly')
        self.telefono_entry.config(state='normal')
        self.telefono_entry.delete(0, tk.END)
        self.telefono_entry.config(state='readonly')
        self.direccion_entry.config(state='normal')
        self.direccion_entry.delete(0, tk.END)
        self.direccion_entry.config(state='readonly')
        self.razon_entry.config(state='normal')
        self.razon_entry.delete(0, tk.END)
        self.razon_entry.config(state='readonly')
