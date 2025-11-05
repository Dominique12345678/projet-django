"""mon_projet URL Configuration

The `urlpatterns` list routes URLs to views.
"""
from django.contrib import admin
from django.urls import path, include 
from django.contrib.staticfiles.urls import staticfiles_urlpatterns

urlpatterns = [
    # 1. Chemin par défaut de l'administration
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('', include('utilisateurs.urls')),
    path('captcha/', include('captcha.urls')),
    
]

urlpatterns += staticfiles_urlpatterns()
