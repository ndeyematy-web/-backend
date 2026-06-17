# app.py — Serveur Flask principal

from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import uuid
from config import Config
from database import save_analysis, get_all_analyses, get_recent_analyses
from model_predictor import predictor

# ========================
# Initialisation Flask
# ========================
app = Flask(__name__)
app.config.from_object(Config)
app.config["MAX_CONTENT_LENGTH"] = Config.MAX_CONTENT_LENGTH
CORS(app)  # Autorise les requêtes depuis le frontend

# Créer le dossier uploads s'il n'existe pas
os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)

# ========================
# Fonctions utilitaires
# ========================
def allowed_file(filename):
    """Vérifie si l'extension du fichier est autorisée"""
    return "." in filename and \
           filename.rsplit(".", 1)[1].lower() in Config.ALLOWED_EXTENSIONS

# ========================
# ROUTES API
# ========================

@app.route("/", methods=["GET"])
def home():
    """Route de test — vérifie que le serveur tourne"""
    return jsonify({
        "message": "🌿 API Plant Disease Detection",
        "status": "running",
        "routes": {
            "POST /predict": "Analyser une image",
            "GET /history": "Voir l'historique",
            "GET /history/recent": "10 dernières analyses"
        }
    })


@app.route("/predict", methods=["POST"])
def predict():
    # Vérifier les fichiers ET le form
    file = request.files.get("image") or request.files.get("file")
    
    if file is None:
        # Debug : montrer ce qui a été reçu
        return jsonify({
            "success": False,
            "erreur": "Aucune image reçue. Utilise le champ 'image'",
            "recu": list(request.files.keys())  # ← montre ce qui arrive
        }), 400

    if file.filename == "":
        return jsonify({"success": False, "erreur": "Fichier vide"}), 400

    if not allowed_file(file.filename):
        return jsonify({"success": False, "erreur": "Format non accepté. Utilise PNG, JPG ou JPEG"}), 400

    extension = file.filename.rsplit(".", 1)[1].lower()
    unique_filename = f"{uuid.uuid4()}.{extension}"
    image_path = os.path.join(Config.UPLOAD_FOLDER, unique_filename)
    file.save(image_path)

    prediction = predictor.predict(image_path)

    if prediction["success"]:
        save_analysis(prediction["maladie"], prediction["confiance"], unique_filename)
        return jsonify(prediction)
    else:
        return jsonify(prediction), 400


@app.route("/history", methods=["GET"])
def history():
    """Retourne tout l'historique des analyses"""
    analyses = get_all_analyses()
    return jsonify({
        "success": True,
        "total": len(analyses),
        "analyses": analyses
    })


@app.route("/images", methods=["GET"])
def list_images():
    """Retourne la liste des images disponibles dans static/images"""
    images_dir = os.path.join(app.root_path, 'static', 'images')
    if not os.path.exists(images_dir):
        return jsonify({
            "success": False,
            "message": "Dossier images non trouvé"
        }), 404
    
    images = []
    for file in os.listdir(images_dir):
        if file.lower().endswith(('.png', '.jpg', '.jpeg', '.svg')):
            images.append({
                "name": file,
                "url": f"/static/images/{file}"
            })
    
    return jsonify({
        "success": True,
        "images": images,
        "total": len(images)
    })


# ========================
# Démarrage du serveur
# ========================
if __name__ == "__main__":
    print("🚀 Démarrage du serveur Flask...")
    print("📡 API disponible sur : http://localhost:5000")
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False,
        use_reloader=False
    )