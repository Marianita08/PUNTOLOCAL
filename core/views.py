from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from comercios.models import Comercio, Producto

# ==========================================
# VISTA PRINCIPAL (HOME)
# ==========================================
def home(request):
    productos = Producto.objects.filter(disponible=True)
    
    mensaje_pendiente = None
    if request.user.is_authenticated:
        try:
            perfil = request.user.perfil
            if perfil.perfil == 'vender' and not perfil.activo:
                mensaje_pendiente = "⏳ Tu cuenta está pendiente de activación. Un administrador la revisará pronto y recibirás un correo de confirmación."
            elif perfil.perfil == 'repartir' and not perfil.activo:
                mensaje_pendiente = "⏳ Tu cuenta de repartidor está pendiente de activación. Un administrador la revisará pronto."
            elif not perfil.activo:
                mensaje_pendiente = "⏳ Tu cuenta está pendiente de activación. Un administrador la revisará pronto."
        except:
            pass
    
    return render(request, 'core/home.html', {
        'productos': productos,
        'mensaje_pendiente': mensaje_pendiente,
    })

# ==========================================
# VISTAS DEL ONBOARDING
# ==========================================

# Vista 1: Pantalla de bienvenida al Onboarding
@login_required
def onboarding_bienvenida(request):
    try:
        perfil = request.user.perfil
        if perfil.perfil != 'vender' or not perfil.activo:
            messages.error(request, "No tenés permiso para acceder a esta sección.")
            return redirect('home')
    except:
        messages.error(request, "No tenés permiso para acceder a esta sección.")
        return redirect('home')
    
    comercio, created = Comercio.objects.get_or_create(usuario=request.user)
    
    return render(request, 'core/onboarding_bienvenida.html', {
        'comercio_nombre': request.user.first_name,
        'comercio': comercio,
        'created': created
    })

# Vista 2: Subir logo
@login_required
def onboarding_logo(request):
    try:
        perfil = request.user.perfil
        if perfil.perfil != 'vender' or not perfil.activo:
            return redirect('home')
    except:
        return redirect('home')
    
    comercio, created = Comercio.objects.get_or_create(usuario=request.user)
    
    if request.method == 'POST':
        logo = request.FILES.get('logo')
        if logo:
            comercio.logo = logo
            comercio.save()
            messages.success(request, "✅ ¡Logo subido correctamente!")
            return redirect('onboarding_fotos')
        else:
            messages.warning(request, "⚠️ Por favor, seleccioná un logo para continuar.")
    
    return render(request, 'core/onboarding_logo.html', {
        'comercio': comercio
    })

# Vista 3: Fotos de productos
@login_required
def onboarding_fotos(request):
    try:
        perfil = request.user.perfil
        if perfil.perfil != 'vender' or not perfil.activo:
            return redirect('home')
    except:
        return redirect('home')
    
    comercio, created = Comercio.objects.get_or_create(usuario=request.user)
    productos = Producto.objects.filter(comercio=comercio)
    
    if request.method == 'POST':
        for producto in productos:
            foto = request.FILES.get(f'foto_{producto.id}')
            if foto:
                producto.foto = foto
                producto.save()
        messages.success(request, "✅ ¡Fotos subidas correctamente!")
        return redirect('onboarding_horarios')
    
    return render(request, 'core/onboarding_fotos.html', {
        'productos': productos
    })

# Vista 4: Horarios
@login_required
def onboarding_horarios(request):
    try:
        perfil = request.user.perfil
        if perfil.perfil != 'vender' or not perfil.activo:
            return redirect('home')
    except:
        return redirect('home')
    
    comercio, created = Comercio.objects.get_or_create(usuario=request.user)
    
    if request.method == 'POST':
        horario = request.POST.get('horario_atencion')
        if horario:
            comercio.horario_atencion = horario
            comercio.save()
            messages.success(request, "✅ ¡Horarios guardados correctamente!")
            return redirect('onboarding_cierre')
        else:
            messages.warning(request, "⚠️ Por favor, completá los horarios de atención.")
    
    return render(request, 'core/onboarding_horarios.html', {
        'comercio': comercio
    })

# Vista 5: Cierre del Onboarding
@login_required
def onboarding_cierre(request):
    try:
        perfil = request.user.perfil
        if perfil.perfil != 'vender' or not perfil.activo:
            return redirect('home')
    except:
        return redirect('home')
    
    comercio, created = Comercio.objects.get_or_create(usuario=request.user)
    
    return render(request, 'core/onboarding_cierre.html', {
        'comercio': comercio,
        'usuario': request.user
    })

# Panel del comerciante
@login_required
def panel_comerciante(request):
    try:
        perfil = request.user.perfil
        if perfil.perfil != 'vender' or not perfil.activo:
            messages.error(request, "No tenés permiso para acceder a esta sección.")
            return redirect('home')
    except:
        messages.error(request, "No tenés permiso para acceder a esta sección.")
        return redirect('home')
    
    try:
        comercio = Comercio.objects.get(usuario=request.user)
    except Comercio.DoesNotExist:
        messages.warning(request, "Primero tenés que armar tu tienda.")
        return redirect('onboarding_bienvenida')
    
    productos = Producto.objects.filter(comercio=comercio)
    
    return render(request, 'core/panel_comerciante.html', {
        'comercio': comercio,
        'productos': productos,
    })