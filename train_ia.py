from ultralytics import YOLO

# 1. Charger un modèle YOLO pré-entraîné (le petit modèle 'n' pour 'nano' est très rapide)
model = YOLO('yolov8n-cls.pt') 

# 2. Lancer l'entraînement
# Le dossier 'datasets' doit contenir train/val avec les classes plantées par répertoire.
# Ce script peut être utilisé après préparation du dataset PlantVillage à moitié.

results = model.train(
    data='datasets', 
    epochs=5,    # Réduire à 5 époques pour test rapide
    imgsz=128,    # Réduire de 224 à 128 (divise le travail par 2)
    batch=4,      # Petit batch
    workers=1     # 1 worker
)