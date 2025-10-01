"""
Sistema de autenticación para el Sistema de Ventas
"""
from sqlalchemy.orm import Session
from models import Usuario
from database import SessionLocal
import hashlib

class AuthService:
    """Servicio de autenticación"""
    
    def __init__(self):
        self.db = SessionLocal()
    
    def __del__(self):
        if hasattr(self, 'db'):
            self.db.close()
    
    def hash_password(self, password: str) -> str:
        """Encriptar contraseña usando SHA-256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def verify_password(self, password: str, hashed: str) -> bool:
        """Verificar contraseña"""
        return self.hash_password(password) == hashed

    def validate_password_strength(self, password: str) -> bool:
        """Valida la fortaleza de una contraseña. Mínimo 8 caracteres."""
        return len(password) >= 8
    
    def login(self, correo: str, password: str) -> Usuario:
        """Autenticar usuario"""
        try:
            usuario = self.db.query(Usuario).filter(Usuario.correo == correo).first()
            
            if usuario and self.verify_password(password, usuario.password):
                return usuario
            return None
        except Exception as e:
            print(f"Error en login: {e}")
            return None
    
    def register_user(self, nombre: str, correo: str, password: str) -> bool:
        """Registrar nuevo usuario"""
        try:
            # Verificar si el correo ya existe
            existing_user = self.db.query(Usuario).filter(Usuario.correo == correo).first()
            if existing_user:
                return False
            
            # Crear nuevo usuario
            hashed_password = self.hash_password(password)
            new_user = Usuario(
                nombre=nombre,
                correo=correo,
                password=hashed_password
            )
            
            self.db.add(new_user)
            self.db.commit()
            return True
        except Exception as e:
            print(f"Error al registrar usuario: {e}")
            self.db.rollback()
            return False
    
    def get_user_by_id(self, user_id: int) -> Usuario:
        """Obtener usuario por ID"""
        try:
            return self.db.query(Usuario).filter(Usuario.id == user_id).first()
        except Exception as e:
            print(f"Error al obtener usuario: {e}")
            return None

    def listar_usuarios(self) -> list[Usuario]:
        """Listar todos los usuarios"""
        try:
            return self.db.query(Usuario).all()
        except Exception as e:
            print(f"Error al listar usuarios: {e}")
            return []
