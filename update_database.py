"""
Script para actualizar la base de datos existente
"""
import mysql.connector
from config import Config

def update_database():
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
        
        print("Actualizando estructura de la base de datos...")
        
        # Verificar si la columna 'pass' existe y renombrarla a 'password'
        cursor.execute("""
            SELECT COLUMN_NAME 
            FROM INFORMATION_SCHEMA.COLUMNS 
            WHERE TABLE_SCHEMA = %s 
            AND TABLE_NAME = 'usuarios' 
            AND COLUMN_NAME = 'pass'
        """, (Config.DB_NAME,))
        
        if cursor.fetchone():
            print("Renombrando columna 'pass' a 'password'...")
            cursor.execute("ALTER TABLE usuarios CHANGE pass password VARCHAR(100) NOT NULL")
            print("Columna renombrada exitosamente")
        else:
            print("La columna ya se llama 'password' o no existe")
        
        # Verificar si existen las otras tablas necesarias
        cursor.execute("SHOW TABLES")
        existing_tables = [table[0] for table in cursor.fetchall()]
        
        required_tables = ['clientes', 'proveedores', 'productos', 'ventas', 'detalles_venta', 'empresa']
        
        for table in required_tables:
            if table not in existing_tables:
                print(f"Creando tabla {table}...")
                create_table_sql = get_create_table_sql(table)
                if create_table_sql:
                    cursor.execute(create_table_sql)
                    print(f"Tabla {table} creada")
        
        add_missing_columns(cursor, Config.DB_NAME)

        connection.commit()
        cursor.close()
        connection.close()
        
        print("Base de datos actualizada correctamente")
        return True
        
    except mysql.connector.Error as e:
        print(f"Error al actualizar base de datos: {e}")
        return False

def add_missing_columns(cursor, db_name):
    """Añadir columnas faltantes a las tablas"""
    # Verificar si la columna 'razon_social' existe en 'clientes'
    cursor.execute("""
        SELECT COLUMN_NAME 
        FROM INFORMATION_SCHEMA.COLUMNS 
        WHERE TABLE_SCHEMA = %s 
        AND TABLE_NAME = 'clientes' 
        AND COLUMN_NAME = 'razon_social'
    """, (db_name,))
    
    if not cursor.fetchone():
        print("Añadiendo columna 'razon_social' a la tabla 'clientes'...")
        cursor.execute("ALTER TABLE clientes ADD COLUMN razon_social VARCHAR(200)")
        print("Columna 'razon_social' añadida exitosamente")

def get_create_table_sql(table_name):
    """Obtener SQL para crear tabla"""
    sql_queries = {
        'clientes': """
            CREATE TABLE clientes (
                id INT AUTO_INCREMENT PRIMARY KEY,
                dni INT UNIQUE NOT NULL,
                nombre VARCHAR(100) NOT NULL,
                telefono INT NOT NULL,
                direccion VARCHAR(200),
                razon_social VARCHAR(200),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """,
        'proveedores': """
            CREATE TABLE proveedores (
                id INT AUTO_INCREMENT PRIMARY KEY,
                ruc VARCHAR(11) UNIQUE NOT NULL,
                nombre VARCHAR(100) NOT NULL,
                telefono INT NOT NULL,
                direccion VARCHAR(200),
                razon_social VARCHAR(200),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """,
        'productos': """
            CREATE TABLE productos (
                id INT AUTO_INCREMENT PRIMARY KEY,
                codigo VARCHAR(20) UNIQUE NOT NULL,
                descripcion VARCHAR(200) NOT NULL,
                stock INT DEFAULT 0,
                precio FLOAT NOT NULL,
                proveedor_id INT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (proveedor_id) REFERENCES proveedores(id)
            )
        """,
        'ventas': """
            CREATE TABLE ventas (
                id INT AUTO_INCREMENT PRIMARY KEY,
                cliente_id INT,
                usuario_id INT,
                total FLOAT NOT NULL,
                fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                estado VARCHAR(20) DEFAULT 'completada',
                FOREIGN KEY (cliente_id) REFERENCES clientes(id),
                FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
            )
        """,
        'detalles_venta': """
            CREATE TABLE detalles_venta (
                id INT AUTO_INCREMENT PRIMARY KEY,
                venta_id INT,
                producto_id INT,
                cantidad INT NOT NULL,
                precio_unitario FLOAT NOT NULL,
                subtotal FLOAT NOT NULL,
                FOREIGN KEY (venta_id) REFERENCES ventas(id),
                FOREIGN KEY (producto_id) REFERENCES productos(id)
            )
        """,
        'empresa': """
            CREATE TABLE empresa (
                id INT AUTO_INCREMENT PRIMARY KEY,
                nombre VARCHAR(200) NOT NULL,
                ruc VARCHAR(11) UNIQUE NOT NULL,
                direccion VARCHAR(300),
                telefono VARCHAR(20),
                razon_social VARCHAR(200),
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
            )
        """
    }
    
    return sql_queries.get(table_name)

if __name__ == "__main__":
    print("=" * 50)
    print("    ACTUALIZADOR DE BASE DE DATOS")
    print("=" * 50)
    
    if update_database():
        print("\nBase de datos actualizada exitosamente!")
        print("Ahora puede ejecutar: python main.py")
    else:
        print("\nError al actualizar la base de datos")
    
    input("\nPresione Enter para salir...")
