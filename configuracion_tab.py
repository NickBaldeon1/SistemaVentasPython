"""
Pestaña de Configuración del Sistema
"""
import tkinter as tk
from tkinter import ttk, messagebox
from dao import EmpresaDAO
from models import Empresa
from config import Config

class ConfiguracionTab:
    """Pestaña para configuración del sistema"""
    
    def __init__(self, parent):
        self.parent = parent
        self.frame = tk.Frame(parent)
        self.setup_widgets()
        
        # DAO
        self.empresa_dao = EmpresaDAO()
        
        # Cargar datos iniciales
        self.refresh_data()
    
    def setup_widgets(self):
        """Configurar los widgets de la pestaña"""
        # Frame principal
        main_frame = tk.Frame(self.frame, bg='white')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Crear secciones
        self.create_empresa_section(main_frame)
        self.create_buttons_section(main_frame)
    
    def create_empresa_section(self, parent):
        """Crear sección de datos de la empresa"""
        empresa_frame = tk.LabelFrame(parent, text="Datos de la Empresa", 
                                     font=("Arial", 16, "bold"), bg='white')
        empresa_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Frame para los campos
        fields_frame = tk.Frame(empresa_frame, bg='white')
        fields_frame.pack(fill=tk.X, padx=20, pady=20)
        
        # RUC
        tk.Label(fields_frame, text="RUC:", font=("Arial", 12, "bold"), bg='white').grid(row=0, column=0, sticky=tk.W, padx=(0, 10), pady=10)
        self.ruc_entry = tk.Entry(fields_frame, width=20, font=("Arial", 11))
        self.ruc_entry.grid(row=0, column=1, padx=(0, 30), pady=10)
        
        # Nombre
        tk.Label(fields_frame, text="Nombre:", font=("Arial", 12, "bold"), bg='white').grid(row=0, column=2, sticky=tk.W, padx=(0, 10), pady=10)
        self.nombre_entry = tk.Entry(fields_frame, width=30, font=("Arial", 11))
        self.nombre_entry.grid(row=0, column=3, padx=(0, 30), pady=10)
        
        # Teléfono
        tk.Label(fields_frame, text="Teléfono:", font=("Arial", 12, "bold"), bg='white').grid(row=0, column=4, sticky=tk.W, padx=(0, 10), pady=10)
        self.telefono_entry = tk.Entry(fields_frame, width=15, font=("Arial", 11))
        self.telefono_entry.grid(row=0, column=5, pady=10)
        
        # Dirección
        tk.Label(fields_frame, text="Dirección:", font=("Arial", 12, "bold"), bg='white').grid(row=1, column=0, sticky=tk.W, padx=(0, 10), pady=10)
        self.direccion_entry = tk.Entry(fields_frame, width=30, font=("Arial", 11))
        self.direccion_entry.grid(row=1, column=1, columnspan=2, padx=(0, 30), pady=10)
        
        # Razón Social
        tk.Label(fields_frame, text="Razón Social:", font=("Arial", 12, "bold"), bg='white').grid(row=1, column=3, sticky=tk.W, padx=(0, 10), pady=10)
        self.razon_entry = tk.Entry(fields_frame, width=30, font=("Arial", 11))
        self.razon_entry.grid(row=1, column=4, columnspan=2, pady=10)
    
    def create_buttons_section(self, parent):
        """Crear sección de botones"""
        buttons_frame = tk.Frame(parent, bg='white')
        buttons_frame.pack(fill=tk.X, pady=20)
        
        # Botón actualizar
        tk.Button(buttons_frame, text="Actualizar Datos", command=self.actualizar_datos, 
                 bg='#28a745', fg='white', font=("Arial", 12, "bold"), width=20, height=2).pack(side=tk.LEFT, padx=(0, 20))
        
        # Botón limpiar
        tk.Button(buttons_frame, text="Limpiar", command=self.limpiar_campos, 
                 bg='#6c757d', fg='white', font=("Arial", 12, "bold"), width=15, height=2).pack(side=tk.LEFT, padx=(0, 20))
        
        # Botón cargar datos por defecto
        tk.Button(buttons_frame, text="Cargar Datos por Defecto", command=self.cargar_datos_defecto, 
                 bg='#17a2b8', fg='white', font=("Arial", 12, "bold"), width=20, height=2).pack(side=tk.RIGHT)
    
    def refresh_data(self):
        """Actualizar datos de la configuración"""
        try:
            empresa = self.empresa_dao.obtener_datos_empresa()
            if empresa:
                self.ruc_entry.delete(0, tk.END)
                self.ruc_entry.insert(0, empresa.ruc)
                
                self.nombre_entry.delete(0, tk.END)
                self.nombre_entry.insert(0, empresa.nombre)
                
                self.telefono_entry.delete(0, tk.END)
                self.telefono_entry.insert(0, empresa.telefono or "")
                
                self.direccion_entry.delete(0, tk.END)
                self.direccion_entry.insert(0, empresa.direccion or "")
                
                self.razon_entry.delete(0, tk.END)
                self.razon_entry.insert(0, empresa.razon_social or "")
            else:
                # Cargar datos por defecto si no existen
                self.cargar_datos_defecto()
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al cargar datos: {str(e)}")
    
    def actualizar_datos(self):
        """Actualizar datos de la empresa"""
        if not self.validar_campos():
            return
        
        try:
            empresa = Empresa(
                nombre=self.nombre_entry.get().strip(),
                ruc=self.ruc_entry.get().strip(),
                direccion=self.direccion_entry.get().strip(),
                telefono=self.telefono_entry.get().strip(),
                razon_social=self.razon_entry.get().strip()
            )
            
            if self.empresa_dao.actualizar_datos_empresa(empresa):
                messagebox.showinfo("Éxito", "Datos de la empresa actualizados exitosamente")
            else:
                messagebox.showerror("Error", "No se pudieron actualizar los datos")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al actualizar datos: {str(e)}")
    
    def limpiar_campos(self):
        """Limpiar todos los campos"""
        self.ruc_entry.delete(0, tk.END)
        self.nombre_entry.delete(0, tk.END)
        self.telefono_entry.delete(0, tk.END)
        self.direccion_entry.delete(0, tk.END)
        self.razon_entry.delete(0, tk.END)
    
    def cargar_datos_defecto(self):
        """Cargar datos por defecto de la configuración"""
        self.ruc_entry.delete(0, tk.END)
        self.ruc_entry.insert(0, Config.EMPRESA_RUC)
        
        self.nombre_entry.delete(0, tk.END)
        self.nombre_entry.insert(0, Config.EMPRESA_NOMBRE)
        
        self.telefono_entry.delete(0, tk.END)
        self.telefono_entry.insert(0, "")
        
        self.direccion_entry.delete(0, tk.END)
        self.direccion_entry.insert(0, "")
        
        self.razon_entry.delete(0, tk.END)
        self.razon_entry.insert(0, "")
    
    def validar_campos(self):
        """Validar campos obligatorios"""
        if not self.nombre_entry.get().strip():
            messagebox.showerror("Error", "El nombre de la empresa es obligatorio")
            self.nombre_entry.focus()
            return False
        
        if not self.ruc_entry.get().strip():
            messagebox.showerror("Error", "El RUC es obligatorio")
            self.ruc_entry.focus()
            return False
        
        return True
