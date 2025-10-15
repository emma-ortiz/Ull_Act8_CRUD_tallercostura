from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='inicio'),
    path('<int:id>', views.listar_clases, name='listar_clases'),
    path('agregar/', views.agregar_clases, name='agregar_clases'),
    path('editar/<int:id>/', views.editar_clases, name='editar_clases'),
    path('borrar/<int:id>/', views.borrar_clases, name='borrar_clases'),
]