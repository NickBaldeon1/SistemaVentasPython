"""
Script de instalación del Sistema de Ventas
"""
import os
import sys
import subprocess
import mysql.connector
from config import Config

def check_python_version():
    """Verificar versión de Python"""
    print("🐍 Verificando versión de Python...")
    if sys.version_info < (3, 8):
        print("❌ Se requiere Python 3.8 o superior")
        print(f"   Versión actual: {sys.version}")
        return False
    print(f"✅ Python {sys.version.split()[0]} - OK")
    return True

def install_dependencies():
    """Instalar dependencias"""
    print("\n📦 Instalando dependencias...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencias instaladas correctamente")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error al instalar dependencias: {e}")
        return False

def check_mysql_connection():
    """Verificar conexión a MySQL"""
    print("\n🗄️ Verificando conexión a MySQL...")
    try:
        connection = mysql.connector.connect(
            host=Config.DB_HOST,
            port=Config.DB_PORT,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD
        )
        if connection.is_connected():
            print("✅ Conexión a MySQL exitosa")
            connection.close()
            return True
    except mysql.connector.Error as e:
        print(f"❌ Error de conexión a MySQL: {e}")
        print("   Verifique que MySQL esté ejecutándose y las credenciales sean correctas")
        return False

def create_database():
    """Crear base de datos si no existe"""
    print("\n🏗️ Creando base de datos...")
    try:
        connection = mysql.connector.connect(
            host=Config.DB_HOST,
            port=Config.DB_PORT,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD
        )
        cursor = connection.cursor()
        
        # Crear base de datos
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {Config.DB_NAME}")
        print(f"✅ Base de datos '{Config.DB_NAME}' creada/verificada")
        
        cursor.close()
        connection.close()
        return True
    except mysql.connector.Error as e:
        print(f"❌ Error al crear base de datos: {e}")
        return False

def initialize_database():
    """Inicializar base de datos con tablas y datos"""
    print("\n🔧 Inicializando base de datos...")
    try:
        from database import init_database
        if init_database():
            print("✅ Base de datos inicializada correctamente")
            return True
        else:
            print("❌ Error al inicializar base de datos")
            return False
    except Exception as e:
        print(f"❌ Error al inicializar base de datos: {e}")
        return False

def create_env_file():
    """Crear archivo .env si no existe"""
    print("\n⚙️ Configurando archivo de entorno...")
    env_file = ".env"
    if not os.path.exists(env_file):
        try:
            with open(env_file, 'w', encoding='utf-8') as f:
                f.write("# Configuración de Base de Datos\n")
                f.write(f"DB_HOST={Config.DB_HOST}\n")
                f.write(f"DB_PORT={Config.DB_PORT}\n")
                f.write(f"DB_NAME={Config.DB_NAME}\n")
                f.write(f"DB_USER={Config.DB_USER}\n")
                f.write(f"DB_PASSWORD={Config.DB_PASSWORD}\n")
                f.write("\n# Configuración de Seguridad\n")
                f.write("SECRET_KEY=tu_clave_secreta_muy_segura_aqui\n")
                f.write("\n# Configuración de la Empresa\n")
                f.write(f"EMPRESA_NOMBRE={Config.EMPRESA_NOMBRE}\n")
                f.write(f"EMPRESA_RUC={Config.EMPRESA_RUC}\n")
                f.write(f"EMPRESA_DIRECCION={Config.EMPRESA_DIRECCION}\n")
                f.write(f"EMPRESA_TELEFONO={Config.EMPRESA_TELEFONO}\n")
                f.write(f"EMPRESA_RAZON_SOCIAL={Config.EMPRESA_RAZON_SOCIAL}\n")
            print("✅ Archivo .env creado")
        except Exception as e:
            print(f"❌ Error al crear archivo .env: {e}")
            return False
    else:
        print("✅ Archivo .env ya existe")
    return True

def main():
    """Función principal de instalación"""
    print("=" * 60)
    print("    INSTALADOR DEL SISTEMA DE VENTAS - PYTHON")
    print("=" * 60)
    
    # Verificar Python
    if not check_python_version():
        input("Presione Enter para salir...")
        return
    
    # Instalar dependencias
    if not install_dependencies():
        input("Presione Enter para salir...")
        return
    
    # Verificar MySQL
    if not check_mysql_connection():
        print("\n💡 Soluciones:")
        print("   1. Asegúrese de que MySQL esté ejecutándose")
        print("   2. Verifique las credenciales en config.py")
        print("   3. Cree un usuario MySQL con permisos adecuados")
        input("Presione Enter para salir...")
        return
    
    # Crear base de datos
    if not create_database():
        input("Presione Enter para salir...")
        return
    
    # Inicializar base de datos
    if not initialize_database():
        input("Presione Enter para salir...")
        return
    
    # Crear archivo .env
    if not create_env_file():
        input("Presione Enter para salir...")
        return
    
    print("\n" + "=" * 60)
    print("    ✅ INSTALACIÓN COMPLETADA EXITOSAMENTE")
    print("=" * 60)
    print("\n🚀 Para ejecutar el sistema:")
    print("   python main.py")
    print("\n🔑 Credenciales por defecto:")
    print("   Correo: admin@ventas.com")
    print("   Contraseña: 123456")
    print("\n📚 Consulte README.md para más información")
    
    input("\nPresione Enter para salir...")

if __name__ == "__main__":
    main()
