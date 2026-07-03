from django.db import models
from django.contrib.auth.models import User

class PerfilUsuario(models.Model):
    # === PERFILES ===
    PERFILES = (
        ('vender', 'QUIERO VENDER'),
        ('comprar', 'QUIERO COMPRAR'),
        ('repartir', 'QUIERO REPARTIR'),
    )
    
    # === PROVINCIAS ===
    PROVINCIAS = (
        ('buenos_aires', 'Buenos Aires'),
        ('caba', 'CABA'),
        ('catamarca', 'Catamarca'),
        ('chaco', 'Chaco'),
        ('chubut', 'Chubut'),
        ('cordoba', 'Córdoba'),
        ('corrientes', 'Corrientes'),
        ('entre_rios', 'Entre Ríos'),
        ('formosa', 'Formosa'),
        ('jujuy', 'Jujuy'),
        ('la_pampa', 'La Pampa'),
        ('la_rioja', 'La Rioja'),
        ('mendoza', 'Mendoza'),
        ('misiones', 'Misiones'),
        ('neuquen', 'Neuquén'),
        ('rio_negro', 'Río Negro'),
        ('salta', 'Salta'),
        ('san_juan', 'San Juan'),
        ('san_luis', 'San Luis'),
        ('santa_cruz', 'Santa Cruz'),
        ('santa_fe', 'Santa Fe'),
        ('santiago_del_estero', 'Santiago del Estero'),
        ('tierra_del_fuego', 'Tierra del Fuego'),
        ('tucuman', 'Tucumán'),
    )
    
    # === PAÍSES ===
    PAISES = (
        ('argentina', 'Argentina'),
        ('chile', 'Chile'),
        ('uruguay', 'Uruguay'),
        ('paraguay', 'Paraguay'),
        ('bolivia', 'Bolivia'),
        ('peru', 'Perú'),
        ('colombia', 'Colombia'),
        ('otros', 'Otros'),
    )
    
    # === CAMPOS ===
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil')
    perfil = models.CharField(max_length=20, choices=PERFILES, default='comprar', help_text="Elegí tu perfil en PuntoLocal")
    activo = models.BooleanField(default=False, help_text="Usuario activado por el administrador")
    
    # Datos de contacto
    telefono = models.CharField(max_length=20, blank=False, help_text="Número de contacto")
    localidad = models.CharField(max_length=100, blank=False, help_text="Ciudad o pueblo donde vivís")
    provincia = models.CharField(max_length=30, choices=PROVINCIAS, default='salta', help_text="Provincia donde vivís")
    pais = models.CharField(max_length=20, choices=PAISES, default='argentina')
    direccion_local = models.TextField(blank=True, null=True, help_text="(Opcional) Dirección del local físico. Dejá vacío si vendés online o desde casa.")
    
    # Fechas
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.usuario.username} - {self.get_perfil_display()}"