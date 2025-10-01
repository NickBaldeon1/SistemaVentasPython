"""
Pestaña de Gestión de Clientes
"""
import tkinter as tk
from tkinter import ttk, messagebox
from dao import ClienteDAO
from models import Cliente

class ClientesTab:
    """Pestaña para gestionar clientes"""
    
    def __init__(self, parent):
        self.parent = parent
        self.frame = tk.Frame(parent)
        self.setup_widgets()
        
        # DAO
        self.cliente_dao = ClienteDAO()
        
        # Variables
        self.cliente_actual = None
        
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
        form_frame = tk.LabelFrame(parent, text="Datos del Cliente", 
                                  font=("Arial", 12, "bold"), bg='white')
        form_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Campos del formulario
        fields_frame = tk.Frame(form_frame, bg='white')
        fields_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # DNI/RUC
        tk.Label(fields_frame, text="DNI/RUC:", font=("Arial", 10, "bold"), bg='white').grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.dni_entry = tk.Entry(fields_frame, width=15)
        self.dni_entry.grid(row=0, column=1, padx=(0, 20))
        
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
        table_frame = tk.LabelFrame(parent, text="Lista de Clientes", 
                                   font=("Arial", 12, "bold"), bg='white')
        table_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Treeview para la tabla
        columns = ("ID", "DNI/RUC", "Nombre", "Teléfono", "Dirección", "Razón Social")
        self.table = ttk.Treeview(table_frame, columns=columns, show="headings", height=12)
        
        # Configurar columnas
        column_widths = [50, 80, 150, 100, 200, 150]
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
        tk.Button(buttons_frame, text="Guardar", command=self.guardar_cliente, 
                 bg='#28a745', fg='white', font=("Arial", 10, "bold"), width=12).pack(side=tk.LEFT, padx=(0, 10))
        
        tk.Button(buttons_frame, text="Editar", command=self.editar_cliente, 
                 bg='#007bff', fg='white', font=("Arial", 10, "bold"), width=12).pack(side=tk.LEFT, padx=(0, 10))
        
        tk.Button(buttons_frame, text="Eliminar", command=self.eliminar_cliente, 
                 bg='#dc3545', fg='white', font=("Arial", 10, "bold"), width=12).pack(side=tk.LEFT, padx=(0, 10))
        
        tk.Button(buttons_frame, text="Nuevo", command=self.nuevo_cliente, 
                 bg='#6c757d', fg='white', font=("Arial", 10, "bold"), width=12).pack(side=tk.LEFT, padx=(0, 10))
        
        tk.Button(buttons_frame, text="Actualizar", command=self.refresh_data, 
                 bg='#17a2b8', fg='white', font=("Arial", 10, "bold"), width=12).pack(side=tk.RIGHT)
    
    def refresh_data(self):
        """Actualizar datos de la tabla"""
        # Limpiar tabla
        for item in self.table.get_children():
            self.table.delete(item)
        
        # Cargar clientes
        clientes = self.cliente_dao.listar_clientes()
        for cliente in clientes:
            self.table.insert('', tk.END, values=(
                cliente.id,
                cliente.dni,
                cliente.nombre,
                cliente.telefono,
                cliente.direccion or "",
                cliente.razon_social or ""
            ))
    
    def on_select(self, event):
        """Manejar selección en la tabla"""
        selection = self.table.selection()
        if selection:
            item = self.table.item(selection[0])
            values = item['values']
            
            # Llenar campos del formulario
            self.id_entry.config(state='normal')
            self.id_entry.delete(0, tk.END)
            self.id_entry.insert(0, str(values[0]))
            self.id_entry.config(state='readonly')
            
            self.dni_entry.delete(0, tk.END)
            self.dni_entry.insert(0, str(values[1]))
            
            self.nombre_entry.delete(0, tk.END)
            self.nombre_entry.insert(0, values[2])
            
            self.telefono_entry.delete(0, tk.END)
            self.telefono_entry.insert(0, str(values[3]))
            
            self.direccion_entry.delete(0, tk.END)
            self.direccion_entry.insert(0, values[4])
            
            self.razon_entry.delete(0, tk.END)
            self.razon_entry.insert(0, values[5])
    
    def guardar_cliente(self):
        """Guardar cliente"""
        if not self.validar_campos():
            return
        
        try:
            dni = int(self.dni_entry.get())
            telefono = int(self.telefono_entry.get())
            
            cliente = Cliente(
                dni=dni,
                nombre=self.nombre_entry.get().strip(),
                telefono=telefono,
                direccion=self.direccion_entry.get().strip(),
                razon_social=self.razon_entry.get().strip()
            )
            
            # Verificar si es edición o nuevo
            cliente_id = self.id_entry.get().strip()
            if cliente_id:
                # Editar cliente existente
                cliente.id = int(cliente_id)
                if self.cliente_dao.modificar_cliente(cliente):
                    messagebox.showinfo("Éxito", "Cliente modificado exitosamente")
                    self.refresh_data()
                    self.limpiar_campos()
                else:
                    messagebox.showerror("Error", "No se pudo modificar el cliente")
            else:
                # Nuevo cliente
                if self.cliente_dao.registrar_cliente(cliente):
                    messagebox.showinfo("Éxito", "Cliente registrado exitosamente")
                    self.refresh_data()
                    self.limpiar_campos()
                else:
                    messagebox.showerror("Error", "No se pudo registrar el cliente")
                    
        except ValueError:
            messagebox.showerror("Error", "El DNI y el teléfono deben ser números válidos")
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar cliente: {str(e)}")
    
    def editar_cliente(self):
        """Editar cliente seleccionado"""
        selection = self.table.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Seleccione un cliente de la tabla")
            return
        
        # Los campos ya se llenan automáticamente en on_select
        messagebox.showinfo("Información", "Cliente cargado para edición")
    
    def eliminar_cliente(self):
        """Eliminar cliente"""
        selection = self.table.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Seleccione un cliente de la tabla")
            return
        
        if messagebox.askyesno("Confirmar", "¿Está seguro que desea eliminar este cliente?"):
            item = self.table.item(selection[0])
            cliente_id = int(item['values'][0])
            
            if self.cliente_dao.eliminar_cliente(cliente_id):
                messagebox.showinfo("Éxito", "Cliente eliminado exitosamente")
                self.refresh_data()
                self.limpiar_campos()
            else:
                messagebox.showerror("Error", "No se pudo eliminar el cliente")
    
    def nuevo_cliente(self):
        """Crear nuevo cliente"""
        self.limpiar_campos()
        self.dni_entry.focus()
    
    def limpiar_campos(self):
        """Limpiar todos los campos"""
        self.id_entry.config(state='normal')
        self.id_entry.delete(0, tk.END)
        self.id_entry.config(state='readonly')
        
        self.dni_entry.delete(0, tk.END)
        self.nombre_entry.delete(0, tk.END)
        self.telefono_entry.delete(0, tk.END)
        self.direccion_entry.delete(0, tk.END)
        self.razon_entry.delete(0, tk.END)
    
    def validar_campos(self):
        """Validar campos obligatorios"""
        if not self.dni_entry.get().strip():
            messagebox.showerror("Error", "El DNI es obligatorio")
            self.dni_entry.focus()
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
