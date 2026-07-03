from django.db import models
from django.contrib.auth.models import User

# Tabla de Comercios
class Comercio(models.Model):
    # === RUBROS ===
    RUBROS = (
        ('comida', 'Comida / Gastronomía'),
        ('bebidas', 'Bebidas'),
        ('verduras', 'Verdulería / Frutería'),
        ('almacen', 'Almacén / Despensa'),
        ('panaderia', 'Panadería / Pastelería'),
        ('carniceria', 'Carnicería / Pescadería'),
        ('indumentaria', 'Indumentaria / Vestimenta'),
        ('herramientas', 'Herramientas / Ferretería'),
        ('electronica', 'Electrónica / Tecnología'),
        ('farmacia', 'Farmacia / Botica'),
        # === NUEVOS RUBROS DE MECÁNICA ===
        ('mecanica_autos', 'Mecánica de Autos'),
        ('mecanica_motos', 'Mecánica de Motos'),
        ('repuestos', 'Repuestos / Autopartes'),
        ('servicios', 'Servicios (peluquería, lavandería, etc.)'),
        ('online', 'Venta online / E-commerce'),
        ('otros', 'Otros'),
    )
    
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, related_name='comercio')
    nombre_local = models.CharField(max_length=100)
    rubro = models.CharField(max_length=20, choices=RUBROS, default='otros')
    direccion = models.TextField()
    latitud = models.FloatField(blank=True, null=True)
    longitud = models.FloatField(blank=True, null=True)
    descripcion = models.TextField(blank=True)
    horario_atencion = models.CharField(max_length=100, blank=True)
    whatsapp = models.CharField(max_length=20)
    activo = models.BooleanField(default=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)
    
    # ==========================================
    # NUEVO CAMPO: LOGO DEL COMERCIO
    # ==========================================
    logo = models.ImageField(upload_to='logos/', blank=True, null=True, help_text="Subí el logo de tu negocio")

    def __str__(self):
        return f"{self.nombre_local} - {self.get_rubro_display()}"

# Tabla de Productos
class Producto(models.Model):
    CATEGORIAS = (
        ('comida', 'Comida'),
        ('bebida', 'Bebida'),
        ('verduras', 'Verduras'),
        ('almacen', 'Almacén'),
        ('panaderia', 'Panadería'),
        ('otros', 'Otros'),
    )
    comercio = models.ForeignKey(Comercio, on_delete=models.CASCADE, related_name='productos')
    nombre = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    descripcion = models.TextField(blank=True)
    categoria = models.CharField(max_length=20, choices=CATEGORIAS, default='comida')
    foto = models.ImageField(upload_to='productos/', blank=True, null=True)
    disponible = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} - {self.comercio.nombre_local}"

# Tabla de Repartidores
class Repartidor(models.Model):
    VEHICULOS = (
        ('bici', 'Bicicleta'),
        ('moto', 'Moto'),
        ('auto', 'Auto'),
        ('pie', 'A Pie'),
    )
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, related_name='repartidor')
    vehiculo = models.CharField(max_length=10, choices=VEHICULOS, default='moto')
    radio_cobertura = models.IntegerField(help_text="Radio en kilómetros")
    ubicacion_lat = models.FloatField()
    ubicacion_lng = models.FloatField()
    disponible = models.BooleanField(default=True)
    whatsapp = models.CharField(max_length=20)
    foto = models.ImageField(upload_to='repartidores/', blank=True, null=True)

    def __str__(self):
        return f"{self.usuario.username} - {self.vehiculo}"