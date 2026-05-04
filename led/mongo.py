"""
mongo.py — Connexion à MongoDB via pymongo
Ce fichier gère TOUTE la communication avec la base de données MongoDB.
"""

import pymongo

# ─────────────────────────────────────────────────────────────
# CONFIGURATION DE LA CONNEXION
# ─────────────────────────────────────────────────────────────

# Adresse du serveur MongoDB (Docker tourne sur le port 27017 de localhost)
MONGO_HOST = 'localhost'
MONGO_PORT = 27017

# Nom de la base de données et de la collection
MONGO_DB   = 'iot_led_db'
MONGO_COL  = 'led_logs'


# ─────────────────────────────────────────────────────────────
# CONNEXION (créée une seule fois, réutilisée ensuite)
# ─────────────────────────────────────────────────────────────

# MongoClient crée la connexion au serveur MongoDB
_client = pymongo.MongoClient(MONGO_HOST, MONGO_PORT)

# Sélectionne (ou crée automatiquement) la base de données
_db = _client[MONGO_DB]


def get_collection():
    """
    Retourne la collection 'led_logs'.
    À utiliser dans views.py : collection = get_collection()
    
    Une collection MongoDB = une table en SQL
    Un document MongoDB  = une ligne en SQL
    """
    return _db[MONGO_COL]


# ─────────────────────────────────────────────────────────────
# FONCTIONS UTILITAIRES (optionnelles mais pratiques)
# ─────────────────────────────────────────────────────────────

def inserer_log(etat, date):
    """Insère un nouveau document dans la collection."""
    collection = get_collection()
    document = {'etat': etat, 'date': date}
    result = collection.insert_one(document)
    return str(result.inserted_id)


def lire_derniers_logs(n=10):
    """Retourne les n derniers documents (sans le champ _id)."""
    collection = get_collection()
    return list(collection.find({}, {'_id': 0}).sort('date', -1).limit(n))


def lire_etat_actuel():
    """Retourne seulement l'état de la dernière entrée."""
    collection = get_collection()
    dernier = collection.find_one({}, sort=[('date', -1)])
    return dernier['etat'] if dernier else 'OFF'