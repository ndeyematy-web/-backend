# config.py — Toute la configuration centralisée

class Config:
    # MongoDB
    MONGO_URI = "mongodb://localhost:27017/"
    DATABASE_NAME = "plant_disease_db"
    COLLECTION_NAME = "analyses"

    # Dossier pour sauvegarder les images uploadées
    UPLOAD_FOLDER = "uploads"

    # Taille max d'une image (16 MB)
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024

    # Extensions d'images acceptées
    ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg"}

    # Modèle YOLO
    MODEL_PATH = "model/plant_disease_model.pt"