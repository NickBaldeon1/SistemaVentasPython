import unittest
import hashlib
from unittest.mock import patch, MagicMock
from auth import AuthService
from models import Usuario # Importar el modelo para crear usuarios falsos

class TestAuthService(unittest.TestCase):

    def setUp(self):
        """Se ejecuta antes de cada prueba para crear una instancia del servicio."""
        self.auth_service = AuthService()

    def tearDown(self):
        """Se ejecuta después de cada prueba."""
        del self.auth_service

    # --- Pruebas originales ---
    def test_hash_password_genera_hash_consistente(self):
        """Prueba que el método hash_password genera un hash SHA-256 predecible."""
        password_plana = "admin123"
        hash_esperado = hashlib.sha256(password_plana.encode()).hexdigest()
        hash_calculado = self.auth_service.hash_password(password_plana)
        self.assertEqual(hash_calculado, hash_esperado)

    def test_verify_password_con_contrasena_correcta(self):
        """Prueba que verify_password devuelve True para una contraseña correcta."""
        password_plana = "password_secreta"
        hash_correcto = self.auth_service.hash_password(password_plana)
        self.assertTrue(self.auth_service.verify_password(password_plana, hash_correcto))

    def test_verify_password_con_contrasena_incorrecta(self):
        """Prueba que verify_password devuelve False para una contraseña incorrecta."""
        password_plana_correcta = "password_secreta"
        hash_correcto = self.auth_service.hash_password(password_plana_correcta)
        password_incorrecta = "incorrecta"
        self.assertFalse(self.auth_service.verify_password(password_incorrecta, hash_correcto))

    # --- Nuevas pruebas para el método login ---

    @patch('auth.AuthService.verify_password') # Mockeamos la verificación de contraseña
    @patch('auth.SessionLocal') # Mockeamos la sesión de la base de datos
    def test_login_exitoso(self, mock_session_local, mock_verify_password):
        """Prueba un inicio de sesión exitoso usando mocks."""
        # 1. Preparación (Setup)
        # Creamos un usuario falso que la "base de datos" devolverá.
        fake_user = Usuario(id=1, nombre="Test User", correo="test@example.com", password="hashed_password")

        # Configuramos el mock de la base de datos para que devuelva el usuario falso.
        mock_db = MagicMock()
        mock_db.query.return_value.filter.return_value.first.return_value = fake_user
        mock_session_local.return_value = mock_db
        
        # Configuramos el mock de verify_password para que siempre devuelva True.
        mock_verify_password.return_value = True

        # Creamos una instancia del servicio (usará los mocks).
        auth_service = AuthService()

        # 2. Acción (Act)
        result = auth_service.login("test@example.com", "any_password")

        # 3. Aserción (Assert)
        self.assertIsNotNone(result)
        self.assertEqual(result.correo, "test@example.com")
        # Verificamos que el mock de la base de datos fue llamado como esperábamos.
        mock_db.query.assert_called_once_with(Usuario)

    @patch('auth.SessionLocal')
    def test_login_con_usuario_inexistente(self, mock_session_local):
        """Prueba un inicio de sesión con un usuario que no existe."""
        # 1. Preparación
        # Configuramos el mock para que devuelva None (usuario no encontrado).
        mock_db = MagicMock()
        mock_db.query.return_value.filter.return_value.first.return_value = None
        mock_session_local.return_value = mock_db
        auth_service = AuthService()

        # 2. Acción
        result = auth_service.login("nouser@example.com", "any_password")

        # 3. Aserción
        self.assertIsNone(result)

    @patch('auth.AuthService.verify_password')
    @patch('auth.SessionLocal')
    def test_login_con_password_incorrecta(self, mock_session_local, mock_verify_password):
        """Prueba un inicio de sesión con contraseña incorrecta."""
        # 1. Preparación
        fake_user = Usuario(id=1, nombre="Test User", correo="test@example.com", password="hashed_password")
        mock_db = MagicMock()
        mock_db.query.return_value.filter.return_value.first.return_value = fake_user
        mock_session_local.return_value = mock_db
        
        # Configuramos el mock de verify_password para que devuelva False.
        mock_verify_password.return_value = False
        
        auth_service = AuthService()

        # 2. Acción
        result = auth_service.login("test@example.com", "wrong_password")

        # 3. Aserción
        self.assertIsNone(result)
        # Verificamos que se intentó verificar la contraseña.
        mock_verify_password.assert_called_once_with("wrong_password", "hashed_password")

    def test_validate_password_strength_is_false_for_short_password(self):
        """Prueba que la validación de contraseña falla para contraseñas cortas."""
        is_strong = self.auth_service.validate_password_strength("12345")
        self.assertFalse(is_strong)

    def test_validate_password_strength_is_true_for_long_password(self):
        """Prueba que la validación de contraseña es exitosa para contraseñas largas."""
        is_strong = self.auth_service.validate_password_strength("una_clave_muy_larga")
        self.assertTrue(is_strong)


if __name__ == '__main__':
    unittest.main()