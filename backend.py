import os
from datetime import datetime
from dateutil import parser
import pandas as pd
from pathlib import Path

CSV_LOG_PATH = Path("heapdump") / "heapdump_index.csv"

def load_index():
    return pd.read_csv(CSV_LOG_PATH, parse_dates=["generation_date", "transfer_date"])

def list_files():
    df = load_index()
    return df["path"].tolist()

def get_total_size():
    df = load_index()
    return int((df["size_mb"] * 1024 * 1024).sum())

def get_file_details(filepath):
    df = load_index()
    row = df[df["path"] == filepath]
    if row.empty:
        return {}
    r = row.iloc[0]
    return {
        "fichier": r["filename"],
        "instance": r["instance"],
        "type": r["type"],
        "taille (MB)": r["size_mb"],
        "date_generation": r["generation_date"],
        "date_transfert": r["transfer_date"],
        "chemin": r["path"]
    }

def search_files_by_date(date_debut, date_fin):
    df = load_index()
    mask = (df["generation_date"] >= pd.to_datetime(date_debut)) & (df["generation_date"] <= pd.to_datetime(date_fin))
    return df[mask]["path"].tolist()

def delete_files_by_date(root_dir, date_debut, date_fin):
    files = search_files_by_date(root_dir, date_debut, date_fin)
    count = 0
    for f in files:
        try:
            os.remove(f)
            count += 1
        except Exception:
            continue
    return count

def get_stats_by_instance_type_date(date_debut, date_fin):
    df = load_index()
    mask = (df["generation_date"] >= pd.to_datetime(date_debut)) & (df["generation_date"] <= pd.to_datetime(date_fin))
    stats = df[mask].groupby(["instance", "type", df["generation_date"].dt.date]).size()
    return stats.to_dict()


def get_stats_by_instance_type_date_with_root(root_dir, date_debut, date_fin):
    files = search_files_by_date(root_dir, date_debut, date_fin)
    stats = {}
    for f in files:
        parts = f.split(os.sep)
        instance = parts[1] if len(parts) > 1 else "Inconnu"
        basename = os.path.basename(f)
        if "heapdump" in basename.lower():
            typ = "heapdump"
        elif "javacore" in basename.lower():
            typ = "javacore"
        else:
            typ = "autre"
        date_gen = None
        for part in basename.split("_"):
            if part.isdigit() and len(part) == 8:
                try:
                    date_gen = datetime.strptime(part, "%Y%m%d").date()
                    break
                except Exception:
                    continue
        key = {
            "instance": instance,
            "type": typ,
            "date": str(date_gen) if date_gen else "Inconnue"
        }
        key_str = f"Instance: {key['instance']}, Type: {key['type']}, Date: {key['date']}"
        stats[key_str] = stats.get(key_str, 0) + 1
    return stats

def search_files_by_date(root_dir, date_debut, date_fin):
    df = load_index()
    mask = (df["generation_date"] >= pd.to_datetime(date_debut)) & (df["generation_date"] <= pd.to_datetime(date_fin))
    filtered_paths = df[mask]["path"].tolist()
    return [os.path.join(root_dir, path) for path in filtered_paths]
