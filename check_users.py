"""
Script para verificar usuarios en la base de datos
"""
import mysql.connector
from config import Config

def check_users():
    """Verificar usuarios existentes en la base de datos"""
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
        
        print("Verificando usuarios en la base de datos...")
        
        # Verificar estructura de la tabla
        cursor.execute("DESCRIBE usuarios")
        columns = cursor.fetchall()
        print("\nEstructura de la tabla usuarios:")
        for column in columns:
            print(f"  {column[0]} - {column[1]}")
        
        # Verificar usuarios existentes
        cursor.execute("SELECT * FROM usuarios")
        users = cursor.fetchall()
        
        print(f"\nUsuarios encontrados: {len(users)}")
        for user in users:
            print(f"  ID: {user[0]}, Nombre: {user[1]}, Correo: {user[2]}, Password: {user[3]}")
        
        # Si no hay usuarios, crear uno
        if len(users) == 0:
            print("\nNo hay usuarios. Creando usuario administrador...")
            
            # Encriptar password
            import hashlib
            password = '123456'
            hashed_password = hashlib.sha256(password.encode()).hexdigest()
            
            cursor.execute("""
                INSERT INTO usuarios (nombre, correo, password) 
                VALUES (%s, %s, %s)
            """, ('Administrador', 'admin@ventas.com', hashed_password))
            connection.commit()
            print("Usuario administrador creado exitosamente")
        else:
            print("\nUsuarios existentes encontrados")
        
        cursor.close()
        connection.close()
        
        return True
        
    except mysql.connector.Error as e:
        print(f"Error al verificar usuarios: {e}")
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("    VERIFICADOR DE USUARIOS")
    print("=" * 50)
    
    if check_users():
        print("\nVerificacion completada!")
        print("Ahora puedes intentar hacer login con:")
        print("Correo: admin@ventas.com")
        print("Password: 123456")
    else:
        print("\nError en la verificacion")
    
    input("\nPresione Enter para salir...")
