"""
Ventana de Login del Sistema de Ventas
"""
import tkinter as tk
from tkinter import ttk, messagebox
from auth import AuthService
from main_window import MainWindow
from config import Config

class LoginWindow:
    """Ventana de login del sistema"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.auth_service = AuthService()
        self.setup_window()
        self.create_widgets()
        
    def setup_window(self):
        """Configurar la ventana principal"""
        self.root.title("Sistema de Ventas - Login")
        self.root.geometry("640x430")
        self.root.resizable(False, False)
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
        
        # Panel izquierdo con logo
        left_panel = tk.Frame(main_frame, bg='#999999', width=410)
        left_panel.pack(side=tk.LEFT, fill=tk.Y)
        left_panel.pack_propagate(False)
        
        # Logo y título de la empresa
        logo_label = tk.Label(left_panel, text="🖥️", font=("Arial", 60), bg='#999999', fg='white')
        logo_label.pack(pady=50)
        
        title_label = tk.Label(left_panel, text="Equipos de Cómputo\ny Accesorios", 
                              font=("Arial", 16, "bold"), bg='#999999', fg='white')
        title_label.pack(pady=20)
        
        # Panel derecho con formulario de login
        right_panel = tk.Frame(main_frame, bg='white', width=230)
        right_panel.pack(side=tk.RIGHT, fill=tk.Y)
        right_panel.pack_propagate(False)
        
        # Imagen de fondo del panel derecho
        bg_label = tk.Label(right_panel, bg='#e6f3ff', width=230, height=430)
        bg_label.pack(fill=tk.BOTH, expand=True)
        
        # Frame del formulario
        form_frame = tk.Frame(bg_label, bg='white')
        form_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        
        # Título del formulario
        login_title = tk.Label(form_frame, text="INICIAR SESIÓN", 
                              font=("Arial", 14, "bold"), bg='white', fg='#0066cc')
        login_title.pack(pady=(0, 30))
        
        # Campo de correo
        email_label = tk.Label(form_frame, text="Correo Electrónico:", 
                              font=("Arial", 10, "bold"), bg='white', fg='#0066cc')
        email_label.pack(anchor=tk.W, pady=(0, 5))
        
        self.email_entry = tk.Entry(form_frame, width=25, font=("Arial", 10))
        self.email_entry.pack(pady=(0, 15))
        
        # Campo de contraseña
        password_label = tk.Label(form_frame, text="Password:", 
                                 font=("Arial", 10, "bold"), bg='white', fg='#0066cc')
        password_label.pack(anchor=tk.W, pady=(0, 5))
        
        self.password_entry = tk.Entry(form_frame, width=25, font=("Arial", 10), show="*")
        self.password_entry.pack(pady=(0, 20))
        
        # Botón de login
        login_button = tk.Button(form_frame, text="INICIAR", 
                                font=("Arial", 10, "bold"), bg='#3399ff', fg='white',
                                width=15, height=2, command=self.login)
        login_button.pack(pady=(0, 20))
        
        # Redes sociales
        social_frame = tk.Frame(form_frame, bg='white')
        social_frame.pack()
        
        facebook_label = tk.Label(social_frame, text="Síguenos En: 📘", 
                                 font=("Arial", 9), bg='#cccccc', fg='#3b5998')
        facebook_label.pack(pady=5)
        
        instagram_label = tk.Label(social_frame, text="Síguenos En: 📷", 
                                  font=("Arial", 9), bg='#ff66ff', fg='white')
        instagram_label.pack(pady=5)
        
        # Bind Enter key para login
        self.password_entry.bind('<Return>', lambda e: self.login())
        self.email_entry.bind('<Return>', lambda e: self.password_entry.focus())
    
    def login(self):
        """Método para autenticar usuario"""
        email = self.email_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not email or not password:
            messagebox.showerror("Error", "Por favor complete todos los campos")
            return
        
        # Autenticar usuario
        usuario = self.auth_service.login(email, password)
        
        if usuario:
            messagebox.showinfo("Éxito", f"Bienvenido, {usuario.nombre}")
            self.open_main_window(usuario)
        else:
            messagebox.showerror("Error", "El correo o la clave ingresada son incorrectos")
            self.password_entry.delete(0, tk.END)
    
    def open_main_window(self, usuario):
        """Abrir ventana principal"""
        self.root.withdraw()  # Ocultar ventana de login
        main_window = MainWindow(usuario)
        main_window.run()
    
    def on_closing(self):
        """Manejar el cierre de la ventana"""
        self.root.quit()
        self.root.destroy()
    
    def run(self):
        """Ejecutar la aplicación"""
        self.root.mainloop()

if __name__ == "__main__":
    app = LoginWindow()
    app.run()
