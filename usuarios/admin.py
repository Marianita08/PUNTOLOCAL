from django.contrib import admin
from .models import PerfilUsuario
import smtplib
import ssl
from email.mime.text import MIMEText
from django.conf import settings
from django.shortcuts import redirect
from django.urls import path
from django.http import HttpResponseRedirect

class PerfilUsuarioAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'get_nombre_completo', 'get_email', 'get_perfil', 'telefono', 'localidad', 'provincia', 'activo', 'acciones')
    list_filter = ('perfil', 'activo', 'pais', 'provincia', 'localidad')
    search_fields = ('usuario__username', 'usuario__email', 'usuario__first_name', 'usuario__last_name', 'telefono', 'localidad', 'provincia')
    actions = ['activar_usuarios']

    def get_nombre_completo(self, obj):
        return f"{obj.usuario.first_name} {obj.usuario.last_name}"
    get_nombre_completo.short_description = "Nombre completo"

    def get_email(self, obj):
        return obj.usuario.email
    get_email.short_description = "Email"

    def get_perfil(self, obj):
        return obj.get_perfil_display()
    get_perfil.short_description = "Perfil"

    def acciones(self, obj):
        if not obj.activo:
            return f'<a href="/admin/usuarios/perfilusuario/{obj.id}/activar/" style="background: #28a745; color: white; padding: 5px 10px; border-radius: 5px; text-decoration: none;">✅ Activar</a> <a href="/admin/usuarios/perfilusuario/{obj.id}/denegar/" style="background: #dc3545; color: white; padding: 5px 10px; border-radius: 5px; text-decoration: none;">❌ Denegar</a>'
        return '✅ Activado'
    acciones.short_description = "Acciones"
    acciones.allow_tags = True

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('<int:pk>/activar/', self.admin_site.admin_view(self.activar_usuario), name='activar_usuario'),
            path('<int:pk>/denegar/', self.admin_site.admin_view(self.denegar_usuario), name='denegar_usuario'),
        ]
        return custom_urls + urls

    def activar_usuario(self, request, pk):
        perfil = PerfilUsuario.objects.get(pk=pk)
        perfil.activo = True
        perfil.save()
        self.enviar_correo_manual(perfil)
        self.message_user(request, f"✅ Usuario {perfil.usuario.username} activado. Correo enviado.")
        return HttpResponseRedirect(request.META.get('HTTP_REFERER', '/admin/usuarios/perfilusuario/'))

    def denegar_usuario(self, request, pk):
        perfil = PerfilUsuario.objects.get(pk=pk)
        perfil.delete()
        self.message_user(request, f"❌ Usuario {perfil.usuario.username} denegado y eliminado.")
        return HttpResponseRedirect(request.META.get('HTTP_REFERER', '/admin/usuarios/perfilusuario/'))

    def activar_usuarios(self, request, queryset):
        count = 0
        for perfil in queryset:
            if not perfil.activo:
                perfil.activo = True
                perfil.save()
                self.enviar_correo_manual(perfil)
                count += 1
        self.message_user(request, f"{count} usuarios activados. Correo enviado a cada uno.")
    activar_usuarios.short_description = "Activar usuarios y enviar correo"

    def enviar_correo_manual(self, perfil):
        try:
            sender = 'somospuntolocal@gmail.com'
            password = 'svvqinhhccyispvk'
            receiver = perfil.usuario.email

            if not receiver:
                print(f"⚠️ {perfil.usuario.username} no tiene email.")
                return

            subject = "✅ ¡Tu cuenta en PuntoLocal fue activada!"

            body = f"""
Hola {perfil.usuario.first_name} {perfil.usuario.last_name},

¡Felicitaciones! Tu cuenta para jugar de local en PuntoLocal ya está activa. Este es el momento de darle visibilidad a tu negocio dentro de tu propia comunidad.

No solo estás activando un perfil; estás abriendo una nueva vidriera para que los vecinos te encuentren y te elijan.

Tu ruta de acción ahora es simple:

1. Iniciá sesión en tu panel: http://127.0.0.1:8000/login/
2. Publicá tus productos o servicios y mostrale a tu pueblo lo que ofrecés.
3. Empezá a recibir pedidos y hacé crecer tu movimiento local.

Acá no hay suplentes. ¡Vos jugás de titular en tu ciudad!

Saludos,
El equipo de PuntoLocal
"""

            msg = MIMEText(body, 'plain', 'utf-8')
            msg['Subject'] = subject
            msg['From'] = sender
            msg['To'] = receiver

            context = ssl.create_default_context()
            context.check_hostname = False
            context.verify_mode = ssl.CERT_NONE

            server = smtplib.SMTP_SSL('smtp.gmail.com', 465, context=context)
            server.login(sender, password)
            server.send_message(msg)
            server.quit()
            print(f"✅ Correo enviado a {receiver}")
        except Exception as e:
            print(f"❌ Error al enviar correo a {perfil.usuario.username}: {e}")

admin.site.register(PerfilUsuario, PerfilUsuarioAdmin)