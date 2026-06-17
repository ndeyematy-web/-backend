# database.py — Gestion de MongoDB

from pymongo import MongoClient
from config import Config
from datetime import datetime

# Connexion à MongoDB
client = MongoClient(Config.MONGO_URI)
db = client[Config.DATABASE_NAME]
collection = db[Config.COLLECTION_NAME]

def save_analysis(maladie, score, image_name):
    """Sauvegarde une analyse dans MongoDB avec timestamp."""
    document = {
        "image": image_name,
        "maladie": maladie,
        "score": score,
        "timestamp": datetime.now(),
    }
    result = collection.insert_one(document)
    return str(result.inserted_id)


def get_all_analyses():
    """Retourne toutes les analyses triées de la plus récente à la plus ancienne."""
    analyses = list(
        collection.find({}, {"_id": 0})
        .sort("timestamp", -1)
    )
    return analyses

def get_recent_analyses(limit=10):
    """Récupère les N dernières analyses."""
    analyses = list(
        collection.find({}, {"_id": 0})
        .sort("timestamp", -1)
        .limit(limit)
    )
    return analyses
