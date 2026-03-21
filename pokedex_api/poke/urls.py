#Define as rotas do CRUD de Pokémon.
#Cada rota está associada a uma view específica.

from django.urls import path
from . import views 

urlpatterns = [
    path('', views.pokemon_list, name='pokemon_list'),
    path('create/', views.pokemon_create, name='pokemon_create'),
    path('update/<int:id>/', views.pokemon_update, name='pokemon_update'),
    path('delete/<int:id>/', views.pokemon_delete, name='pokemon_delete'),
]