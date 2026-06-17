# model_predictor.py — Prédiction de maladies des plantes avec YOLOv8

from ultralytics import YOLO
import os
from config import Config

class ModelPredictor:
    """
    Classe pour la prédiction de maladies des plantes utilisant YOLOv8.
    """

    def __init__(self):
        """
        Initialise le prédicteur en chargeant le modèle YOLOv8.
        """
        self.model = None
        self.load_model()

    def load_model(self):
        """
        Charge le modèle YOLOv8 depuis le chemin défini dans Config.MODEL_PATH.
        Si le fichier n'existe pas, utilise un modèle pré-entraîné par défaut.
        """
        model_path = Config.MODEL_PATH

        if os.path.exists(model_path):
            try:
                self.model = YOLO(model_path)
                print(f"✅ Modèle chargé depuis {model_path}")
                return
            except Exception as e:
                print(f"⚠️  Échec du chargement du modèle {model_path}: {e}")

        print(f"⚠️  Modèle {model_path} introuvable ou invalide, utilisation du modèle par défaut")
        self._load_default_model()

    def _load_default_model(self):
        """
        Charge le modèle YOLOv8n pré-entraîné pour la classification.
        """
        try:
            self.model = YOLO("yolov8n-cls.pt")
            print("✅ Modèle YOLOv8n par défaut chargé")
        except Exception as e:
            print(f"❌ Impossible de charger le modèle par défaut: {e}")
            raise

    def predict(self, image_path):
        """
        Effectue la prédiction sur une image.

        Args:
            image_path (str): Chemin vers l'image à analyser

        Returns:
            dict: Dictionnaire contenant le succès, le label, la confiance et les détails
                {
                    "success": bool,
                    "maladie": str,
                    "confiance": float,
                    "details": list
                }
        """
        if self.model is None:
            return {"success": False, "erreur": "Modèle non chargé"}

        if not os.path.exists(image_path):
            return {"success": False, "erreur": "Image introuvable"}

        try:
            results = self.model.predict(image_path, verbose=False)
            if len(results) == 0:
                return {"success": False, "erreur": "Aucune prédiction"}

            probs = results[0].probs
            top_class = probs.top1
            confidence = float(probs.top1conf.item())
            label = None
            if hasattr(self.model, 'names') and isinstance(self.model.names, dict):
                label = self.model.names.get(top_class, f"Classe_{top_class}")
            else:
                label = f"Classe_{top_class}"
            details = probs.data.tolist()  # Liste des probabilités pour toutes les classes
            return {
                "success": True,
                "maladie": label,
                "confiance": round(confidence, 4),
                "details": details
            }

        except Exception as e:
            print(f"❌ Erreur lors de la prédiction: {e}")
            return {"success": False, "erreur": "Erreur de prédiction"}


# Instance globale pour utilisation dans l'application Flask
predictor = ModelPredictor()