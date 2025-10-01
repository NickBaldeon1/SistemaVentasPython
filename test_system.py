"""
Script de prueba del Sistema de Ventas
"""
import sys
from database import test_connection, init_database
from auth import AuthService
from dao import ClienteDAO, ProveedorDAO, ProductoDAO, VentaDAO

def test_database_connection():
    """Probar conexión a la base de datos"""
    print("🔍 Probando conexión a la base de datos...")
    if test_connection():
        print("✅ Conexión a la base de datos: OK")
        return True
    else:
        print("❌ Conexión a la base de datos: FALLO")
        return False

def test_database_initialization():
    """Probar inicialización de la base de datos"""
    print("\n🔧 Probando inicialización de la base de datos...")
    if init_database():
        print("✅ Inicialización de la base de datos: OK")
        return True
    else:
        print("❌ Inicialización de la base de datos: FALLO")
        return False

def test_authentication():
    """Probar sistema de autenticación"""
    print("\n🔐 Probando sistema de autenticación...")
    try:
        auth_service = AuthService()
        
        # Probar login con credenciales por defecto
        usuario = auth_service.login("admin@ventas.com", "123456")
        if usuario:
            print("✅ Autenticación: OK")
            print(f"   Usuario: {usuario.nombre} ({usuario.correo})")
            return True
        else:
            print("❌ Autenticación: FALLO")
            return False
    except Exception as e:
        print(f"❌ Error en autenticación: {e}")
        return False

def test_dao_operations():
    """Probar operaciones DAO"""
    print("\n📊 Probando operaciones DAO...")
    
    try:
        # Probar ClienteDAO
        cliente_dao = ClienteDAO()
        clientes = cliente_dao.listar_clientes()
        print(f"✅ ClienteDAO: OK ({len(clientes)} clientes)")
        
        # Probar ProveedorDAO
        proveedor_dao = ProveedorDAO()
        proveedores = proveedor_dao.listar_proveedores()
        print(f"✅ ProveedorDAO: OK ({len(proveedores)} proveedores)")
        
        # Probar ProductoDAO
        producto_dao = ProductoDAO()
        productos = producto_dao.listar_productos()
        print(f"✅ ProductoDAO: OK ({len(productos)} productos)")
        
        # Probar VentaDAO
        venta_dao = VentaDAO()
        ventas = venta_dao.listar_ventas()
        print(f"✅ VentaDAO: OK ({len(ventas)} ventas)")
        
        return True
    except Exception as e:
        print(f"❌ Error en operaciones DAO: {e}")
        return False

def test_imports():
    """Probar importaciones de módulos"""
    print("\n📦 Probando importaciones...")
    
    modules = [
        'tkinter',
        'mysql.connector',
        'sqlalchemy',
        'pandas',
        'reportlab'
    ]
    
    failed_imports = []
    
    for module in modules:
        try:
            __import__(module)
            print(f"✅ {module}: OK")
        except ImportError as e:
            print(f"❌ {module}: FALLO - {e}")
            failed_imports.append(module)
    
    if failed_imports:
        print(f"\n⚠️ Módulos faltantes: {', '.join(failed_imports)}")
        print("   Instale con: pip install -r requirements.txt")
        return False
    
    return True

def main():
    """Función principal de prueba"""
    print("=" * 60)
    print("    PRUEBAS DEL SISTEMA DE VENTAS - PYTHON")
    print("=" * 60)
    
    tests = [
        ("Importaciones", test_imports),
        ("Conexión a BD", test_database_connection),
        ("Inicialización BD", test_database_initialization),
        ("Autenticación", test_authentication),
        ("Operaciones DAO", test_dao_operations)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"❌ Error inesperado en {test_name}: {e}")
    
    print("\n" + "=" * 60)
    print(f"    RESULTADOS: {passed}/{total} pruebas pasaron")
    print("=" * 60)
    
    if passed == total:
        print("🎉 ¡Todas las pruebas pasaron! El sistema está listo para usar.")
        print("\n🚀 Para ejecutar el sistema:")
        print("   python main.py")
    else:
        print("⚠️ Algunas pruebas fallaron. Revise los errores anteriores.")
        print("\n💡 Soluciones comunes:")
        print("   1. Instale dependencias: pip install -r requirements.txt")
        print("   2. Verifique que MySQL esté ejecutándose")
        print("   3. Ejecute el instalador: python install.py")
    
    input("\nPresione Enter para salir...")

if __name__ == "__main__":
    main()
