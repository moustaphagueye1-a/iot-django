"""
iot_project/urls.py — Fichier de routes PRINCIPAL du projet Django
Il inclut les routes de l'application 'led'
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Interface d'administration Django (optionnel)
    path('admin/', admin.site.urls),
    
    # Toutes les routes de l'app 'led' sont montées à la racine '/'
    path('', include('led.urls')),
]