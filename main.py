"""
Sistema de Ventas - Aplicación Principal
"""
import sys
import os
from database import test_connection, init_database
from login_window import LoginWindow

def main():
    """Función principal de la aplicación"""
    print("=" * 50)
    print("    SISTEMA DE VENTAS - PYTHON")
    print("=" * 50)
    
    # Verificar conexión a la base de datos
    print("Verificando conexion a la base de datos...")
    if not test_connection():
        print("ERROR: No se pudo conectar a la base de datos")
        print("   Verifique que MySQL este ejecutandose y que la base de datos 'sistemaventa' exista")
        input("Presione Enter para salir...")
        return
    
    print("Conexion a la base de datos exitosa")
    
    # Inicializar base de datos
    print("Inicializando base de datos...")
    if not init_database():
        print("ERROR: Error al inicializar la base de datos")
        input("Presione Enter para salir...")
        return
    
    print("Base de datos inicializada correctamente")
    
    # Iniciar aplicación
    print("Iniciando aplicacion...")
    try:
        app = LoginWindow()
        app.run()
    except Exception as e:
        print(f"ERROR: Error al iniciar la aplicacion: {e}")
        input("Presione Enter para salir...")

if __name__ == "__main__":
    main()
