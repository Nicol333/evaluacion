from django.shortcuts import render, redirect
from .models import Usuario
from .forms import UsuarioForm
from .models import Tipo

def gestionar_usuario(request):
    usuario_list = Usuario.objects.all()
    return render(request, 'usuario/gestionar_usuario.html', {'usuario': usuario_list})


def registrar_usuario(request):
    if request.method == 'POST':
        form = UsuarioForm(request.POST)
        if form.is_valid():
            form.save()
            print("Formulario válido ")  
            return redirect('gestionar_usuario')
        else:
            print("Formulario inválido ")
            print(form.errors)  
    else:
        form = UsuarioForm()
    
    return render(request, 'usuario/registrar_usuario.html', {'form': form})

def eliminar_usuario(request):
    if request.method == 'POST':
        ids = request.POST.getlist('ids')  # obtiene todos los seleccionados a traves de su id
        Usuario.objects.filter(id__in=ids).delete()
    return redirect('gestionar_usuario')

def actualizar_usuario(request):
    return render(request, 'usuario/actualizar_usuario.html')

def gestionar_cargo(request):
    tipos = Tipo.objects.all()
    return render(request, 'usuario/gestionar_cargo.html', {"tipos": tipos})








