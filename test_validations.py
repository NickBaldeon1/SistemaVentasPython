
import unittest
from unittest.mock import MagicMock, patch
import tkinter as tk
from clientes_tab import ClientesTab
from proveedores_tab import ProveedoresTab
from productos_tab import ProductosTab

class TestClientesTabValidation(unittest.TestCase):

    def setUp(self):
        # Crear un root de tkinter mock
        self.root = tk.Tk()
        self.root.withdraw()  # No mostrar la ventana

        # Mock para messagebox
        self.messagebox_patch = patch('clientes_tab.messagebox', MagicMock())
        self.mock_messagebox = self.messagebox_patch.start()

        # Crear una instancia de ClientesTab
        self.app = ClientesTab(self.root)

    def tearDown(self):
        self.messagebox_patch.stop()
        self.root.destroy()

    def test_validar_campos_validos(self):
        """Prueba que la validación pasa con datos correctos"""
        self.app.dni_entry.insert(0, "12345678")
        self.app.nombre_entry.insert(0, "Nombre de Prueba")
        self.app.telefono_entry.insert(0, "987654321")
        
        self.assertTrue(self.app.validar_campos())
        self.mock_messagebox.showerror.assert_not_called()

    def test_validar_campos_dni_vacio(self):
        """Prueba que la validación falla si el DNI está vacío"""
        self.app.nombre_entry.insert(0, "Nombre de Prueba")
        self.app.telefono_entry.insert(0, "987654321")
        
        self.assertFalse(self.app.validar_campos())
        self.mock_messagebox.showerror.assert_called_with("Error", "El DNI es obligatorio")

    def test_validar_campos_nombre_vacio(self):
        """Prueba que la validación falla si el nombre está vacío"""
        self.app.dni_entry.insert(0, "12345678")
        self.app.telefono_entry.insert(0, "987654321")
        
        self.assertFalse(self.app.validar_campos())
        self.mock_messagebox.showerror.assert_called_with("Error", "El nombre es obligatorio")

    def test_validar_campos_telefono_vacio(self):
        """Prueba que la validación falla si el teléfono está vacío"""
        self.app.dni_entry.insert(0, "12345678")
        self.app.nombre_entry.insert(0, "Nombre de Prueba")
        
        self.assertFalse(self.app.validar_campos())
        self.mock_messagebox.showerror.assert_called_with("Error", "El teléfono es obligatorio")
if __name__ == '__main__':
    unittest.main()
