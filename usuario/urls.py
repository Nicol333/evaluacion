from django.urls import path
from usuario import  views

app_name = "usuario" 

urlpatterns = [
    path("gestionar_usuario/",views.gestionar_usuario, name="gestionar_usuario"),
    path("registrar_usuario/", views.registrar_usuario, name="registrar_usuario"),
    path('eliminar/', views.eliminar_usuario, name='eliminar_usuario'),
    path("actualizar_usuario/<int:id>/", views.actualizar_usuario, name="actualizar_usuario"),
    path("gestionar_cargo/", views.gestionar_cargo, name="gestionar_cargo"),
]