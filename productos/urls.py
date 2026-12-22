from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('lista/', views.lista_productos, name='lista_productos'),
    path('contacto/', views.contacto_tienda, name='contacto_tienda'),
    #path('registro/', views.registro_cliente, name='registro_cliente'),
]
