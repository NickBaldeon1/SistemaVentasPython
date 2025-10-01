"""
Configuración del Sistema de Ventas
"""
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

class Config:
    # Configuración de Base de Datos
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_PORT = os.getenv('DB_PORT', '3306')
    DB_NAME = os.getenv('DB_NAME', 'sistemaventa')
    DB_USER = os.getenv('DB_USER', 'root')
    DB_PASSWORD = os.getenv('DB_PASSWORD', '')
    
    # URL de conexión a la base de datos
    DATABASE_URL = f"mysql+mysqlconnector://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    
    # Configuración de la aplicación
    SECRET_KEY = os.getenv('SECRET_KEY', 'tu_clave_secreta_aqui')
    
    # Configuración de la empresa
    EMPRESA_NOMBRE = "Equipos de Cómputo y Accesorios"
    EMPRESA_RUC = ""
    EMPRESA_DIRECCION = ""
    EMPRESA_TELEFONO = ""
    EMPRESA_RAZON_SOCIAL = ""
    
    # Configuración de la interfaz
    WINDOW_WIDTH = 950
    WINDOW_HEIGHT = 580
    WINDOW_TITLE = "Sistema de Ventas"
    
    # Colores del sistema
    COLOR_PRIMARY = "#3399FF"
    COLOR_SECONDARY = "#CCCCCC"
    COLOR_SUCCESS = "#28A745"
    COLOR_DANGER = "#DC3545"
    COLOR_WARNING = "#FFC107"
    COLOR_INFO = "#17A2B8"
