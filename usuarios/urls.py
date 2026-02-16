from django.urls import path
from . import views

urlpatterns = [
    #Asociar la funcion a la vista con url /registro/
    path('registro/', views.registro_usuario, name='registro'),

    #Ruta para el inicio de sesionx
    path('login/', views.iniciar_sesion, name= 'login'),
    
    #Ruta para el cierre de sesion
    path('close/', views.cerrar_sesion, name= 'cerrar_sesion'),
    
    #Ruta para el dashboard
    path('dashboard/', views.dashboard, name= 'dashboard'),

    path('tareas/', views.listar_tareas, name = 'listar_tareas'),

    path('tareas/crear', views.crear_tarea, name = 'crear_tarea'),

    path('tareas/eliminar/<str:tarea_id>/', views.eliminar_tarea, name = 'eliminar_tarea'),

    path('tareas/editar/<str:tarea_id>/', views.editar_tarea, name = 'editar_tarea'),
    
]