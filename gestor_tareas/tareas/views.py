from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .forms import TareaForm

# Diccionario para simular tareas por usuario
tareas_por_usuario = {}

@login_required
def lista_tareas(request):
    tareas = tareas_por_usuario.get(request.user.username, [])
    return render(request, 'tareas/lista_tareas.html', {'tareas': tareas})

@login_required
def detalle_tarea(request, indice):
    tareas = tareas_por_usuario.get(request.user.username, [])
    if 0 <= indice < len(tareas):
        tarea = tareas[indice]
        return render(request, 'tareas/detalle_tarea.html', {'tarea': tarea})
    return redirect('lista_tareas')

@login_required
def agregar_tarea(request):
    if request.method == 'POST':
        form = TareaForm(request.POST)
        if form.is_valid():
            tarea = form.cleaned_data
            tareas_por_usuario.setdefault(request.user.username, []).append(tarea)
            return redirect('lista_tareas')
    else:
        form = TareaForm()
    return render(request, 'tareas/agregar_tarea.html', {'form': form})

@login_required
def eliminar_tarea(request, indice):
    tareas = tareas_por_usuario.get(request.user.username, [])
    if 0 <= indice < len(tareas):
        tareas.pop(indice)
    return redirect('lista_tareas')

def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect('lista_tareas')
    else:
        form = UserCreationForm()
    return render(request, 'tareas/registro.html', {'form': form})

def iniciar_sesion(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            usuario = form.get_user()
            login(request, usuario)
            return redirect('lista_tareas')
    else:
        form = AuthenticationForm()
    return render(request, 'tareas/login.html', {'form': form})

def cerrar_sesion(request):
    logout(request)
    return redirect('login')
