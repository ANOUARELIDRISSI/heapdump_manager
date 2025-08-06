from search import search_files_by_date
import os
from datetime import datetime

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

if __name__ == "__main__":
    import sys
    if len(sys.argv) == 3:
        d1 = datetime.strptime(sys.argv[1], "%Y-%m-%d").date()
        d2 = datetime.strptime(sys.argv[2], "%Y-%m-%d").date()
        n = delete_files_by_date("heapdump", d1, d2)
        print(f"{n} fichiers supprimés.")
    else:
        print("Usage: python clean.py <date_debut:YYYY-MM-DD> <date_fin:YYYY-MM-DD>")
