# utilisateurs/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # Assurez-vous d'utiliser 'register' comme nom pour le retrouver facilement
    path('', views.accueil, name='accueil'),
    path('register/', views.register, name='register'),
    path('profil/', views.profil, name='profil'),
]