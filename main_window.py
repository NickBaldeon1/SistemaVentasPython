"""
Ventana Principal del Sistema de Ventas
"""
import tkinter as tk
from tkinter import ttk, messagebox
from config import Config
from ventas_tab import VentasTab
from clientes_tab import ClientesTab
from proveedores_tab import ProveedoresTab
from productos_tab import ProductosTab
from reportes_tab import ReportesTab
from configuracion_tab import ConfiguracionTab
from usuarios_tab import UsuariosTab

class MainWindow:
    """Ventana principal del sistema"""
    
    def __init__(self, usuario):
        self.usuario = usuario
        self.root = tk.Tk()
        self.setup_window()
        self.create_widgets()
        
    def setup_window(self):
        """Configurar la ventana principal"""
        self.root.title(f"Sistema de Ventas - {self.usuario.nombre}")
        self.root.geometry(f"{Config.WINDOW_WIDTH}x{Config.WINDOW_HEIGHT}")
        self.root.resizable(True, True)
        self.root.configure(bg='#f0f0f0')
        
        # Centrar la ventana
        self.center_window()
        
        # Configurar el cierre de la ventana
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def center_window(self):
        """Centrar la ventana en la pantalla"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def create_widgets(self):
        """Crear los widgets de la interfaz"""
        # Frame principal
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Panel lateral izquierdo con botones de navegación
        self.create_sidebar(main_frame)
        
        # Panel superior con encabezado
        self.create_header(main_frame)
        
        # Panel principal con pestañas
        self.create_main_content(main_frame)
    
    def create_sidebar(self, parent):
        """Crear barra lateral con botones de navegación"""
        sidebar = tk.Frame(parent, bg=Config.COLOR_SECONDARY, width=170)
        sidebar.pack(side=tk.LEFT, fill=tk.Y)
        sidebar.pack_propagate(False)
        
        # Logo
        logo_label = tk.Label(sidebar, text="🖥️", font=("Arial", 40), 
                             bg=Config.COLOR_SECONDARY, fg='white')
        logo_label.pack(pady=20)
        
        # Botones de navegación
        buttons_data = [
            ("Nueva Venta", "🛒", self.show_ventas_tab),
            ("Clientes", "👥", self.show_clientes_tab),
            ("Proveedores", "🏢", self.show_proveedores_tab),
            ("Productos", "📦", self.show_productos_tab),
            ("Ventas", "📊", self.show_reportes_tab),
            ("Config", "⚙️", self.show_configuracion_tab),
            ("Usuarios", "👤", self.show_usuarios_tab)
        ]
        
        for text, icon, command in buttons_data:
            btn = tk.Button(sidebar, text=f"{icon} {text}", 
                           font=("Arial", 10, "bold"), 
                           bg=Config.COLOR_PRIMARY, fg='white',
                           width=15, height=2, command=command,
                           relief=tk.FLAT, bd=0)
            btn.pack(pady=5, padx=10, fill=tk.X)
    
    def create_header(self, parent):
        """Crear encabezado superior"""
        header = tk.Frame(parent, bg='#e6f3ff', height=160)
        header.pack(fill=tk.X, pady=(0, 0))
        header.pack_propagate(False)
        
        # Título del sistema
        title_label = tk.Label(header, text="SISTEMA DE VENTAS", 
                              font=("Arial", 24, "bold"), 
                              bg='#e6f3ff', fg='#0066cc')
        title_label.pack(pady=20)
        
        # Información del usuario
        user_info = tk.Label(header, text=f"Usuario: {self.usuario.nombre} | {self.usuario.correo}", 
                            font=("Arial", 10), bg='#e6f3ff', fg='#666666')
        user_info.pack()
        
        # Botón de salir
        logout_btn = tk.Button(header, text="Salir", 
                              font=("Arial", 10, "bold"), 
                              bg=Config.COLOR_DANGER, fg='white',
                              command=self.logout, width=10)
        logout_btn.pack(side=tk.RIGHT, padx=20, pady=10)
    
    def create_main_content(self, parent):
        """Crear contenido principal con pestañas"""
        # Frame para el contenido principal
        content_frame = tk.Frame(parent, bg='white')
        content_frame.pack(fill=tk.BOTH, expand=True, padx=0, pady=0)
        
        # Crear notebook para las pestañas
        self.notebook = ttk.Notebook(content_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True)
        
        # Crear las pestañas
        self.create_tabs()
    
    def create_tabs(self):
        """Crear todas las pestañas del sistema"""
        # Pestaña de Ventas
        self.ventas_tab = VentasTab(self.notebook, self.usuario)
        self.notebook.add(self.ventas_tab.frame, text="Nueva Venta")
        
        # Pestaña de Clientes
        self.clientes_tab = ClientesTab(self.notebook)
        self.notebook.add(self.clientes_tab.frame, text="Clientes")
        
        # Pestaña de Proveedores
        self.proveedores_tab = ProveedoresTab(self.notebook)
        self.notebook.add(self.proveedores_tab.frame, text="Proveedores")
        
        # Pestaña de Productos
        self.productos_tab = ProductosTab(self.notebook)
        self.notebook.add(self.productos_tab.frame, text="Productos")
        
        # Pestaña de Reportes
        self.reportes_tab = ReportesTab(self.notebook)
        self.notebook.add(self.reportes_tab.frame, text="Reportes")
        
        # Pestaña de Configuración
        self.configuracion_tab = ConfiguracionTab(self.notebook)
        self.notebook.add(self.configuracion_tab.frame, text="Configuración")

        # Pestaña de Usuarios
        self.usuarios_tab = UsuariosTab(self.notebook)
        self.notebook.add(self.usuarios_tab.frame, text="Usuarios")
    
    def show_ventas_tab(self):
        """Mostrar pestaña de ventas"""
        self.notebook.select(0)
    
    def show_clientes_tab(self):
        """Mostrar pestaña de clientes"""
        self.notebook.select(1)
        self.clientes_tab.refresh_data()
    
    def show_proveedores_tab(self):
        """Mostrar pestaña de proveedores"""
        self.notebook.select(2)
        self.proveedores_tab.refresh_data()
    
    def show_productos_tab(self):
        """Mostrar pestaña de productos"""
        self.notebook.select(3)
        self.productos_tab.refresh_data()
    
    def show_reportes_tab(self):
        """Mostrar pestaña de reportes"""
        self.notebook.select(4)
        self.reportes_tab.refresh_data()
    
    def show_configuracion_tab(self):
        """Mostrar pestaña de configuración"""
        self.notebook.select(5)
        self.configuracion_tab.refresh_data()

    def show_usuarios_tab(self):
        """Mostrar pestaña de usuarios"""
        self.notebook.select(6)
        self.usuarios_tab.refresh_data()
    
    def logout(self):
        """Cerrar sesión"""
        if messagebox.askyesno("Confirmar", "¿Está seguro que desea cerrar sesión?"):
            self.root.destroy()
            # Importar aquí para evitar importación circular
            from login_window import LoginWindow
            login_window = LoginWindow()
            login_window.run()
    
    def on_closing(self):
        """Manejar el cierre de la ventana"""
        if messagebox.askyesno("Confirmar", "¿Está seguro que desea salir del sistema?"):
            self.root.quit()
            self.root.destroy()
    
    def run(self):
        """Ejecutar la aplicación"""
        self.root.mainloop()
