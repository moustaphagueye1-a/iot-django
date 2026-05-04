"""
settings.py — Configuration du projet Django
Seules les parties importantes sont montrées ici.
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# ⚠️ En production, mettez cette clé dans une variable d'environnement !
SECRET_KEY = 'django-insecure-iot-led-project-change-this-in-production'

# Mettre False en production
DEBUG = True

# Autorise toutes les adresses (pratique pour tester sur le réseau local)
# En production : ['mondomaine.com']
ALLOWED_HOSTS = [
    "127.0.0.1",
    "localhost",
    "192.168.1.168",
    "0.0.0.0"
]


# ─── Applications installées ───────────────────────────────────
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Notre application LED
    'led',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    # CSRF désactivé globalement pour simplifier les tests avec ESP32
    # En production : réactivez-le et utilisez les tokens CSRF
    # 'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'iot_project.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],          # Django cherche dans les dossiers 'templates/' de chaque app
        'APP_DIRS': True,    # ← Important : active la recherche dans les apps
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'iot_project.wsgi.application'

# ─── Base de données SQLite (Django en a besoin pour l'admin) ──
# MongoDB est géré séparément via pymongo dans mongo.py
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# ─── Langue et fuseau horaire ───────────────────────────────────
LANGUAGE_CODE = 'fr-fr'
TIME_ZONE = 'Africa/Dakar'
USE_I18N = True
USE_TZ = True

# ─── Fichiers statiques (CSS, JS, images) ──────────────────────
STATIC_URL = '/static/'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'