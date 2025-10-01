"""
Pestaña de Gestión de Proveedores
"""
import tkinter as tk
from tkinter import ttk, messagebox
from dao import ProveedorDAO
from models import Proveedor

class ProveedoresTab:
    """Pestaña para gestionar proveedores"""
    
    def __init__(self, parent):
        self.parent = parent
        self.frame = tk.Frame(parent)
        self.setup_widgets()
        
        # DAO
        self.proveedor_dao = ProveedorDAO()
        
        # Variables
        self.proveedor_actual = None
        
        # Cargar datos iniciales
        self.refresh_data()
    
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
        form_frame = tk.LabelFrame(parent, text="Datos del Proveedor", 
                                  font=("Arial", 12, "bold"), bg='white')
        form_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Campos del formulario
        fields_frame = tk.Frame(form_frame, bg='white')
        fields_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # RUC
        tk.Label(fields_frame, text="RUC:", font=("Arial", 10, "bold"), bg='white').grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.ruc_entry = tk.Entry(fields_frame, width=15)
        self.ruc_entry.grid(row=0, column=1, padx=(0, 20))
        
        # Nombre
        tk.Label(fields_frame, text="Nombre:", font=("Arial", 10, "bold"), bg='white').grid(row=0, column=2, sticky=tk.W, padx=(0, 5))
        self.nombre_entry = tk.Entry(fields_frame, width=25)
        self.nombre_entry.grid(row=0, column=3, padx=(0, 20))
        
        # Teléfono
        tk.Label(fields_frame, text="Teléfono:", font=("Arial", 10, "bold"), bg='white').grid(row=1, column=0, sticky=tk.W, padx=(0, 5), pady=(10, 0))
        self.telefono_entry = tk.Entry(fields_frame, width=15)
        self.telefono_entry.grid(row=1, column=1, padx=(0, 20), pady=(10, 0))
        
        # Dirección
        tk.Label(fields_frame, text="Dirección:", font=("Arial", 10, "bold"), bg='white').grid(row=1, column=2, sticky=tk.W, padx=(0, 5), pady=(10, 0))
        self.direccion_entry = tk.Entry(fields_frame, width=25)
        self.direccion_entry.grid(row=1, column=3, padx=(0, 20), pady=(10, 0))
        
        # Razón Social
        tk.Label(fields_frame, text="Razón Social:", font=("Arial", 10, "bold"), bg='white').grid(row=2, column=0, sticky=tk.W, padx=(0, 5), pady=(10, 0))
        self.razon_entry = tk.Entry(fields_frame, width=25)
        self.razon_entry.grid(row=2, column=1, padx=(0, 20), pady=(10, 0))
        
        # ID oculto
        self.id_entry = tk.Entry(fields_frame, width=5, state='readonly')
        self.id_entry.grid(row=2, column=2, padx=(0, 20), pady=(10, 0))
        self.id_entry.pack_forget()  # Ocultar el campo
    
    def create_table_section(self, parent):
        """Crear sección de la tabla"""
        table_frame = tk.LabelFrame(parent, text="Lista de Proveedores", 
                                   font=("Arial", 12, "bold"), bg='white')
        table_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Treeview para la tabla
        columns = ("RUC", "Nombre", "Teléfono", "Dirección", "Razón Social")
        self.table = ttk.Treeview(table_frame, columns=columns, show="headings", height=12)
        
        # Configurar columnas
        column_widths = [100, 150, 100, 200, 150]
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
        tk.Button(buttons_frame, text="Guardar", command=self.guardar_proveedor, 
                 bg='#28a745', fg='white', font=("Arial", 10, "bold"), width=12).pack(side=tk.LEFT, padx=(0, 10))
        
        tk.Button(buttons_frame, text="Editar", command=self.editar_proveedor, 
                 bg='#007bff', fg='white', font=("Arial", 10, "bold"), width=12).pack(side=tk.LEFT, padx=(0, 10))
        
        tk.Button(buttons_frame, text="Eliminar", command=self.eliminar_proveedor, 
                 bg='#dc3545', fg='white', font=("Arial", 10, "bold"), width=12).pack(side=tk.LEFT, padx=(0, 10))
        
        tk.Button(buttons_frame, text="Nuevo", command=self.nuevo_proveedor, 
                 bg='#6c757d', fg='white', font=("Arial", 10, "bold"), width=12).pack(side=tk.LEFT, padx=(0, 10))
        
        tk.Button(buttons_frame, text="Actualizar", command=self.refresh_data, 
                 bg='#17a2b8', fg='white', font=("Arial", 10, "bold"), width=12).pack(side=tk.RIGHT)
    
    def refresh_data(self):
        """Actualizar datos de la tabla"""
        # Limpiar tabla
        for item in self.table.get_children():
            self.table.delete(item)
        
        # Cargar proveedores
        proveedores = self.proveedor_dao.listar_proveedores()
        for proveedor in proveedores:
            self.table.insert('', tk.END, values=(
                proveedor.ruc,
                proveedor.nombre,
                proveedor.telefono,
                proveedor.direccion or "",
                proveedor.razon_social or ""
            ))
    
    def on_select(self, event):
        """Manejar selección en la tabla"""
        selection = self.table.selection()
        if selection:
            item = self.table.item(selection[0])
            values = item['values']
            
            # Obtener el proveedor completo por RUC
            proveedor = self.proveedor_dao.obtener_proveedor_por_ruc(values[0])
            if proveedor:
                # Llenar campos del formulario
                self.id_entry.config(state='normal')
                self.id_entry.delete(0, tk.END)
                self.id_entry.insert(0, str(proveedor.id))
                self.id_entry.config(state='readonly')
                
                self.ruc_entry.delete(0, tk.END)
                self.ruc_entry.insert(0, proveedor.ruc)
                
                self.nombre_entry.delete(0, tk.END)
                self.nombre_entry.insert(0, proveedor.nombre)
                
                self.telefono_entry.delete(0, tk.END)
                self.telefono_entry.insert(0, str(proveedor.telefono))
                
                self.direccion_entry.delete(0, tk.END)
                self.direccion_entry.insert(0, proveedor.direccion or "")
                
                self.razon_entry.delete(0, tk.END)
                self.razon_entry.insert(0, proveedor.razon_social or "")
    
    def guardar_proveedor(self):
        """Guardar proveedor"""
        if not self.validar_campos():
            return
        
        try:
            telefono = int(self.telefono_entry.get())
            
            proveedor = Proveedor(
                ruc=self.ruc_entry.get().strip(),
                nombre=self.nombre_entry.get().strip(),
                telefono=telefono,
                direccion=self.direccion_entry.get().strip(),
                razon_social=self.razon_entry.get().strip()
            )
            
            # Verificar si es edición o nuevo
            proveedor_id = self.id_entry.get().strip()
            if proveedor_id:
                # Editar proveedor existente
                proveedor.id = int(proveedor_id)
                if self.proveedor_dao.modificar_proveedor(proveedor):
                    messagebox.showinfo("Éxito", "Proveedor modificado exitosamente")
                    self.refresh_data()
                    self.limpiar_campos()
                else:
                    messagebox.showerror("Error", "No se pudo modificar el proveedor")
            else:
                # Nuevo proveedor
                if self.proveedor_dao.registrar_proveedor(proveedor):
                    messagebox.showinfo("Éxito", "Proveedor registrado exitosamente")
                    self.refresh_data()
                    self.limpiar_campos()
                else:
                    messagebox.showerror("Error", "No se pudo registrar el proveedor")
                    
        except ValueError:
            messagebox.showerror("Error", "El teléfono debe ser un número válido")
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar proveedor: {str(e)}")
    
    def editar_proveedor(self):
        """Editar proveedor seleccionado"""
        selection = self.table.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Seleccione un proveedor de la tabla")
            return
        
        # Los campos ya se llenan automáticamente en on_select
        messagebox.showinfo("Información", "Proveedor cargado para edición")
    
    def eliminar_proveedor(self):
        """Eliminar proveedor"""
        selection = self.table.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Seleccione un proveedor de la tabla")
            return
        
        if messagebox.askyesno("Confirmar", "¿Está seguro que desea eliminar este proveedor?"):
            item = self.table.item(selection[0])
            ruc = item['values'][0]
            
            # Obtener el proveedor por RUC
            proveedor = self.proveedor_dao.obtener_proveedor_por_ruc(ruc)
            if proveedor and self.proveedor_dao.eliminar_proveedor(proveedor.id):
                messagebox.showinfo("Éxito", "Proveedor eliminado exitosamente")
                self.refresh_data()
                self.limpiar_campos()
            else:
                messagebox.showerror("Error", "No se pudo eliminar el proveedor")
    
    def nuevo_proveedor(self):
        """Crear nuevo proveedor"""
        self.limpiar_campos()
        self.ruc_entry.focus()
    
    def limpiar_campos(self):
        """Limpiar todos los campos"""
        self.id_entry.config(state='normal')
        self.id_entry.delete(0, tk.END)
        self.id_entry.config(state='readonly')
        
        self.ruc_entry.delete(0, tk.END)
        self.nombre_entry.delete(0, tk.END)
        self.telefono_entry.delete(0, tk.END)
        self.direccion_entry.delete(0, tk.END)
        self.razon_entry.delete(0, tk.END)
    
    def validar_campos(self):
        """Validar campos obligatorios"""
        if not self.ruc_entry.get().strip():
            messagebox.showerror("Error", "El RUC es obligatorio")
            self.ruc_entry.focus()
            return False
        
        if not self.nombre_entry.get().strip():
            messagebox.showerror("Error", "El nombre es obligatorio")
            self.nombre_entry.focus()
            return False
        
        if not self.telefono_entry.get().strip():
            messagebox.showerror("Error", "El teléfono es obligatorio")
            self.telefono_entry.focus()
            return False
        
        return True
