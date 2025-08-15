import os
from datetime import datetime

def get_file_details(filepath):
    size = os.path.getsize(filepath)
    mtime = os.path.getmtime(filepath)
    date_transfert = datetime.fromtimestamp(mtime)
    basename = os.path.basename(filepath)
    date_gen = None
    for part in basename.split("_"):
        if part.isdigit() and len(part) == 8:
            try:
                date_gen = datetime.strptime(part, "%Y%m%d")
                break
            except Exception:
                continue
    return {
        "fichier": filepath,
        "taille": size,
        "date_generation": date_gen.strftime("%Y-%m-%d") if date_gen else "Inconnue",
        "date_transfert": date_transfert.strftime("%Y-%m-%d %H:%M:%S")
    }

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        print(get_file_details(sys.argv[1]))
    else:
        print("Usage: python details.py <chemin_fichier>")
