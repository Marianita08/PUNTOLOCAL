from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import RegistroComercianteForm

def registro(request):
    if request.method == 'POST':
        form = RegistroComercianteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Usuario registrado! Esperá la activación por parte del administrador.')
            return redirect('login')
    else:
        form = RegistroComercianteForm()
    return render(request, 'usuarios/registro.html', {'form': form})