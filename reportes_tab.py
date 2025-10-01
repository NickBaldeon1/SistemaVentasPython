"""
Pestaña de Reportes del Sistema
"""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime, timedelta
from dao import VentaDAO
import pandas as pd

class ReportesTab:
    """Pestaña para generar reportes"""
    
    def __init__(self, parent):
        self.parent = parent
        self.frame = tk.Frame(parent)
        self.setup_widgets()
        
        # DAO
        self.venta_dao = VentaDAO()
        
        # Cargar datos iniciales
        self.refresh_data()
    
    def setup_widgets(self):
        """Configurar los widgets de la pestaña"""
        # Frame principal
        main_frame = tk.Frame(self.frame, bg='white')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Crear secciones
        self.create_filters_section(main_frame)
        self.create_table_section(main_frame)
        self.create_buttons_section(main_frame)
    
    def create_filters_section(self, parent):
        """Crear sección de filtros"""
        filters_frame = tk.LabelFrame(parent, text="Filtros de Reporte", 
                                     font=("Arial", 12, "bold"), bg='white')
        filters_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Frame para los filtros
        filters_content = tk.Frame(filters_frame, bg='white')
        filters_content.pack(fill=tk.X, padx=10, pady=10)
        
        # Fecha desde
        tk.Label(filters_content, text="Desde:", font=("Arial", 10, "bold"), bg='white').grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.fecha_desde = tk.StringVar(value=datetime.now().strftime("%Y-%m-%d"))
        self.fecha_desde_entry = tk.Entry(filters_content, textvariable=self.fecha_desde, width=12)
        self.fecha_desde_entry.grid(row=0, column=1, padx=(0, 20))
        
        # Fecha hasta
        tk.Label(filters_content, text="Hasta:", font=("Arial", 10, "bold"), bg='white').grid(row=0, column=2, sticky=tk.W, padx=(0, 5))
        self.fecha_hasta = tk.StringVar(value=datetime.now().strftime("%Y-%m-%d"))
        self.fecha_hasta_entry = tk.Entry(filters_content, textvariable=self.fecha_hasta, width=12)
        self.fecha_hasta_entry.grid(row=0, column=3, padx=(0, 20))
        
        # Botón filtrar
        tk.Button(filters_content, text="Filtrar", command=self.filtrar_ventas, 
                 bg='#007bff', fg='white', font=("Arial", 10, "bold")).grid(row=0, column=4, padx=(10, 0))
        
        # Botón limpiar filtros
        tk.Button(filters_content, text="Limpiar", command=self.limpiar_filtros, 
                 bg='#6c757d', fg='white', font=("Arial", 10, "bold")).grid(row=0, column=5, padx=(10, 0))
    
    def create_table_section(self, parent):
        """Crear sección de la tabla de reportes"""
        table_frame = tk.LabelFrame(parent, text="Reporte de Ventas", 
                                   font=("Arial", 12, "bold"), bg='white')
        table_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Treeview para la tabla
        columns = ("ID", "Cliente", "Vendedor", "Total", "Fecha")
        self.table = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
        
        # Configurar columnas
        column_widths = [50, 150, 150, 100, 120]
        for i, col in enumerate(columns):
            self.table.heading(col, text=col)
            self.table.column(col, width=column_widths[i], anchor=tk.CENTER)
        
        # Scrollbar para la tabla
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.table.yview)
        self.table.configure(yscrollcommand=scrollbar.set)
        
        # Pack de la tabla
        self.table.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0), pady=10)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, padx=(0, 10), pady=10)
    
    def create_buttons_section(self, parent):
        """Crear sección de botones"""
        buttons_frame = tk.Frame(parent, bg='white')
        buttons_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Estadísticas
        stats_frame = tk.LabelFrame(buttons_frame, text="Estadísticas", 
                                   font=("Arial", 10, "bold"), bg='white')
        stats_frame.pack(side=tk.LEFT, padx=(0, 20))
        
        self.total_ventas_label = tk.Label(stats_frame, text="Total Ventas: 0", 
                                          font=("Arial", 10, "bold"), bg='white', fg='#28a745')
        self.total_ventas_label.pack(side=tk.LEFT, padx=10)
        
        self.monto_total_label = tk.Label(stats_frame, text="Monto Total: S/ 0.00", 
                                         font=("Arial", 10, "bold"), bg='white', fg='#007bff')
        self.monto_total_label.pack(side=tk.LEFT, padx=10)
        
        # Botones de exportación
        export_frame = tk.Frame(buttons_frame, bg='white')
        export_frame.pack(side=tk.RIGHT)
        
        tk.Button(export_frame, text="Exportar PDF", command=self.exportar_pdf, 
                 bg='#dc3545', fg='white', font=("Arial", 10, "bold"), width=12).pack(side=tk.LEFT, padx=(0, 10))
        
        tk.Button(export_frame, text="Exportar Excel", command=self.exportar_excel, 
                 bg='#28a745', fg='white', font=("Arial", 10, "bold"), width=12).pack(side=tk.LEFT, padx=(0, 10))
        
        tk.Button(export_frame, text="Actualizar", command=self.refresh_data, 
                 bg='#17a2b8', fg='white', font=("Arial", 10, "bold"), width=12).pack(side=tk.LEFT)
    
    def refresh_data(self):
        """Actualizar datos de la tabla"""
        # Limpiar tabla
        for item in self.table.get_children():
            self.table.delete(item)
        
        # Cargar ventas
        ventas = self.venta_dao.listar_ventas()
        self.cargar_ventas_en_tabla(ventas)
        self.actualizar_estadisticas(ventas)
    
    def filtrar_ventas(self):
        """Filtrar ventas por fecha"""
        try:
            fecha_desde = datetime.strptime(self.fecha_desde.get(), "%Y-%m-%d")
            fecha_hasta = datetime.strptime(self.fecha_hasta.get(), "%Y-%m-%d")
            
            # Agregar un día a la fecha hasta para incluir todo el día
            fecha_hasta = fecha_hasta + timedelta(days=1)
            
            ventas = self.venta_dao.obtener_ventas_por_fecha(fecha_desde, fecha_hasta)
            self.cargar_ventas_en_tabla(ventas)
            self.actualizar_estadisticas(ventas)
            
        except ValueError:
            messagebox.showerror("Error", "Formato de fecha inválido. Use YYYY-MM-DD")
        except Exception as e:
            messagebox.showerror("Error", f"Error al filtrar ventas: {str(e)}")
    
    def cargar_ventas_en_tabla(self, ventas):
        """Cargar ventas en la tabla"""
        # Limpiar tabla
        for item in self.table.get_children():
            self.table.delete(item)
        
        # Cargar ventas
        for venta in ventas:
            cliente_nombre = venta.cliente.nombre if venta.cliente else "Sin cliente"
            vendedor_nombre = venta.usuario.nombre if venta.usuario else "Sin vendedor"
            fecha_str = venta.fecha.strftime("%Y-%m-%d %H:%M")
            
            self.table.insert('', tk.END, values=(
                venta.id,
                cliente_nombre,
                vendedor_nombre,
                f"S/ {venta.total:.2f}",
                fecha_str
            ))
    
    def actualizar_estadisticas(self, ventas):
        """Actualizar estadísticas del reporte"""
        total_ventas = len(ventas)
        monto_total = sum(venta.total for venta in ventas)
        
        self.total_ventas_label.config(text=f"Total Ventas: {total_ventas}")
        self.monto_total_label.config(text=f"Monto Total: S/ {monto_total:.2f}")
    
    def limpiar_filtros(self):
        """Limpiar filtros de fecha"""
        self.fecha_desde.set(datetime.now().strftime("%Y-%m-%d"))
        self.fecha_hasta.set(datetime.now().strftime("%Y-%m-%d"))
        self.refresh_data()
    
    def exportar_pdf(self):
        """Exportar reporte a PDF"""
        try:
            from reportlab.lib.pagesizes import letter
            from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
            from reportlab.lib.styles import getSampleStyleSheet
            from reportlab.lib import colors
            
            # Seleccionar archivo
            filename = filedialog.asksaveasfilename(
                defaultextension=".pdf",
                filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
            )
            
            if not filename:
                return
            
            # Obtener datos de la tabla
            data = []
            for item in self.table.get_children():
                values = self.table.item(item)['values']
                data.append(values)
            
            if not data:
                messagebox.showwarning("Advertencia", "No hay datos para exportar")
                return
            
            # Crear PDF
            doc = SimpleDocTemplate(filename, pagesize=letter)
            styles = getSampleStyleSheet()
            story = []
            
            # Título
            title = Paragraph("Reporte de Ventas", styles['Title'])
            story.append(title)
            story.append(Spacer(1, 20))
            
            # Crear tabla
            table_data = [["ID", "Cliente", "Vendedor", "Total", "Fecha"]] + data
            table = Table(table_data)
            
            # Estilo de la tabla
            table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 14),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            
            story.append(table)
            
            # Construir PDF
            doc.build(story)
            messagebox.showinfo("Éxito", f"Reporte exportado a {filename}")
            
        except ImportError:
            messagebox.showerror("Error", "ReportLab no está instalado. Instale con: pip install reportlab")
        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar PDF: {str(e)}")
    
    def exportar_excel(self):
        """Exportar reporte a Excel"""
        try:
            # Seleccionar archivo
            filename = filedialog.asksaveasfilename(
                defaultextension=".xlsx",
                filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")]
            )
            
            if not filename:
                return
            
            # Obtener datos de la tabla
            data = []
            for item in self.table.get_children():
                values = self.table.item(item)['values']
                data.append(values)
            
            if not data:
                messagebox.showwarning("Advertencia", "No hay datos para exportar")
                return
            
            # Crear DataFrame
            df = pd.DataFrame(data, columns=["ID", "Cliente", "Vendedor", "Total", "Fecha"])
            
            # Exportar a Excel
            df.to_excel(filename, index=False)
            messagebox.showinfo("Éxito", f"Reporte exportado a {filename}")
            
        except ImportError:
            messagebox.showerror("Error", "Pandas no está instalado. Instale con: pip install pandas openpyxl")
        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar Excel: {str(e)}")
