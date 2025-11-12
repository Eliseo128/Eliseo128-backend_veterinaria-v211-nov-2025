from django.urls import path
from . import views

urlpatterns = [
    # Ruta para la página de inicio
    path('', views.inicio, name='inicio'),

    # Rutas para propietarios
    path('propietarios/', views.listar_propietarios, name='listar_propietarios'),
    path('propietarios/crear/', views.crear_propietario, name='crear_propietario'),
    path('propietarios/actualizar/<int:propietario_id>/', views.actualizar_propietario, name='actualizar_propietario'),
    path('propietarios/borrar/<int:propietario_id>/', views.borrar_propietario, name='borrar_propietario'),
]
