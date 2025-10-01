"""
Configuración y conexión a la base de datos
"""
import mysql.connector
from sqlalchemy import create_engine, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from config import Config

# Crear el motor de base de datos
engine = create_engine(Config.DATABASE_URL, echo=False)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    """Obtener sesión de base de datos"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def create_tables():
    """Crear todas las tablas en la base de datos"""
    Base.metadata.create_all(bind=engine)

def test_connection():
    """Probar conexión a la base de datos"""
    try:
        connection = mysql.connector.connect(
            host=Config.DB_HOST,
            port=Config.DB_PORT,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            database=Config.DB_NAME
        )
        if connection.is_connected():
            print("Conexion exitosa a la base de datos")
            connection.close()
            return True
    except mysql.connector.Error as e:
        print(f"Error de conexion: {e}")
        return False

def init_database():
    """Inicializar la base de datos con datos de prueba"""
    try:
        # Solo verificar si hay datos, no crear tablas
        from models import Usuario
        from database import SessionLocal
        
        db = SessionLocal()
        
        # Verificar si ya existen usuarios
        if db.query(Usuario).first() is None:
            print("No se encontraron usuarios, creando usuario administrador...")
            # Crear usuario administrador
            admin_user = Usuario(
                nombre="Administrador",
                correo="admin@ventas.com",
                password="123456"
            )
            db.add(admin_user)
            db.commit()
            print("Usuario administrador creado correctamente")
        else:
            print("Usuarios encontrados en la base de datos")
        
        db.close()
        return True
        
    except Exception as e:
        print(f"Error al inicializar la base de datos: {e}")
        return False
