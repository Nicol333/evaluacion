from django.urls import path
from . import views

urlpatterns = [
    path('gestionar/', views.gestionar_personal, name='gestionar_personal'),
    path('registrar/', views.registrar_personal, name='registrar_personal'),
    path('eliminar/', views.eliminar_personal, name='eliminar_personal'),
    path('actualizar/<int:id_personal>/', views.actualizar_personal, name='actualizar_personal'),  
]