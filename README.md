# 🌿 Plant Disease Detection — Backend API

> Système de détection de maladies des plantes en temps réel basé sur l'intelligence artificielle.  
> Projet académique — ESTM Dakar | L3 Réseaux & Télécommunications

---

## 📌 Description

Ce backend expose une **API REST Flask** qui reçoit des images de feuilles de plantes, les analyse via un modèle **YOLOv8** entraîné sur un dataset personnalisé, et retourne le diagnostic (maladie détectée + niveau de confiance). Les résultats sont stockés en base de données via **MongoDB**.

---

## 🏗️ Architecture du système

```
ESP32-CAM  →  API Flask (app.py)  →  ModelPredictor (YOLOv8)  →  MongoDB
                     ↓
              Interface web (templates/)
```

---

## ⚙️ Stack technique

| Composant | Technologie |
|-----------|------------|
| API REST | Python / Flask |
| Modèle IA | YOLOv8 (Ultralytics) |
| Base de données | MongoDB |
| Entraînement | train_ia.py + datasets/ |
| Interface web | Templates HTML (templates/) |
| Test API | test_api.py / Postman |

---

## 📁 Structure du projet

```
-backend/
├── app.py                  # Point d'entrée Flask
├── config.py               # Configuration (chemins, paramètres)
├── database.py             # Connexion MongoDB
├── model_predictor.py      # Chargement et inférence YOLOv8
├── train_ia.py             # Script d'entraînement du modèle
├── prepare_dataset.py      # Préparation et organisation du dataset
├── test_api.py             # Tests des endpoints
├── requirements.txt        # Dépendances Python
├── yolov8n-cls.pt          # Modèle YOLOv8 pré-entraîné (base)
├── model/                  # Modèle entraîné (weights)
├── datasets/               # Dataset d'entraînement
│   ├── image plante en bonne santé/
│   └── image plante malade/
├── runs/                   # Résultats d'entraînement YOLO
├── static/                 # Fichiers statiques (CSS, JS)
├── templates/              # Templates HTML Flask
└── uploads/                # Images reçues pour prédiction
```

---

## 🚀 Installation & lancement

### Prérequis
- Python 3.9+
- MongoDB installé et démarré
- pip

### Cloner le projet
```bash
git clone https://github.com/ndeyematy-web/-backend.git
cd -backend
```

### Installer les dépendances
```bash
pip install -r requirements.txt
```

### Lancer l'API
```bash
python app.py
```
L'API tourne sur `http://localhost:5000`

---

## 📡 Fonctionnement de la prédiction

Le module `model_predictor.py` charge automatiquement le modèle YOLOv8 entraîné. Si le modèle personnalisé n'est pas trouvé, il bascule sur le modèle `yolov8n-cls.pt` par défaut.

```python
# Exemple de réponse API
{
  "success": True,
  "maladie": "Mildiou",
  "confiance": 0.9423,
  "details": [...]
}
```

### Entraîner le modèle
```bash
python train_ia.py
```

### Tester l'API
```bash
python test_api.py
```

---

## 🔗 Repos liés

- 📷 **Firmware ESP32-CAM** → [`-firmware`](https://github.com/ndeyematy-web/-firmware)

---

## 👩‍💻 Auteure

**Ndèye Maty Gueye** — L3 Réseaux & Télécommunications, ESTM Dakar  
[![Email](https://img.shields.io/badge/Email-ndeyematygueye5%40gmail.com-blue?style=flat&logo=gmail)](mailto:ndeyematygueye5@gmail.com)

---

> Projet réalisé dans le cadre du cursus académique ESTM — 2025/2026
