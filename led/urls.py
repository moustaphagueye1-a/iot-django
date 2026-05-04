"""
urls.py — Définit les routes (URLs) de l'application LED
Chaque URL est liée à une fonction dans views.py
"""

from django.urls import path
from . import views

# 'app_name' permet d'utiliser {% url 'led:index' %} dans les templates
app_name = 'led'

urlpatterns = [
    # Page principale (interface web avec boutons)
    path('', views.index, name='index'),
    
    # API : changer l'état de la LED (POST)
    path('api/led/', views.api_set_led, name='api_set_led'),
    
    # API : lire l'état actuel (GET) — utilisée par l'ESP32
    path('api/etat/', views.api_get_etat, name='api_get_etat'),
]