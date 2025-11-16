from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_tareas, name='lista_tareas'),
    path('task/<int:id>/', views.detalle_tarea, name='detalle_tarea'),
    path('task/nueva/', views.crear_tarea, name='crear_tarea'),
    path('task/<int:id>/edit/', views.editar_tarea, name='editar_tarea'),
    path('task/<int:id>/delete/', views.eliminar_tarea, name='eliminar_tarea'),
]
