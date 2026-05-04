"""
views.py — Cerveau de l'application Django
Gère les requêtes HTTP de l'interface web et de l'ESP32
"""

import csv
import os
from datetime import datetime

from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
import json

from .mongo import get_collection   # notre module MongoDB

# --- Chemin du fichier CSV ---
CSV_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'led_logs.csv')


# ─────────────────────────────────────────────────────────────
# 1. PAGE WEB PRINCIPALE (Interface utilisateur)
# ─────────────────────────────────────────────────────────────

def index(request):
    """Affiche la page HTML avec les boutons ON/OFF et l'historique."""
    collection = get_collection()
    
    # Récupère les 10 dernières entrées de MongoDB (tri décroissant)
    logs = list(collection.find({}, {'_id': 0}).sort('date', -1).limit(10))
    
    # Récupère l'état actuel (dernier enregistrement)
    dernier = collection.find_one({}, sort=[('date', -1)])
    etat_actuel = dernier['etat'] if dernier else 'OFF'
    
    return render(request, 'led/index.html', {
        'etat_actuel': etat_actuel,
        'logs': logs,
    })


# ─────────────────────────────────────────────────────────────
# 2. API POST /api/led/ — Reçoit l'ordre ON ou OFF
# ─────────────────────────────────────────────────────────────

@csrf_exempt  # Permet les requêtes sans token CSRF (utile pour ESP32 et tests)
def api_set_led(request):
    """
    Reçoit : POST avec JSON {"etat": "ON"} ou {"etat": "OFF"}
    Retourne : JSON {"status": "ok", "etat": "ON"}
    """
    if request.method != 'POST':
        return JsonResponse({'erreur': 'Méthode non autorisée'}, status=405)

    try:
        # Lit et décode le JSON envoyé
        body = json.loads(request.body)
        etat = body.get('etat', '').upper()
    except json.JSONDecodeError:
        return JsonResponse({'erreur': 'JSON invalide'}, status=400)

    if etat not in ('ON', 'OFF'):
        return JsonResponse({'erreur': 'etat doit être ON ou OFF'}, status=400)

    # Prépare l'entrée à enregistrer
    maintenant = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    entree = {'etat': etat, 'date': maintenant}

    # ── Enregistre dans MongoDB ──
    collection = get_collection()
    collection.insert_one({**entree})   # insert une copie (insert_one modifie le dict)

    # ── Enregistre dans le CSV ──
    _sauvegarder_csv(etat, maintenant)

    print(f"[LED] État changé → {etat} à {maintenant}")
    return JsonResponse({'status': 'ok', 'etat': etat})


# ─────────────────────────────────────────────────────────────
# 3. API GET /api/etat/ — Retourne l'état actuel
# ─────────────────────────────────────────────────────────────

def api_get_etat(request):
    """
    L'ESP32 appelle cette route pour savoir si la LED doit être ON ou OFF.
    Retourne : JSON {"etat": "ON"} ou {"etat": "OFF"}
    """
    collection = get_collection()
    dernier = collection.find_one({}, sort=[('date', -1)])  # dernier document
    etat = dernier['etat'] if dernier else 'OFF'
    return JsonResponse({'etat': etat})


# ─────────────────────────────────────────────────────────────
# FONCTION UTILITAIRE — Sauvegarde dans le CSV
# ─────────────────────────────────────────────────────────────

def _sauvegarder_csv(etat, date):
    """Ajoute une ligne dans le fichier CSV (le crée si absent)."""
    os.makedirs(os.path.dirname(CSV_PATH), exist_ok=True)
    
    # 'a' = append : ajoute à la fin sans effacer
    with open(CSV_PATH, 'a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        
        # Écrit l'en-tête seulement si le fichier est vide (nouveau fichier)
        if f.tell() == 0:
            writer.writerow(['etat', 'date'])
        
        writer.writerow([etat, date])