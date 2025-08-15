import os
from datetime import datetime
from details import get_file_details
from search import search_files_by_date

def get_stats_by_instance_type_date(root_dir, date_debut, date_fin):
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
        key = (instance, typ, str(date_gen) if date_gen else "Inconnue")
        stats[key] = stats.get(key, 0) + 1
    return stats

if __name__ == "__main__":
    import sys
    if len(sys.argv) == 3:
        d1 = datetime.strptime(sys.argv[1], "%Y-%m-%d").date()
        d2 = datetime.strptime(sys.argv[2], "%Y-%m-%d").date()
        stats = get_stats_by_instance_type_date("heapdump", d1, d2)
        for k, v in stats.items():
            print(f"{k}: {v}")
    else:
        print("Usage: python stats.py <date_debut:YYYY-MM-DD> <date_fin:YYYY-MM-DD>")
