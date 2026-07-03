from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import PerfilUsuario
from comercios.models import Comercio

class RegistroComercianteForm(UserCreationForm):
    # === DATOS DEL USUARIO ===
    username = forms.CharField(max_length=150, required=True, label="Nombre de usuario")
    first_name = forms.CharField(max_length=30, required=True, label="Nombre")
    last_name = forms.CharField(max_length=30, required=True, label="Apellido")
    email = forms.EmailField(required=True, label="Correo electrónico")
    
    # === PERFIL ===
    perfil = forms.ChoiceField(
        choices=PerfilUsuario.PERFILES, 
        required=True, 
        label="Elegí tu perfil",
        widget=forms.RadioSelect
    )
    
    # === DATOS DE CONTACTO Y UBICACIÓN ===
    telefono = forms.CharField(max_length=20, required=True, label="Teléfono")
    localidad = forms.CharField(max_length=100, required=True, label="Localidad (ciudad/pueblo)")
    provincia = forms.ChoiceField(choices=PerfilUsuario.PROVINCIAS, required=True, label="Provincia")
    pais = forms.ChoiceField(choices=PerfilUsuario.PAISES, required=True, label="País")
    direccion_local = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 2, 'placeholder': 'Ej: Av. San Martín 123 (Opcional)'}), 
        required=False, 
        label="Dirección del local (Opcional)"
    )
    
    # === DATOS DEL COMERCIO (SOLO PARA QUIENES QUIEREN VENDER) ===
    nombre_local = forms.CharField(
        max_length=100, 
        required=False, 
        label="Nombre del comercio",
        help_text="Ej: Panadería El Trigal"
    )
    rubro = forms.ChoiceField(
        choices=Comercio.RUBROS, 
        required=False, 
        label="Rubro"
    )
    whatsapp_comercio = forms.CharField(
        max_length=20, 
        required=False, 
        label="WhatsApp del comercio",
        help_text="Ej: 3812345678"
    )
    descripcion_comercio = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 3, 'placeholder': 'Breve descripción de tu negocio'}), 
        required=False, 
        label="Descripción del comercio"
    )
    horario_atencion = forms.CharField(
        max_length=100, 
        required=False, 
        label="Horario de atención",
        help_text="Ej: Lun-Vie 8am a 6pm"
    )

    class Meta:
        model = User
        fields = [
            'username', 'first_name', 'last_name', 'email', 'password1', 'password2',
            'perfil', 'telefono', 'localidad', 'provincia', 'pais', 'direccion_local',
            'nombre_local', 'rubro', 'whatsapp_comercio', 'descripcion_comercio', 'horario_atencion'
        ]

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        
        if commit:
            user.save()
            
            # Crear el perfil del usuario
            perfil = PerfilUsuario(
                usuario=user,
                perfil=self.cleaned_data['perfil'],
                telefono=self.cleaned_data['telefono'],
                localidad=self.cleaned_data['localidad'],
                provincia=self.cleaned_data['provincia'],
                pais=self.cleaned_data['pais'],
                direccion_local=self.cleaned_data.get('direccion_local', ''),
                activo=False
            )
            perfil.save()
            
            # Si eligió VENDER, crear el comercio automáticamente
            if self.cleaned_data['perfil'] == 'vender':
                Comercio.objects.create(
                    usuario=user,
                    nombre_local=self.cleaned_data['nombre_local'],
                    rubro=self.cleaned_data['rubro'],
                    direccion=self.cleaned_data.get('direccion_local', ''),
                    whatsapp=self.cleaned_data['whatsapp_comercio'],
                    descripcion=self.cleaned_data.get('descripcion_comercio', ''),
                    horario_atencion=self.cleaned_data.get('horario_atencion', ''),
                    activo=False  # Espera activación
                )
        
        return user