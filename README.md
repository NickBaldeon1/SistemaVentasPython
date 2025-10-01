# Sistema de Ventas - Python

Sistema completo de gestión de ventas desarrollado en Python con interfaz gráfica tkinter y base de datos MySQL.

## 🚀 Características

- **Sistema de Autenticación**: Login seguro con usuarios y contraseñas
- **Gestión de Clientes**: CRUD completo para clientes
- **Gestión de Proveedores**: CRUD completo para proveedores
- **Gestión de Productos**: CRUD completo para productos con control de stock
- **Sistema de Ventas**: Carrito de compras con cálculo automático de totales
- **Reportes**: Generación de reportes en PDF y Excel
- **Configuración**: Gestión de datos de la empresa

## 📋 Requisitos

- Python 3.8 o superior
- MySQL 5.7 o superior
- pip (gestor de paquetes de Python)

## 🛠️ Instalación

### 1. Clonar o descargar el proyecto

```bash
git clone <url-del-repositorio>
cd SistemaVentas-Python
```

### 2. Crear entorno virtual (recomendado)

```bash
python -m venv venv

# En Windows:
venv\\Scripts\\activate

# En Linux/Mac:
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar base de datos

1. Crear la base de datos en MySQL:

```sql
CREATE DATABASE sistemaventa;
```

2. Configurar las credenciales en el archivo `config.py` o crear un archivo `.env`:

```env
DB_HOST=localhost
DB_PORT=3306
DB_NAME=sistemaventa
DB_USER=root
DB_PASSWORD=tu_contraseña
```

### 5. Ejecutar la aplicación

```bash
python main.py
```

## 🔑 Credenciales por defecto

- **Correo**: admin@ventas.com
- **Contraseña**: 123456

## 📁 Estructura del Proyecto

```
SistemaVentas-Python/
├── main.py                 # Archivo principal
├── config.py              # Configuración del sistema
├── database.py            # Conexión a base de datos
├── models.py              # Modelos de datos
├── dao.py                 # Clases de acceso a datos
├── auth.py                # Sistema de autenticación
├── login_window.py        # Ventana de login
├── main_window.py         # Ventana principal
├── ventas_tab.py          # Pestaña de ventas
├── clientes_tab.py        # Pestaña de clientes
├── proveedores_tab.py     # Pestaña de proveedores
├── productos_tab.py       # Pestaña de productos
├── reportes_tab.py        # Pestaña de reportes
├── configuracion_tab.py   # Pestaña de configuración
├── requirements.txt       # Dependencias
└── README.md             # Este archivo
```

## 🎯 Uso del Sistema

### 1. Login

- Ingrese las credenciales de usuario
- El sistema validará automáticamente contra la base de datos

### 2. Gestión de Clientes

- Agregar, editar, eliminar clientes
- Búsqueda por DNI
- Validación de campos obligatorios

### 3. Gestión de Proveedores

- Agregar, editar, eliminar proveedores
- Búsqueda por RUC
- Asociación con productos

### 4. Gestión de Productos

- Agregar, editar, eliminar productos
- Control de stock automático
- Asociación con proveedores
- Exportación a Excel

### 5. Sistema de Ventas

- Búsqueda de productos por código
- Búsqueda de clientes por DNI
- Carrito de compras interactivo
- Cálculo automático de totales
- Generación de ventas con control de stock

### 6. Reportes

- Filtros por fecha
- Exportación a PDF y Excel
- Estadísticas de ventas

### 7. Configuración

- Datos de la empresa
- Configuración del sistema

## 🔧 Configuración Avanzada

### Variables de Entorno

Puede configurar el sistema usando un archivo `.env`:

```env
# Base de Datos
DB_HOST=localhost
DB_PORT=3306
DB_NAME=sistemaventa
DB_USER=root
DB_PASSWORD=tu_contraseña

# Seguridad
SECRET_KEY=tu_clave_secreta_muy_segura

# Empresa
EMPRESA_NOMBRE=Tu Empresa
EMPRESA_RUC=12345678901
EMPRESA_DIRECCION=Tu Dirección
EMPRESA_TELEFONO=987654321
EMPRESA_RAZON_SOCIAL=Tu Razón Social
```

### Personalización

- **Colores**: Modifique `config.py` para cambiar los colores del sistema
- **Tamaño de ventana**: Ajuste `WINDOW_WIDTH` y `WINDOW_HEIGHT` en `config.py`
- **Base de datos**: Cambie la URL de conexión en `config.py`

## 🐛 Solución de Problemas

### Error de conexión a MySQL

1. Verifique que MySQL esté ejecutándose
2. Confirme que la base de datos `sistemaventa` existe
3. Verifique las credenciales en `config.py`

### Error de dependencias

```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

### Error de permisos

- En Windows, ejecute como administrador
- En Linux/Mac, use `sudo` si es necesario

## 📝 Notas de Desarrollo

- El sistema usa SQLAlchemy como ORM
- La interfaz está construida con tkinter
- Los reportes se generan con ReportLab y Pandas
- La autenticación usa hash SHA-256

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Cree una rama para su feature
3. Commit sus cambios
4. Push a la rama
5. Abra un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 👨‍💻 Autor

Desarrollado por Nick Baldeon. Se realizó una migración del sistema de Java a Python.

---

**¡Disfrute usando el Sistema de Ventas!** 🎉
