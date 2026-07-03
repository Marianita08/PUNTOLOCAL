from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from core import views as core_views
from usuarios import views as usuarios_views
from django.contrib.auth import views as auth_views

urlpatterns = [
    # === RUTAS PRINCIPALES ===
    path('admin/', admin.site.urls),
    path('', core_views.home, name='home'),
    path('registro/', usuarios_views.registro, name='registro'),
    path('login/', auth_views.LoginView.as_view(template_name='usuarios/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    
    # === RUTAS DEL ONBOARDING (NUEVO FLUJO) ===
    path('onboarding/bienvenida/', core_views.onboarding_bienvenida, name='onboarding_bienvenida'),
    path('onboarding/logo/', core_views.onboarding_logo, name='onboarding_logo'),
    path('onboarding/fotos/', core_views.onboarding_fotos, name='onboarding_fotos'),
    path('onboarding/horarios/', core_views.onboarding_horarios, name='onboarding_horarios'),
    path('onboarding/cierre/', core_views.onboarding_cierre, name='onboarding_cierre'),
    path('panel/', core_views.panel_comerciante, name='panel_comerciante'),
]

# === SERVIR ARCHIVOS MEDIA EN DESARROLLO ===
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)