from django.shortcuts import render, redirect, get_object_or_404
from .models import Usuario
from .forms import UsuarioForm
from .models import Tipo
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import User


def gestionar_usuario(request): 
    usuario_list = Usuario.objects.all()
    return render(request, 'usuario/gestionar_usuario.html', {'usuario': usuario_list})

def registrar_usuario(request):
    if request.method == 'POST':
        form = UsuarioForm(request.POST)
        if form.is_valid():
            usuario = form.save(commit=False)
            contraseña_cifrada = make_password(form.cleaned_data['password'])

            User.objects.create(
                username = usuario.usuario,   
                password   = contraseña_cifrada ,
                is_staff   = True             
            )

            usuario.password = contraseña_cifrada
            usuario.save()

            return redirect('gestionar_usuario')  
        else:
            print(form.errors)
    else:
        form = UsuarioForm()

    return render(request, 'usuario/registrar_usuario.html', {'form': form})

def actualizar_usuario(request, id):  
    usuario = get_object_or_404(Usuario, id=id)
    if request.method == "POST":
        form = UsuarioForm(request.POST, instance=usuario)
        if form.is_valid():
            form.save()
            return redirect("usuario:gestionar_usuario")
    else:
        form = UsuarioForm(instance=usuario)

    return render(request, "usuario/actualizar_usuario.html", {"form": form})

def eliminar_usuario(request):
    if request.method == 'POST':
        ids = request.POST.getlist('ids')  
        Usuario.objects.filter(id__in=ids).delete()
    return redirect('gestionar_usuario')



def gestionar_cargo(request):
    tipos = Tipo.objects.all()
    return render(request, 'usuario/gestionar_cargo.html', {"tipos": tipos})









