import os
import shutil

SRC_ROOT = os.path.join("dataset", "plantvillage dataset", "color_split")
DST_ROOT = "datasets"

IGNORE_PATHS = [
    os.path.join("dataset", "plantvillage dataset", "grayscale"),
    os.path.join("dataset", "plantvillage dataset", "segmented"),
    os.path.join("dataset", "plantvillage dataset", "color.zip"),
    os.path.join("dataset", "plantvillage dataset", "color"),
]


def remove_path(path):
    if os.path.exists(path):
        if os.path.isdir(path):
            shutil.rmtree(path)
            print(f"Supprimé le dossier inutile : {path}")
        else:
            os.remove(path)
            print(f"Supprimé le fichier inutile : {path}")


def prepare_split(split_name):
    src_split = os.path.join(SRC_ROOT, split_name)
    dst_split = os.path.join(DST_ROOT, split_name)

    if not os.path.isdir(src_split):
        raise FileNotFoundError(f"Source introuvable : {src_split}")

    if os.path.isdir(dst_split):
        shutil.rmtree(dst_split)
    os.makedirs(dst_split, exist_ok=True)

    total_copied = 0
    for class_name in sorted(os.listdir(src_split)):
        src_class = os.path.join(src_split, class_name)
        dst_class = os.path.join(dst_split, class_name)

        if not os.path.isdir(src_class):
            continue

        os.makedirs(dst_class, exist_ok=True)
        files = sorted([f for f in os.listdir(src_class) if os.path.isfile(os.path.join(src_class, f))])
        selection = files[::2]  # choisir la moitié des images de chaque classe

        for filename in selection:
            src_file = os.path.join(src_class, filename)
            dst_file = os.path.join(dst_class, filename)
            shutil.copy2(src_file, dst_file)
            total_copied += 1

        print(f"Classe {class_name} : {len(selection)} images copiées")

    print(f"{split_name} préparé : {total_copied} images copiées dans {dst_split}")
    return total_copied


if __name__ == "__main__":
    print("Préparation du dataset depuis PlantVillage (moitié des images)...")
    prepare_split("train")
    prepare_split("val")

    print("Nettoyage des fichiers et dossiers inutiles...")
    for path in IGNORE_PATHS:
        remove_path(path)

    print("Dataset prêt. Les dossiers inutiles ont été supprimés.")
