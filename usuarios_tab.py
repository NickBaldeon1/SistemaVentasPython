"""
Pestaña de Gestión de Usuarios
"""
import tkinter as tk
from tkinter import ttk, messagebox
from auth import AuthService

class UsuariosTab:
    """Pestaña para gestionar usuarios"""
    
    def __init__(self, parent):
        self.parent = parent
        self.frame = tk.Frame(parent)
        self.auth_service = AuthService()
        self.setup_widgets()
        self.refresh_data()
    
    def setup_widgets(self):
        """Configurar los widgets de la pestaña"""
        main_frame = tk.Frame(self.frame, bg='white')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.create_form_section(main_frame)
        self.create_table_section(main_frame)
        self.create_buttons_section(main_frame)
    
    def create_form_section(self, parent):
        """Crear sección del formulario"""
        form_frame = tk.LabelFrame(parent, text="Datos del Usuario", 
                                  font=("Arial", 12, "bold"), bg='white')
        form_frame.pack(fill=tk.X, pady=(0, 10))
        
        fields_frame = tk.Frame(form_frame, bg='white')
        fields_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(fields_frame, text="Nombre:", font=("Arial", 10, "bold"), bg='white').grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.nombre_entry = tk.Entry(fields_frame, width=25)
        self.nombre_entry.grid(row=0, column=1, padx=(0, 20))
        
        tk.Label(fields_frame, text="Correo:", font=("Arial", 10, "bold"), bg='white').grid(row=0, column=2, sticky=tk.W, padx=(0, 5))
        self.correo_entry = tk.Entry(fields_frame, width=25)
        self.correo_entry.grid(row=0, column=3, padx=(0, 20))
        
        tk.Label(fields_frame, text="Contraseña:", font=("Arial", 10, "bold"), bg='white').grid(row=1, column=0, sticky=tk.W, padx=(0, 5), pady=(10, 0))
        self.password_entry = tk.Entry(fields_frame, width=25, show="*")
        self.password_entry.grid(row=1, column=1, padx=(0, 20), pady=(10, 0))
        
        self.id_entry = tk.Entry(fields_frame, width=5, state='readonly')
        self.id_entry.grid(row=1, column=2, padx=(0, 20), pady=(10, 0))
        self.id_entry.pack_forget()

    def create_table_section(self, parent):
        """Crear sección de la tabla"""
        table_frame = tk.LabelFrame(parent, text="Lista de Usuarios", 
                                   font=("Arial", 12, "bold"), bg='white')
        table_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        columns = ("ID", "Nombre", "Correo")
        self.table = ttk.Treeview(table_frame, columns=columns, show="headings", height=12)
        
        column_widths = [50, 200, 250]
        for i, col in enumerate(columns):
            self.table.heading(col, text=col)
            self.table.column(col, width=column_widths[i], anchor=tk.CENTER)
        
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.table.yview)
        self.table.configure(yscrollcommand=scrollbar.set)
        
        self.table.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0), pady=10)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, padx=(0, 10), pady=10)
        
        self.table.bind('<<TreeviewSelect>>', self.on_select)

    def create_buttons_section(self, parent):
        """Crear sección de botones"""
        buttons_frame = tk.Frame(parent, bg='white')
        buttons_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Button(buttons_frame, text="Guardar", command=self.guardar_usuario, 
                 bg='#28a745', fg='white', font=("Arial", 10, "bold"), width=12).pack(side=tk.LEFT, padx=(0, 10))
        
        tk.Button(buttons_frame, text="Nuevo", command=self.nuevo_usuario, 
                 bg='#6c757d', fg='white', font=("Arial", 10, "bold"), width=12).pack(side=tk.LEFT, padx=(0, 10))

    def refresh_data(self):
        """Actualizar datos de la tabla"""
        for item in self.table.get_children():
            self.table.delete(item)
        
        users = self.auth_service.listar_usuarios()
        for user in users:
            self.table.insert('', tk.END, values=(user.id, user.nombre, user.correo))

    def on_select(self, event):
        """Manejar selección en la tabla"""
        selection = self.table.selection()
        if selection:
            item = self.table.item(selection[0])
            values = item['values']
            self.id_entry.config(state='normal')
            self.id_entry.delete(0, tk.END)
            self.id_entry.insert(0, str(values[0]))
            self.id_entry.config(state='readonly')
            self.nombre_entry.delete(0, tk.END)
            self.nombre_entry.insert(0, values[1])
            self.correo_entry.delete(0, tk.END)
            self.correo_entry.insert(0, values[2])

    def guardar_usuario(self):
        """Guardar usuario"""
        nombre = self.nombre_entry.get().strip()
        correo = self.correo_entry.get().strip()
        password = self.password_entry.get().strip()

        if not nombre or not correo or not password:
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return

        if self.auth_service.register_user(nombre, correo, password):
            messagebox.showinfo("Éxito", "Usuario registrado exitosamente")
            self.refresh_data()
            self.limpiar_campos()
        else:
            messagebox.showerror("Error", "No se pudo registrar el usuario. El correo ya podría existir.")

    def nuevo_usuario(self):
        """Limpiar campos para nuevo usuario"""
        self.limpiar_campos()
        self.nombre_entry.focus()

    def limpiar_campos(self):
        """Limpiar todos los campos"""
        self.id_entry.config(state='normal')
        self.id_entry.delete(0, tk.END)
        self.id_entry.config(state='readonly')
        self.nombre_entry.delete(0, tk.END)
        self.correo_entry.delete(0, tk.END)
        self.password_entry.delete(0, tk.END)
