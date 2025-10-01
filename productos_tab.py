"""
Pestaña de Gestión de Productos
"""
import tkinter as tk
from tkinter import ttk, messagebox
from dao import ProductoDAO, ProveedorDAO
from models import Producto

class ProductosTab:
    """Pestaña para gestionar productos"""
    
    def __init__(self, parent):
        self.parent = parent
        self.frame = tk.Frame(parent)
        self.setup_widgets()
        
        # DAOs
        self.producto_dao = ProductoDAO()
        self.proveedor_dao = ProveedorDAO()
        
        # Variables
        self.producto_actual = None
        
        # Cargar datos iniciales
        self.refresh_data()
        self.cargar_proveedores()
    
    def setup_widgets(self):
        """Configurar los widgets de la pestaña"""
        # Frame principal
        main_frame = tk.Frame(self.frame, bg='white')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Crear secciones
        self.create_form_section(main_frame)
        self.create_table_section(main_frame)
        self.create_buttons_section(main_frame)
    
    def create_form_section(self, parent):
        """Crear sección del formulario"""
        form_frame = tk.LabelFrame(parent, text="Datos del Producto", 
                                  font=("Arial", 12, "bold"), bg='white')
        form_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Campos del formulario
        fields_frame = tk.Frame(form_frame, bg='white')
        fields_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Código
        tk.Label(fields_frame, text="Código:", font=("Arial", 10, "bold"), bg='white').grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.codigo_entry = tk.Entry(fields_frame, width=15)
        self.codigo_entry.grid(row=0, column=1, padx=(0, 20))
        
        # Descripción
        tk.Label(fields_frame, text="Descripción:", font=("Arial", 10, "bold"), bg='white').grid(row=0, column=2, sticky=tk.W, padx=(0, 5))
        self.descripcion_entry = tk.Entry(fields_frame, width=25)
        self.descripcion_entry.grid(row=0, column=3, padx=(0, 20))
        
        # Cantidad/Stock
        tk.Label(fields_frame, text="Stock:", font=("Arial", 10, "bold"), bg='white').grid(row=1, column=0, sticky=tk.W, padx=(0, 5), pady=(10, 0))
        self.stock_entry = tk.Entry(fields_frame, width=15)
        self.stock_entry.grid(row=1, column=1, padx=(0, 20), pady=(10, 0))
        
        # Precio
        tk.Label(fields_frame, text="Precio:", font=("Arial", 10, "bold"), bg='white').grid(row=1, column=2, sticky=tk.W, padx=(0, 5), pady=(10, 0))
        self.precio_entry = tk.Entry(fields_frame, width=15)
        self.precio_entry.grid(row=1, column=3, padx=(0, 20), pady=(10, 0))
        
        # Proveedor
        tk.Label(fields_frame, text="Proveedor:", font=("Arial", 10, "bold"), bg='white').grid(row=2, column=0, sticky=tk.W, padx=(0, 5), pady=(10, 0))
        self.proveedor_combo = ttk.Combobox(fields_frame, width=25, state="readonly")
        self.proveedor_combo.grid(row=2, column=1, padx=(0, 20), pady=(10, 0))
        
        # ID oculto
        self.id_entry = tk.Entry(fields_frame, width=5, state='readonly')
        self.id_entry.grid(row=2, column=2, padx=(0, 20), pady=(10, 0))
        self.id_entry.pack_forget()  # Ocultar el campo
    
    def create_table_section(self, parent):
        """Crear sección de la tabla"""
        table_frame = tk.LabelFrame(parent, text="Lista de Productos", 
                                   font=("Arial", 12, "bold"), bg='white')
        table_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Treeview para la tabla
        columns = ("Código", "Descripción", "Stock", "Precio", "Proveedor")
        self.table = ttk.Treeview(table_frame, columns=columns, show="headings", height=12)
        
        # Configurar columnas
        column_widths = [100, 200, 80, 100, 150]
        for i, col in enumerate(columns):
            self.table.heading(col, text=col)
            self.table.column(col, width=column_widths[i], anchor=tk.CENTER)
        
        # Scrollbar para la tabla
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.table.yview)
        self.table.configure(yscrollcommand=scrollbar.set)
        
        # Pack de la tabla
        self.table.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0), pady=10)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, padx=(0, 10), pady=10)
        
        # Bind para selección
        self.table.bind('<<TreeviewSelect>>', self.on_select)
    
    def create_buttons_section(self, parent):
        """Crear sección de botones"""
        buttons_frame = tk.Frame(parent, bg='white')
        buttons_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Botones
        tk.Button(buttons_frame, text="Guardar", command=self.guardar_producto, 
                 bg='#28a745', fg='white', font=("Arial", 10, "bold"), width=12).pack(side=tk.LEFT, padx=(0, 10))
        
        tk.Button(buttons_frame, text="Editar", command=self.editar_producto, 
                 bg='#007bff', fg='white', font=("Arial", 10, "bold"), width=12).pack(side=tk.LEFT, padx=(0, 10))
        
        tk.Button(buttons_frame, text="Eliminar", command=self.eliminar_producto, 
                 bg='#dc3545', fg='white', font=("Arial", 10, "bold"), width=12).pack(side=tk.LEFT, padx=(0, 10))
        
        tk.Button(buttons_frame, text="Nuevo", command=self.nuevo_producto, 
                 bg='#6c757d', fg='white', font=("Arial", 10, "bold"), width=12).pack(side=tk.LEFT, padx=(0, 10))
        
        tk.Button(buttons_frame, text="Exportar Excel", command=self.exportar_excel, 
                 bg='#17a2b8', fg='white', font=("Arial", 10, "bold"), width=12).pack(side=tk.LEFT, padx=(0, 10))
        
        tk.Button(buttons_frame, text="Actualizar", command=self.refresh_data, 
                 bg='#ffc107', fg='white', font=("Arial", 10, "bold"), width=12).pack(side=tk.RIGHT)
    
    def cargar_proveedores(self):
        """Cargar proveedores en el combobox"""
        proveedores = self.proveedor_dao.listar_proveedores()
        proveedor_names = [f"{p.nombre} ({p.ruc})" for p in proveedores]
        self.proveedor_combo['values'] = proveedor_names
        
        # Crear diccionario para mapear nombres a IDs
        self.proveedor_map = {name: p.id for name, p in zip(proveedor_names, proveedores)}
    
    def refresh_data(self):
        """Actualizar datos de la tabla"""
        # Limpiar tabla
        for item in self.table.get_children():
            self.table.delete(item)
        
        # Cargar productos
        productos = self.producto_dao.listar_productos()
        for producto in productos:
            proveedor_nombre = producto.proveedor.nombre if producto.proveedor else "Sin proveedor"
            self.table.insert('', tk.END, values=(
                producto.codigo,
                producto.descripcion,
                producto.stock,
                f"S/ {producto.precio:.2f}",
                proveedor_nombre
            ))
    
    def on_select(self, event):
        """Manejar selección en la tabla"""
        selection = self.table.selection()
        if selection:
            item = self.table.item(selection[0])
            values = item['values']
            
            # Obtener el producto completo por código
            producto = self.producto_dao.obtener_producto_por_codigo(values[0])
            if producto:
                # Llenar campos del formulario
                self.id_entry.config(state='normal')
                self.id_entry.delete(0, tk.END)
                self.id_entry.insert(0, str(producto.id))
                self.id_entry.config(state='readonly')
                
                self.codigo_entry.delete(0, tk.END)
                self.codigo_entry.insert(0, producto.codigo)
                
                self.descripcion_entry.delete(0, tk.END)
                self.descripcion_entry.insert(0, producto.descripcion)
                
                self.stock_entry.delete(0, tk.END)
                self.stock_entry.insert(0, str(producto.stock))
                
                self.precio_entry.delete(0, tk.END)
                self.precio_entry.insert(0, str(producto.precio))
                
                # Seleccionar proveedor
                if producto.proveedor:
                    proveedor_text = f"{producto.proveedor.nombre} ({producto.proveedor.ruc})"
                    self.proveedor_combo.set(proveedor_text)
                else:
                    self.proveedor_combo.set("")
    
    def guardar_producto(self):
        """Guardar producto"""
        if not self.validar_campos():
            return
        
        try:
            stock = int(self.stock_entry.get())
            precio = float(self.precio_entry.get())
            
            # Obtener ID del proveedor seleccionado
            proveedor_text = self.proveedor_combo.get()
            proveedor_id = self.proveedor_map.get(proveedor_text) if proveedor_text else None
            
            producto = Producto(
                codigo=self.codigo_entry.get().strip(),
                descripcion=self.descripcion_entry.get().strip(),
                stock=stock,
                precio=precio,
                proveedor_id=proveedor_id
            )
            
            # Verificar si es edición o nuevo
            producto_id = self.id_entry.get().strip()
            if producto_id:
                # Editar producto existente
                producto.id = int(producto_id)
                if self.producto_dao.modificar_producto(producto):
                    messagebox.showinfo("Éxito", "Producto modificado exitosamente")
                    self.refresh_data()
                    self.limpiar_campos()
                else:
                    messagebox.showerror("Error", "No se pudo modificar el producto")
            else:
                # Nuevo producto
                if self.producto_dao.registrar_producto(producto):
                    messagebox.showinfo("Éxito", "Producto registrado exitosamente")
                    self.refresh_data()
                    self.limpiar_campos()
                else:
                    messagebox.showerror("Error", "No se pudo registrar el producto")
                    
        except ValueError as e:
            messagebox.showerror("Error", f"Error en los datos numéricos: {str(e)}")
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar producto: {str(e)}")
    
    def editar_producto(self):
        """Editar producto seleccionado"""
        selection = self.table.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Seleccione un producto de la tabla")
            return
        
        # Los campos ya se llenan automáticamente en on_select
        messagebox.showinfo("Información", "Producto cargado para edición")
    
    def eliminar_producto(self):
        """Eliminar producto"""
        selection = self.table.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Seleccione un producto de la tabla")
            return
        
        if messagebox.askyesno("Confirmar", "¿Está seguro que desea eliminar este producto?"):
            item = self.table.item(selection[0])
            codigo = item['values'][0]
            
            # Obtener el producto por código
            producto = self.producto_dao.obtener_producto_por_codigo(codigo)
            if producto and self.producto_dao.eliminar_producto(producto.id):
                messagebox.showinfo("Éxito", "Producto eliminado exitosamente")
                self.refresh_data()
                self.limpiar_campos()
            else:
                messagebox.showerror("Error", "No se pudo eliminar el producto")
    
    def nuevo_producto(self):
        """Crear nuevo producto"""
        self.limpiar_campos()
        self.codigo_entry.focus()
    
    def exportar_excel(self):
        """Exportar productos a Excel"""
        try:
            import pandas as pd
            from tkinter import filedialog
            
            # Obtener datos de productos
            productos = self.producto_dao.listar_productos()
            
            # Crear DataFrame
            data = []
            for producto in productos:
                data.append({
                    'Código': producto.codigo,
                    'Descripción': producto.descripcion,
                    'Stock': producto.stock,
                    'Precio': producto.precio,
                    'Proveedor': producto.proveedor.nombre if producto.proveedor else "Sin proveedor"
                })
            
            df = pd.DataFrame(data)
            
            # Seleccionar archivo
            filename = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")]
            )
            
            if filename:
                df.to_excel(filename, index=False)
                messagebox.showinfo("Éxito", f"Productos exportados a {filename}")
                
        except ImportError:
            messagebox.showerror("Error", "Pandas no está instalado. Instale con: pip install pandas openpyxl")
        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar: {str(e)}")
    
    def limpiar_campos(self):
        """Limpiar todos los campos"""
        self.id_entry.config(state='normal')
        self.id_entry.delete(0, tk.END)
        self.id_entry.config(state='readonly')
        
        self.codigo_entry.delete(0, tk.END)
        self.descripcion_entry.delete(0, tk.END)
        self.stock_entry.delete(0, tk.END)
        self.precio_entry.delete(0, tk.END)
        self.proveedor_combo.set("")
    
    def validar_campos(self):
        """Validar campos obligatorios"""
        if not self.codigo_entry.get().strip():
            messagebox.showerror("Error", "El código es obligatorio")
            self.codigo_entry.focus()
            return False
        
        if not self.descripcion_entry.get().strip():
            messagebox.showerror("Error", "La descripción es obligatoria")
            self.descripcion_entry.focus()
            return False
        
        if not self.stock_entry.get().strip():
            messagebox.showerror("Error", "El stock es obligatorio")
            self.stock_entry.focus()
            return False
        
        if not self.precio_entry.get().strip():
            messagebox.showerror("Error", "El precio es obligatorio")
            self.precio_entry.focus()
            return False
        
        return True
