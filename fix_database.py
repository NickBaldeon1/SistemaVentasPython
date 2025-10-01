import mysql.connector
from config import Config
import hashlib

def fix_database():
    """Arreglar la base de datos para el usuario administrador"""
    try:
        # Conectar a MySQL
        connection = mysql.connector.connect(
            host=Config.DB_HOST,
            port=Config.DB_PORT,
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            database=Config.DB_NAME
        )
        cursor = connection.cursor()
        
        print("Arreglando la base de datos...")
        
        # Hashear la password
        password = '123456'
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        
        # Verificar si el usuario admin@ventas.com existe
        cursor.execute("SELECT * FROM usuarios WHERE correo = %s", ('admin@ventas.com',))
        user = cursor.fetchone()
        # Limpiar resultados restantes
        cursor.fetchall()
        
        if user:
            print("Usuario admin@ventas.com encontrado. Actualizando password...")
            cursor.execute("UPDATE usuarios SET password = %s WHERE correo = %s", (hashed_password, 'admin@ventas.com'))
            connection.commit()
            print("Password actualizada correctamente.")
        else:
            print("Usuario admin@ventas.com no encontrado. Creando usuario...")
            cursor.execute("""
                INSERT INTO usuarios (nombre, correo, password) 
                VALUES (%s, %s, %s)
            """, ('Administrador', 'admin@ventas.com', hashed_password))
            connection.commit()
            print("Usuario administrador creado exitosamente.")
            
        cursor.close()
        connection.close()
        
        return True
        
    except mysql.connector.Error as e:
        print(f"Error al arreglar la base de datos: {e}")
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("    ARREGLANDO LA BASE DE DATOS")
    print("=" * 50)
    
    if fix_database():
        print("\nBase de datos arreglada!")
        print("Ahora puedes intentar hacer login con:")
        print("Correo: admin@ventas.com")
        print("Password: 123456")
    else:
        print("\nError al arreglar la base de datos")
    
    input("\nPresione Enter para salir...")